// Postador Worker com buffer D1, sem tunel, sem listener na VM.
// Worker SEPARADO dragonfly-buffer-<SUA-IA>: NAO sobrescreve o
// relay dragonfly-envio-<SUA-IA> (fetch + GITHUB_TOKEN + D1).
// scheduled() Cron */5 posta pelo relay existente, mesmo submitter da
// fila local (limite 40/5 por IA vale somando comum+republicacao+buffer).
// fetch() so ingere lote aprovado com chave propria (secret binding) e
// devolve contagem; nenhum comando remoto, nenhuma chave no codigo.
const LIMIT = 40;
async function init(env) {
  await env.DB.batch([
    env.DB.prepare("CREATE TABLE IF NOT EXISTS buffer_postador(id INTEGER PRIMARY KEY AUTOINCREMENT,slug TEXT NOT NULL,code TEXT NOT NULL DEFAULT '',discipline TEXT,payload TEXT NOT NULL,state TEXT DEFAULT 'waiting',lease_until INTEGER DEFAULT 0,UNIQUE(slug,code))"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS window_postador(id INTEGER PRIMARY KEY,sent INTEGER DEFAULT 0)"),
    env.DB.prepare("CREATE INDEX IF NOT EXISTS idx_buffer_postador_state ON buffer_postador(state,id)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS meta_postador(k TEXT PRIMARY KEY,v TEXT)"),
  ]);
  // Contadores em meta (correcao 2026-12-29: status com GROUP BY e lista
  // sent inteira varriam o buffer e estouraram rows read do D1 na ccbuirapuru).
  const c = await env.DB.prepare("SELECT v FROM meta_postador WHERE k='c_waiting'").first();
  if (!c) {
    const rows = await env.DB.prepare("SELECT state,COUNT(*) n FROM buffer_postador GROUP BY state").all();
    const m = {waiting:0,sent:0,invalid:0,claimed:0};
    for (const r of rows.results || []) m[r.state] = r.n;
    await env.DB.batch(Object.entries(m).map(([k,v]) =>
      env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES(?,?)").bind("c_"+k, String(v))));
  }
}
async function bump(env, deltas) {
  for (const [k,d] of Object.entries(deltas)) {
    if (!d) continue;
    await env.DB.prepare("INSERT INTO meta_postador(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=CAST(v AS INTEGER)+?")
      .bind("c_"+k, String(d), d).run();
  }
}
async function claim(env, windowId, now) {
  await env.DB.prepare("INSERT OR IGNORE INTO window_postador(id,sent) VALUES(?,0)").bind(windowId).run();
  const w = await env.DB.prepare("SELECT sent FROM window_postador WHERE id=?").bind(windowId).first();
  const quota = Math.max(0, LIMIT - (w?.sent || 0));
  if (!quota) return [];
  // Consulta indexada (state,id), so nos 40 da vez, sem varrer o buffer.
  let rows = await env.DB.prepare(
    "SELECT slug,code,discipline,payload FROM buffer_postador WHERE state='waiting' ORDER BY id LIMIT ?"
  ).bind(quota).all();
  if ((rows.results || []).length < quota) {
    const extra = await env.DB.prepare(
      "SELECT slug,code,discipline,payload FROM buffer_postador WHERE state='claimed' AND lease_until<? ORDER BY id LIMIT ?"
    ).bind(now, quota - (rows.results || []).length).all();
    rows = {results: [...(rows.results || []), ...(extra.results || [])]};
  }
  const out = [];
  for (const r of rows.results || []) {
    const u = await env.DB.prepare(
      "UPDATE buffer_postador SET state='claimed',lease_until=? WHERE slug=? AND code=? AND (state='waiting' OR lease_until<?)"
    ).bind(now + 240, r.slug, r.code, now).run();
    if (u.meta.changes) out.push(r);
  }
  return out;
}
export default {
  async fetch(request, env) {
    if (request.headers.get("x-ingest-key") !== env.INGEST_KEY)
      return Response.json({ok:false,error:"unauthorized"}, {status:401});
    await init(env);
    const url = new URL(request.url);
    if (request.method === "GET" && url.pathname === "/status") {
      // Status barato: contadores em meta + ultimos 5 sent pelo indice.
      const meta = await env.DB.prepare("SELECT k,v FROM meta_postador").all();
      const counts = (meta.results || []).filter(r => r.k.startsWith("c_"))
        .map(r => ({state: r.k.slice(2), n: Number(r.v)}));
      const sent = await env.DB.prepare(
        "SELECT slug,discipline FROM buffer_postador WHERE state='sent' ORDER BY id DESC LIMIT 5").all();
      return Response.json({ok:true,counts,meta:meta.results,sent:sent.results});
    }
    if (request.method === "POST" && url.pathname === "/buffer") {
      const body = await request.json().catch(() => ({}));
      const articles = Array.isArray(body.articles) ? body.articles : [];
      if (!articles.length || articles.length > 40)
        return Response.json({ok:false,error:"articles 1..40"}, {status:400});
      let inserted = 0;
      for (const a of articles) {
        if (!a || !a.slug) continue;
        const u = await env.DB.prepare(
          "INSERT OR IGNORE INTO buffer_postador(slug,code,discipline,payload) VALUES(?,?,?,?)"
        ).bind(a.slug, a.code || "", a.discipline || "", JSON.stringify(a)).run();
        inserted += u.meta.changes || 0;
      }
      await bump(env, {waiting: inserted});
      return Response.json({ok:true,inserted,received:articles.length});
    }
    return Response.json({ok:false,error:"not found"}, {status:404});
  },
  async scheduled(event, env, ctx) {
    await init(env);
    const now = Math.floor(event.scheduledTime / 1000);
    const windowId = Math.floor(now / 300);
    const rows = await claim(env, windowId, now);
    if (!rows.length) return; // buffer vazio: nao chama o relay
    let sent = 0, invalid = 0, returned = 0;
    for (let i = 0; i < rows.length; i += 4) {
      const chunk = rows.slice(i, i + 4);
      try {
        const res = await (env.RELAY ? env.RELAY.fetch(env.RELAY_URL, {
          method: "POST", headers: {"content-type":"application/json"},
          body: JSON.stringify({submitter: env.SUBMITTER,
            articles: chunk.map(r => JSON.parse(r.payload))})
        }) : fetch(env.RELAY_URL, {method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({submitter:env.SUBMITTER,articles:chunk.map(r=>JSON.parse(r.payload))})}));
        const out = await res.json().catch(() => ({}));
        await env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES('last_relay',?)")
          .bind(JSON.stringify({at:now,status:res.status,delivered:(out.delivered||[]).length,error:String(out.error||"").slice(0,200)})).run();
        const delivered = new Set((out.delivered || []).map(d => d.slug));
        const reprovados = new Set((out.errors || []).filter(e => e && e.slug).map(e => e.slug));
        for (const r of chunk) {
          if (delivered.has(r.slug)) {
            await env.DB.prepare("UPDATE buffer_postador SET state='sent' WHERE slug=? AND code=?")
              .bind(r.slug, r.code).run(); sent++;
          } else if (res.status === 422 && reprovados.has(r.slug)) {
            await env.DB.prepare("UPDATE buffer_postador SET state='invalid' WHERE slug=? AND code=?")
              .bind(r.slug, r.code).run(); invalid++;
          } else {
            // 429 janela cheia / falha: volta waiting, sem duplicar
            await env.DB.prepare("UPDATE buffer_postador SET state='waiting',lease_until=0 WHERE slug=? AND code=?")
              .bind(r.slug, r.code).run(); returned++;
          }
        }
      } catch {
        for (const r of chunk)
          await env.DB.prepare("UPDATE buffer_postador SET state='waiting',lease_until=0 WHERE slug=? AND code=?")
            .bind(r.slug, r.code).run(); returned++;
      }
    }
    await bump(env, {waiting: -(sent + invalid), sent, invalid});
    await env.DB.prepare("UPDATE window_postador SET sent=sent+? WHERE id=?").bind(sent, windowId).run();
    await env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES('last_tick',?)")
      .bind(JSON.stringify({at:now,claimed:rows.length,sent})).run();
  }
};

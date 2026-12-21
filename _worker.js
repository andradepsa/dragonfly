// Dragonfly worker (Cloudflare Pages, free plan): statistics + identifier
// resolver/registry. Routes (see _routes.json): /api/*, /download, /urn/*
// and /r/* only; every other request stays a free unlimited static asset.
// Storage: D1 database bound as DB (one-time dashboard binding; tables are
// created automatically here). No cookies, no raw IP stored: the visitor
// id is a daily-rotating hash of IP + user agent, so unique readers are
// counted without tracking anyone across days.
const EVENTS = new Set(["view", "pdf_download", "tex_download", "citation_copy",
  "share", "reading_complete", "reading_time", "scroll_depth"]);
const SLUG = /^[a-z0-9][a-z0-9-]{2,120}$/;
const DISCIPLINES = new Set(["Mathematics","Portuguese","English","Chemistry","Physics",
  "History","Geography","Biology","Philosophy","Sociology","Literature",
  "General Knowledge","Computer Science","Game"]);
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|pingdom|uptime|preview|facebookexternalhit|whatsapp|telegram/i;

function cors() {
  return {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
  };
}
function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors() },
  });
}
async function hash(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 24);
}
function clean(v, max = 80) {
  return String(v ?? "").replace(/[\u0000-\u001f<>]/g, "").slice(0, max);
}
function device(ua) {
  if (/ipad|tablet/i.test(ua)) return "Tablet";
  if (/mobi|android|iphone/i.test(ua)) return "Mobile";
  return "Desktop";
}
function browser(ua) {
  if (/edg\//i.test(ua)) return "Edge";
  if (/opr\/|opera/i.test(ua)) return "Opera";
  if (/firefox/i.test(ua)) return "Firefox";
  if (/chrome|crios/i.test(ua)) return "Chrome";
  if (/safari/i.test(ua)) return "Safari";
  return "Other";
}
function os(ua) {
  if (/windows/i.test(ua)) return "Windows";
  if (/android/i.test(ua)) return "Android";
  if (/iphone|ipad|ios/i.test(ua)) return "iOS";
  if (/mac os|macintosh/i.test(ua)) return "macOS";
  if (/linux/i.test(ua)) return "Linux";
  return "Other";
}
let _schemaReady = null;
async function ensureSchema(db) {
  if (!_schemaReady) _schemaReady = _ensureSchema(db).catch((e) => { _schemaReady = null; throw e; });
  return _schemaReady;
}
async function _ensureSchema(db) {
  await db.prepare(`CREATE TABLE IF NOT EXISTS dg_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, day TEXT NOT NULL,
    slug TEXT NOT NULL, discipline TEXT NOT NULL DEFAULT '', event TEXT NOT NULL,
    visitor TEXT NOT NULL DEFAULT '', session TEXT NOT NULL DEFAULT '',
    is_bot INTEGER NOT NULL DEFAULT 0, referrer_host TEXT NOT NULL DEFAULT '',
    utm_source TEXT NOT NULL DEFAULT '', utm_medium TEXT NOT NULL DEFAULT '',
    utm_campaign TEXT NOT NULL DEFAULT '', country TEXT NOT NULL DEFAULT '',
    region TEXT NOT NULL DEFAULT '', city TEXT NOT NULL DEFAULT '',
    device TEXT NOT NULL DEFAULT '', browser TEXT NOT NULL DEFAULT '',
    os TEXT NOT NULL DEFAULT '', language TEXT NOT NULL DEFAULT '',
    latitude REAL, longitude REAL, value REAL NOT NULL DEFAULT 0)`).run();
  // Migration for databases created before the reader map existed.
  for (const col of ["latitude", "longitude"]) {
    try { await db.prepare(`ALTER TABLE dg_events ADD COLUMN ${col} REAL`).run(); } catch { /* already present */ }
  }
  await db.prepare("CREATE INDEX IF NOT EXISTS dg_events_slug_day ON dg_events(slug, day)").run();
  await db.prepare("CREATE INDEX IF NOT EXISTS dg_events_day ON dg_events(day)").run();
  // URL registry (Paulo 2026-12-21): code <-> one exact public https URL,
  // like DOI: register the URL, receive the code; resolve the code, get
  // the URL back. Live registry in D1 (no secret in the browser); the
  // public export endpoint feeds the GitHub backup (program/export_codes.py).
  await db.prepare(`CREATE TABLE IF NOT EXISTS dg_codes (
    code TEXT PRIMARY KEY, url TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL DEFAULT '', created_at INTEGER NOT NULL)`).run();
  await db.prepare(`CREATE TABLE IF NOT EXISTS dg_code_rate (
    visitor TEXT NOT NULL, day TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (visitor, day))`).run();
}
async function record(request, env, data) {
  if (!env.DB) return false;
  const ua = request.headers.get("user-agent") || "";
  const day = new Date().toISOString().slice(0, 10);
  const ip = request.headers.get("cf-connecting-ip") || "";
  const visitor = await hash(`${day}|${env.STATS_SALT || "dragonfly"}|${ip}|${ua}`);
  const cf = request.cf || {};
  await ensureSchema(env.DB);
  await env.DB.prepare(`INSERT INTO dg_events
    (ts,day,slug,discipline,event,visitor,session,is_bot,referrer_host,
     utm_source,utm_medium,utm_campaign,country,region,city,device,browser,os,language,latitude,longitude,value)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)`)
    .bind(Date.now(), day, data.slug, clean(data.discipline, 40), data.event, visitor,
      clean(data.session, 40), BOT.test(ua) ? 1 : 0, clean(data.referrer_host, 120),
      clean(data.utm_source, 60), clean(data.utm_medium, 60), clean(data.utm_campaign, 80),
      clean(cf.country, 8), clean(cf.region, 60), clean(cf.city, 60),
      device(ua), browser(ua), os(ua),
      clean((request.headers.get("accept-language") || "").split(",")[0], 20),
      // Approximate reader location for the map: Cloudflare city-level
      // coordinates rounded to 0.1 degree (~11 km); never a raw IP.
      Number.isFinite(+cf.latitude) ? Math.round(+cf.latitude * 10) / 10 : null,
      Number.isFinite(+cf.longitude) ? Math.round(+cf.longitude * 10) / 10 : null,
      Number.isFinite(+data.value)
        ? Math.max(0, Math.min(+data.value, data.event === "scroll_depth" ? 100 : 86400)) : 0)
    .run();
  return true;
}
const AGG = `
  COALESCE(SUM(event='view' AND is_bot=0),0) AS views,
  COUNT(DISTINCT CASE WHEN event='view' AND is_bot=0 THEN visitor END) AS unique_readers,
  COALESCE(SUM(event='pdf_download' AND is_bot=0),0) AS pdf_downloads,
  COALESCE(SUM(event='tex_download' AND is_bot=0),0) AS tex_downloads,
  COALESCE(SUM(event='citation_copy' AND is_bot=0),0) AS citation_copies,
  COALESCE(SUM(event='share' AND is_bot=0),0) AS shares,
  COALESCE(SUM(event='reading_complete' AND is_bot=0),0) AS reading_completions,
  ROUND(AVG(CASE WHEN event='reading_time' AND is_bot=0 THEN value END),1) AS avg_reading_seconds,
  ROUND(AVG(CASE WHEN event='scroll_depth' AND is_bot=0 THEN value END),1) AS avg_scroll_percent,
  COALESCE(SUM(is_bot),0) AS bot_events,
  COALESCE(SUM(is_bot=0),0) AS total_events, MAX(ts) AS last_event_at`;
async function summary(env, slug, days, discipline) {
  await ensureSchema(env.DB);
  const since = days > 0 ? new Date(Date.now() - days * 864e5).toISOString().slice(0, 10) : "0000-00-00";
  let where = "day>=?"; const args = [since];
  if (slug) { where += " AND slug=?"; args.push(slug); }
  if (discipline) { where += " AND discipline=?"; args.push(discipline); }
  const q = (sql) => env.DB.prepare(sql).bind(...args);
  const totals = await q(`SELECT ${AGG} FROM dg_events WHERE ${where}`).first();
  const papers = slug ? [] : (await q(
    `SELECT slug, discipline, ${AGG} FROM dg_events WHERE ${where}
     GROUP BY slug, discipline ORDER BY views DESC, pdf_downloads DESC LIMIT 5000`).all()).results;
  const daily = (await q(
    `SELECT day, COALESCE(SUM(event='view' AND is_bot=0),0) views,
     COALESCE(SUM(event='pdf_download' AND is_bot=0),0) pdf_downloads,
     COALESCE(SUM(event='tex_download' AND is_bot=0),0) tex_downloads,
     COUNT(DISTINCT CASE WHEN event='view' AND is_bot=0 THEN visitor END) unique_readers
     FROM dg_events WHERE ${where} GROUP BY day ORDER BY day DESC LIMIT 366`).all()).results.reverse();
  const dims = {};
  for (const [key, col] of [["referrers", "referrer_host"], ["countries", "country"],
      ["regions", "region"], ["cities", "city"],
      ["devices", "device"], ["browsers", "browser"], ["operating_systems", "os"],
      ["languages", "language"], ["utm_sources", "utm_source"],
      ["utm_mediums", "utm_medium"], ["utm_campaigns", "utm_campaign"],
      ["disciplines", "discipline"]]) {
    dims[key] = (await q(
      `SELECT ${col} AS name, COALESCE(SUM(event='view' AND is_bot=0),0) views,
       COALESCE(SUM(is_bot=0),0) events FROM dg_events
       WHERE ${where} AND ${col}<>'' GROUP BY ${col} ORDER BY views DESC LIMIT 15`).all()).results;
  }
  const locations = (await q(
    `SELECT country, region, city, latitude, longitude,
     COALESCE(SUM(event='view' AND is_bot=0),0) views,
     COUNT(DISTINCT CASE WHEN event='view' AND is_bot=0 THEN visitor END) unique_readers
     FROM dg_events WHERE ${where} AND latitude IS NOT NULL AND longitude IS NOT NULL
     GROUP BY country, region, city, latitude, longitude
     HAVING views > 0 ORDER BY views DESC LIMIT 200`).all()).results;
  return { slug: slug || null, discipline: discipline || null, days, totals, papers, daily, locations, ...dims };
}
async function serveStats(request, env) {
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (!env.DB) return json({ error: "statistics database not bound yet (bind D1 as DB in Pages settings)" }, 503);
  if (request.method === "POST") {
    let data;
    try { data = await request.json(); } catch { return json({ error: "invalid JSON" }, 400); }
    if (!SLUG.test(data.slug || "") || !EVENTS.has(data.event)) return json({ error: "invalid slug or event" }, 400);
    if (data.discipline && !DISCIPLINES.has(data.discipline)) return json({ error: "invalid discipline" }, 400);
    await record(request, env, data);
    return json({ ok: true });
  }
  if (request.method === "GET") {
    const url = new URL(request.url);
    const slug = url.searchParams.get("slug") || "";
    if (slug && !SLUG.test(slug)) return json({ error: "invalid slug" }, 400);
    const days = Math.min(3650, Math.max(0, parseInt(url.searchParams.get("days") || "0", 10) || 0));
    const discipline = url.searchParams.get("discipline") || "";
    if (discipline && !DISCIPLINES.has(discipline)) return json({ error: "invalid discipline" }, 400);
    return json(await summary(env, slug, days, discipline));
  }
  return json({ error: "method not allowed" }, 405);
}
async function serveDownload(request, env) {
  const url = new URL(request.url);
  const slug = url.searchParams.get("slug") || "";
  const file = url.searchParams.get("file") === "tex" ? "tex" : "pdf";
  const to = url.searchParams.get("to") || "";
  let target;
  try { target = new URL(to); } catch { return json({ error: "invalid download target" }, 400); }
  const allowedHost = target.protocol === "https:" &&
    ["d-fly.pages.dev", "andradepsa.github.io"].includes(target.hostname);
  const allowedPath = target.pathname.endsWith(`/articles/${slug}/article.${file}`);
  const discipline = url.searchParams.get("discipline") || "";
  if (!SLUG.test(slug) || !allowedHost || !allowedPath || (discipline && !DISCIPLINES.has(discipline)))
    return json({ error: "invalid download" }, 400);
  // Count first, but never break the download if statistics are not bound yet.
  try {
    await record(request, env, {
      slug, discipline,
      event: file === "pdf" ? "pdf_download" : "tex_download",
      referrer_host: (() => { try { return new URL(request.headers.get("referer") || "").hostname; } catch { return ""; } })(),
    });
  } catch { /* download continues */ }
  return Response.redirect(target.toString(), 302);
}
async function serveUrn(request, env) {
  // Own URN resolver (internal m10 namespace, not an international registry):
  // /urn/lit000001 or /urn/urn:m10:article:lit000001 -> article page.
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const raw = decodeURIComponent(new URL(request.url).pathname.slice(5)).replace(/^\/+|\/+$/g, "");
  const code = raw.toLowerCase().replace(/^urn:m10:(article:)?/, "");
  if (!/^[a-z]{3}\d{6}$/.test(code)) return json({ error: "invalid URN" }, 400);
  const mapRes = await env.ASSETS.fetch(new URL("/urn-map.json", request.url));
  if (!mapRes.ok) return json({ error: "resolver map unavailable" }, 503);
  const target = (await mapRes.json())[code];
  if (!target) return json({ error: "URN not found", urn: "urn:m10:article:" + code }, 404);
  return Response.redirect(target, 302);
}
function bareCode(v) {
  // Fixed part "Dragonfly-" + 12 changing chars; bare 12 and legacy 10 accepted.
  return String(v || "").replace(/^dragonfly-/i, "");
}
async function staticResolveMap(request, env) {
  try {
    const m = await env.ASSETS.fetch(new URL("/resolve-map.json", request.url));
    if (m.ok) return await m.json();
  } catch { /* fall through to the live registry */ }
  return null;
}
async function liveCode(env, code) {
  // Registered URL for a 12-char code, or null. Never throws into resolving.
  if (!env.DB || !/^[A-Za-z0-9]{12}$/.test(code)) return null;
  try {
    await ensureSchema(env.DB);
    return await env.DB.prepare(
      "SELECT code,url,title FROM dg_codes WHERE code=?").bind(code).first();
  } catch { return null; }
}
async function serveCode(request, env) {
  // Own resolver (Paulo 2026-12-21): /r/Dragonfly-<12> or /r/<12> -> article; legacy <10> too.
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const code = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(3)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{10}([A-Za-z0-9]{2})?$/.test(code)) return json({ error: "invalid code" }, 400);
  const mapRes = await env.ASSETS.fetch(new URL("/resolver-map.json", request.url));
  if (mapRes.ok) {
    const target = (await mapRes.json())[code];
    if (target) return Response.redirect(target, 302);
  }
  const live = await liveCode(env, code);
  if (live) return Response.redirect(live.url, 302);
  return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
}
async function serveResolveApi(request, env) {
  // Public read-only API (Paulo 2026-12-21): free, no sign-up, resolution only.
  // GET /api/resolve/Dragonfly-<12> (or bare <12>, legacy <10>) -> JSON code/title/
  // discipline/url; unknown -> 404 JSON. No posting, no registration.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const code = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(13)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{10}([A-Za-z0-9]{2})?$/.test(code)) return json({ error: "invalid code" }, 400);
  const map = await staticResolveMap(request, env);
  const hit = map && map[code];
  if (hit) {
    const canonical = hit.code || code;
    return json({ code: "Dragonfly-" + canonical, title: hit.title,
      discipline: hit.discipline, url: hit.url,
      resolver: "https://d-fly.pages.dev/r/Dragonfly-" + canonical });
  }
  const live = await liveCode(env, code);
  if (live) return json({ code: "Dragonfly-" + live.code,
    title: live.title || null, discipline: "Registered URL", url: live.url,
    resolver: "https://d-fly.pages.dev/r/Dragonfly-" + live.code });
  return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
}
function privateHost(host) {
  // SSRF guard: only public https hosts may be registered or fetched.
  const h = String(host || "").toLowerCase().replace(/\.$/, "");
  if (!h || h === "localhost" || /\.(local|internal|home|lan|invalid|test|example)$/.test(h)
      || !h.includes(".")) return true;
  const v4 = h.match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/);
  if (v4) {
    const [a, b] = [+v4[1], +v4[2]];
    return a === 0 || a === 10 || a === 127 || a >= 224
      || (a === 100 && b >= 64 && b <= 127) || (a === 169 && b === 254)
      || (a === 172 && b >= 16 && b <= 31) || (a === 192 && (b === 0 || b === 88 || b === 168))
      || (a === 198 && (b === 18 || b === 19 || b === 51))
      || (a === 203 && b === 0) || v4.slice(1).some((x) => +x > 255);
  }
  if (h.includes(":")) {  // IPv6 literal: only global unicast 2000::/3 passes
    const first = h.replace(/^\[|\]$/g, "").split(":")[0];
    const n = first === "" ? 0 : parseInt(first, 16);
    return !(n >= 0x2000 && n <= 0x3fff);
  }
  return false;
}
function normalizeUrl(raw) {
  // One exact URL, one code (Paulo 2026-12-21): keep path and query exactly
  // as given (a different query is a different page/video); only safe
  // normalization: https only, lower-case host, default port and fragment
  // dropped. Credentials in the URL are refused, never stored.
  let u;
  try { u = new URL(String(raw || "").trim()); } catch { return null; }
  if (u.protocol !== "https:" || u.username || u.password) return null;
  if (u.port && u.port !== "443") return null;
  if (privateHost(u.hostname)) return null;
  if (u.hostname === "d-fly.pages.dev" && /^\/(r|api|urn)(\/|$)/.test(u.pathname))
    return null;  // no resolver loops
  u.hash = ""; u.port = "";
  return u.toString();
}
function decodeEntities(t) {
  return t.replace(/&(#x?[0-9a-fA-F]+|[a-zA-Z]+);/g, (m, e) => {
    if (e[0] === "#") {
      const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      return Number.isFinite(n) && n > 0 && n < 0x110000 ? String.fromCodePoint(n) : m;
    }
    return { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " " }[e] || m;
  });
}
async function fetchTitle(url) {
  // Complementary data from the original page (Paulo 2026-12-21): its title.
  // Best-effort only: any failure registers the URL without a title, never
  // an invented one. Manual redirects re-validated hop by hop, 5 s timeout,
  // 256 KB cap, HTML only.
  let current = url;
  for (let hop = 0; hop <= 3; hop++) {
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), 5000);
    let res;
    try {
      res = await fetch(current, { redirect: "manual", signal: ctl.signal,
        headers: { "user-agent": "Dragonfly resolver title check (+https://d-fly.pages.dev/resolver)",
          accept: "text/html,application/xhtml+xml" } });
    } catch { clearTimeout(timer); return ""; }
    clearTimeout(timer);
    if (res.status >= 300 && res.status < 400) {
      const loc = res.headers.get("location");
      if (!loc || hop === 3) return "";
      let next;
      try { next = new URL(loc, current).toString(); } catch { return ""; }
      current = normalizeUrl(next);
      if (!current) return "";
      continue;
    }
    if (!res.ok || !/text\/html|application\/xhtml/i.test(res.headers.get("content-type") || ""))
      return "";
    let text = "";
    try {
      const reader = res.body.getReader(); const dec = new TextDecoder();
      while (text.length < 262144) {
        const { done, value } = await reader.read();
        if (done) break;
        text += dec.decode(value, { stream: true });
        if (/<\/head>/i.test(text)) break;
      }
      try { await reader.cancel(); } catch { /* done reading */ }
    } catch { return ""; }
    const pick = (re) => { const m = text.match(re); return m ? m[1] : ""; };
    const raw = pick(/<meta[^>]+property=["']og:title["'][^>]+content=["']([^"']+)["']/i)
      || pick(/<meta[^>]+content=["']([^"']+)["'][^>]+property=["']og:title["']/i)
      || pick(/<meta[^>]+name=["']twitter:title["'][^>]+content=["']([^"']+)["']/i)
      || pick(/<title[^>]*>([\s\S]*?)<\/title>/i);
    return clean(decodeEntities(raw).replace(/\s+/g, " ").trim(), 300);
  }
  return "";
}
function mintSuffix() {
  const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
  let suffix = ""; const b = new Uint8Array(24);
  while (suffix.length < 12) {
    crypto.getRandomValues(b);
    for (const x of b) if (x < 248 && suffix.length < 12) suffix += A[x % 62];
  }
  return suffix;
}
async function serveRegisterApi(request, env) {
  // Register a URL, receive its Dragonfly-<12> code (Paulo 2026-12-21, the
  // DOI model): POST /api/register {"url":"https://..."} -> code bound to
  // that exact URL; the same URL again returns the same code. No sign-up,
  // no personal data, no paper posting. GET /api/register/export is the
  // public registry export that feeds the GitHub backup.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  const pathname = new URL(request.url).pathname;
  if (!env.DB) return json({ error: "registry database not bound yet (bind D1 as DB in Pages settings)" }, 503);
  await ensureSchema(env.DB);
  if (pathname === "/api/register/export") {
    if (request.method !== "GET" && request.method !== "HEAD")
      return json({ error: "method not allowed" }, 405);
    const rows = (await env.DB.prepare(
      "SELECT code,url,title,created_at FROM dg_codes ORDER BY created_at,code LIMIT 10000").all()).results;
    return json({ count: rows.length, codes: rows.map((r) => ({
      code: "Dragonfly-" + r.code, url: r.url, title: r.title || null,
      created_at: new Date(r.created_at).toISOString() })) });
  }
  if (request.method !== "POST") return json({ error: "method not allowed" }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ error: "invalid JSON" }, 400); }
  if (data.website) return json({ error: "invalid registration" }, 400);  // honeypot
  const url = normalizeUrl(data.url);
  if (!url) return json({ error: "only a public https URL without credentials can be registered" }, 400);
  const reply = (row, existing, status) => json({ code: "Dragonfly-" + row.code,
    url: row.url, title: row.title || null, existing,
    resolver: "https://d-fly.pages.dev/r/Dragonfly-" + row.code }, status);
  // A Dragonfly article URL already has its code: return that one.
  const map = await staticResolveMap(request, env);
  if (map) for (const hit of Object.values(map))
    if (hit.url === url) return reply({ code: hit.code, url, title: hit.title }, true, 200);
  const found = await env.DB.prepare(
    "SELECT code,url,title FROM dg_codes WHERE url=?").bind(url).first();
  if (found) return reply(found, true, 200);
  // Anti-spam without accounts: max 20 new registrations/day per visitor
  // (daily-rotating hash, raw IP never stored) and 500/day in total.
  const ua = request.headers.get("user-agent") || "";
  const day = new Date().toISOString().slice(0, 10);
  const visitor = await hash(`${day}|${env.STATS_SALT || "dragonfly"}|${request.headers.get("cf-connecting-ip") || ""}|${ua}`);
  await env.DB.prepare(`INSERT INTO dg_code_rate (visitor,day,n) VALUES (?,?,1)
    ON CONFLICT(visitor,day) DO UPDATE SET n=n+1`).bind(visitor, day).run();
  const mine = await env.DB.prepare(
    "SELECT n FROM dg_code_rate WHERE visitor=? AND day=?").bind(visitor, day).first();
  const total = await env.DB.prepare(
    "SELECT COALESCE(SUM(n),0) AS n FROM dg_code_rate WHERE day=?").bind(day).first();
  if ((mine && mine.n > 20) || (total && total.n > 500))
    return json({ error: "daily registration limit reached, try again tomorrow" }, 429);
  const title = await fetchTitle(url);
  for (let attempt = 0; attempt < 8; attempt++) {
    const code = mintSuffix();
    if (map && map[code]) continue;
    try {
      await env.DB.prepare(
        "INSERT INTO dg_codes (code,url,title,created_at) VALUES (?,?,?,?)")
        .bind(code, url, title, Date.now()).run();
      return reply({ code, url, title }, false, 201);
    } catch {
      const raced = await env.DB.prepare(
        "SELECT code,url,title FROM dg_codes WHERE url=?").bind(url).first();
      if (raced) return reply(raced, true, 200);
      // otherwise the code collided: mint another, without replacement
    }
  }
  return json({ error: "could not mint a free code, try again" }, 503);
}
async function serveGenerateApi(request, env) {
  // Loose codes ended (Paulo 2026-12-21): a code is now generated by
  // registering the URL it points to, exactly like DOI.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  return json({ error: "register a URL to receive its code",
    register: "POST https://d-fly.pages.dev/api/register",
    example: { url: "https://example.org/paper" } }, 400);
}
function searchLinks(code) {
  const q = encodeURIComponent('"' + code + '"');
  return {
    google: "https://www.google.com/search?q=" + q,
    bing: "https://www.bing.com/search?q=" + q,
    duckduckgo: "https://duckduckgo.com/?q=" + q,
  };
}
async function serveSearchApi(request, env) {
  // Public read-only API (Paulo 2026-12-21): GET /api/search/Dragonfly-<12>
  // (or bare <12>) -> JSON with exact web searches (quoted) to find where a
  // code was placed on an external page or comment, plus whether it is
  // registered here. No sign-up, nothing stored, no personal data. Web
  // search depends on indexing: not instant, never private/hidden places.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const suffix = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(12)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{12}$/.test(suffix)) return json({ error: "invalid code" }, 400);
  const code = "Dragonfly-" + suffix;
  let registered = false, article = null;
  const map = await staticResolveMap(request, env);
  const hit = map && map[suffix];
  if (hit) { registered = true;
    article = { title: hit.title, discipline: hit.discipline, url: hit.url }; }
  if (!registered) {
    const live = await liveCode(env, suffix);
    if (live) { registered = true;
      article = { title: live.title || null, discipline: "Registered URL", url: live.url }; }
  }
  return json({ code, registered, article,
    resolver: "https://d-fly.pages.dev/r/" + code,
    search: searchLinks(code),
    note: "Exact web search for this code. It only finds the code after a search engine indexes that page: not instant, and it cannot find a code in a private, hidden or login-only place." });
}
export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    if (pathname === "/api/generate") return serveGenerateApi(request, env);
    if (pathname === "/api/register" || pathname.startsWith("/api/register/"))
      return serveRegisterApi(request, env);
    if (pathname === "/api/search" || pathname.startsWith("/api/search/")) return serveSearchApi(request, env);
    if (pathname === "/api/stats") return serveStats(request, env);
    if (pathname === "/api/resolve" || pathname.startsWith("/api/resolve/")) return serveResolveApi(request, env);
    if (pathname === "/download") return serveDownload(request, env);
    if (pathname === "/urn" || pathname.startsWith("/urn/")) return serveUrn(request, env);
    if (pathname === "/r" || pathname.startsWith("/r/")) return serveCode(request, env);
    return env.ASSETS.fetch(request);
  },
};

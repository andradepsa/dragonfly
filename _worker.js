// Dragonfly statistics worker (Cloudflare Pages, free plan).
// Routes (see _routes.json): /api/stats and /download only; every other
// request stays a free unlimited static asset.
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
async function serveCode(request, env) {
  // Own resolver (Paulo 2026-12-21): /r/Dragonfly-<12> or /r/<12> -> article; legacy <10> too.
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const code = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(3)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{10}([A-Za-z0-9]{2})?$/.test(code)) return json({ error: "invalid code" }, 400);
  const mapRes = await env.ASSETS.fetch(new URL("/resolver-map.json", request.url));
  if (!mapRes.ok) return json({ error: "resolver map unavailable" }, 503);
  const target = (await mapRes.json())[code];
  if (!target) return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
  return Response.redirect(target, 302);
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
  const mapRes = await env.ASSETS.fetch(new URL("/resolve-map.json", request.url));
  if (!mapRes.ok) return json({ error: "resolver map unavailable" }, 503);
  const hit = (await mapRes.json())[code];
  if (!hit) return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
  const canonical = hit.code || code;
  return json({ code: "Dragonfly-" + canonical, title: hit.title,
    discipline: hit.discipline, url: hit.url,
    resolver: "https://d-fly.pages.dev/r/Dragonfly-" + canonical });
}
async function serveGenerateApi(request, env) {
  // Public read-only API (Paulo 2026-12-21): GET /api/generate -> JSON with a
  // fresh Dragonfly-<12> code for the caller to use and cite. Nothing is
  // stored, no sign-up, no personal data. A generated code only resolves to
  // an article once registered and published on Dragonfly.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  // NOID model: mint without replacement against the bound registry, so a
  // generated code never collides with a code already bound to an article.
  let bound = {};
  try { const m = await env.ASSETS.fetch(new URL("/resolve-map.json", request.url));
    if (m.ok) bound = await m.json(); } catch { /* registry check is best-effort */ }
  const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
  let suffix = ""; const b = new Uint8Array(24);
  while (!suffix || bound[suffix]) {
    suffix = "";
    while (suffix.length < 12) {
      crypto.getRandomValues(b);
      for (const x of b) if (x < 248 && suffix.length < 12) suffix += A[x % 62];
    }
  }
  const code = "Dragonfly-" + suffix;
  return json({ code, resolver: "https://d-fly.pages.dev/r/" + code,
    note: "Fresh code for you to use and cite. Nothing was stored. It resolves to an article only once registered and published on Dragonfly." });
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
  const mapRes = await env.ASSETS.fetch(new URL("/resolve-map.json", request.url));
  if (mapRes.ok) {
    const hit = (await mapRes.json())[suffix];
    if (hit) { registered = true;
      article = { title: hit.title, discipline: hit.discipline, url: hit.url }; }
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
    if (pathname === "/api/search" || pathname.startsWith("/api/search/")) return serveSearchApi(request, env);
    if (pathname === "/api/stats") return serveStats(request, env);
    if (pathname === "/api/resolve" || pathname.startsWith("/api/resolve/")) return serveResolveApi(request, env);
    if (pathname === "/download") return serveDownload(request, env);
    if (pathname === "/urn" || pathname.startsWith("/urn/")) return serveUrn(request, env);
    if (pathname === "/r" || pathname.startsWith("/r/")) return serveCode(request, env);
    return env.ASSETS.fetch(request);
  },
};

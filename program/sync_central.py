#!/usr/bin/env python3
"""Lean central sync (Paulo 2026-12-22): only what is NOT indexed yet.

Old way: regenerate everything (all data files, hundreds of listing
pages, fixed pages, maps, feed, sitemap) every 10 minutes.
This way: read the 14 discipline listings, compare slugs with the
central index, and touch ONLY the new papers. Done is done: no
history kept, nothing already indexed is rechecked or rewritten.
"""
import concurrent.futures, datetime, hashlib, html, json, math, pathlib, re, urllib.request
from common import R, CFG, slugify, bare_code, display_code, mint_code, CODE_ALPHABET

BASE = "https://d-fly.pages.dev/"
# Scoreboard day = indexing day (Paulo 2026-12-22), not the paper date.
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8"))
    except Exception: return d
def write(p, text):
    if p.exists() and p.read_text(encoding="utf-8") == text: return False
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8"); return True
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Dragonfly-sync/2.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))
def listing(p):
    raw = f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles.json"
    for url in (raw, p["articles_json"]):
        try:
            rows = fetch(url)
            if isinstance(rows, list): return p, rows
        except Exception: continue
    raise SystemExit(f"sync aborted: cannot fetch {p['articles_json']}; central left untouched")
def light(a, code, legacy=""):
    return {"slug": a["slug"], "title": a.get("title", ""), "discipline": a.get("discipline", ""),
            "published_at": a.get("published_at", ""), "indexed_at": NOW, "published_long": a.get("published_long", ""),
            "article_type": a.get("article_type", ""), "code": code, "legacy_code": legacy,
            "author": a.get("author", ""), "base": BASE}

# 1. What is already indexed (central index shards = the done list).
manifest = load(R / "articles-index.json", {})
entries = []
for shard in manifest.get("shards", []):
    entries += load(R / shard, [])
known = {e["slug"] for e in entries
         if (R / "data" / f"{e['slug']}.json").exists()
         and (R / "data" / f"{e['slug']}.json").stat().st_size > 2}
entries = [e for e in entries if e["slug"] in known]
registry = load(R / "code-registry.json", {})
legacy = load(R / "code-legacy.json", {})

# 2. What arrived in the disciplines (14 listings, in parallel).
with concurrent.futures.ThreadPoolExecutor(max_workers=14) as ex:
    found = list(ex.map(listing, CFG["projects"]))
new = []
for p, rows in found:
    for a in rows:
        if isinstance(a, dict) and a.get("slug") and a["slug"] not in known:
            new.append((p, a)); known.add(a["slug"])
new.sort(key=lambda pa: str(pa[1].get("published_at", "")), reverse=True)
if not new:
    print("sync: nothing new; central already indexed"); raise SystemExit(0)

# 3. Only the new papers: fetch article.json, write data/<slug>.json,
#    register the code. A paper without article.json waits for next sync.
def article(pa):
    p, a = pa; slug = a["slug"]
    for url in (f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles/{slug}/article.json",
                f"{p['url']}articles/{slug}/article.json"):
        try: return pa, fetch(url)
        except Exception: continue
    return pa, None
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    fetched = list(ex.map(article, new))
taken = {bare_code(c) for c in registry.values()} | {bare_code(c) for c in legacy.values()}
rmap = load(R / "resolver-map.json", {}); amap = load(R / "resolve-map.json", {})
done, waiting = [], []
for (p, a), obj in fetched:
    slug = a["slug"]
    if not isinstance(obj, dict):
        waiting.append(slug); continue
    code = bare_code(registry.get(slug) or a.get("code") or obj.get("code"))
    leg = ""
    if code and len(code) == 10:
        leg = code; legacy[slug] = code
        h = hashlib.sha256(f"{slug}:{code}".encode()).digest()
        code = code + CODE_ALPHABET[h[0] % 62] + CODE_ALPHABET[h[1] % 62]
    if not code:
        code = mint_code(taken)
    taken.add(code); registry[slug] = code
    obj["code"] = display_code(code)
    obj["canonical"] = f"{BASE}articles/{slug}/"
    fb = p["url"].rstrip("/")
    obj["pdf_url"] = f"{fb}/articles/{slug}/article.pdf"
    obj["tex_url"] = f"{fb}/articles/{slug}/article.tex"
    write(R / "data" / f"{slug}.json", json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
    url = f"{BASE}articles/{slug}/"
    for k in (code, leg):
        if k:
            rmap[k] = url
            amap[k] = {"code": code, "title": a.get("title", ""), "discipline": a.get("discipline", ""), "url": url}
    entries.append(light(a, code, leg)); done.append((p, a, code))
if not done:
    print(f"sync: {len(waiting)} new paper(s) without article.json, waiting: {', '.join(waiting)}")
    raise SystemExit(0)

# 4. Index/manifest/maps: rewrite only files whose content changed.
entries.sort(key=lambda e: str(e.get("indexed_at") or e.get("published_at", "")), reverse=True)
shards = []
for i in range(0, len(entries), 1000):
    fn = f"articles-index/{i // 1000 + 1:04d}.json"; shards.append(fn)
    write(R / fn, json.dumps(entries[i:i + 1000], ensure_ascii=False, separators=(",", ":")))
disc_shards = dict(manifest.get("discipline_shards", {}))
for disc in {a.get("discipline", "") for _, a, _ in done}:
    mine = [e for e in entries if e.get("discipline") == disc]; files = []
    for i in range(0, max(1, len(mine)), 1000):
        fn = f"articles-index/by-discipline/{slugify(disc)}-{i // 1000 + 1:04d}.json"; files.append(fn)
        write(R / fn, json.dumps(mine[i:i + 1000], ensure_ascii=False, separators=(",", ":")))
    disc_shards[disc] = files
by_day, by_disc = {}, {}
for e in entries:
    d = str(e.get("indexed_at") or e.get("published_at", ""))[:10]
    if d: by_day[d] = by_day.get(d, 0) + 1
    by_disc[e.get("discipline", "")] = by_disc.get(e.get("discipline", ""), 0) + 1
write(R / "articles-index.json", json.dumps({
    "total": len(entries), "page_size": 10, "shard_size": 1000,
    "pages": max(1, math.ceil(len(entries) / 10)), "shards": shards,
    "by_day": by_day, "by_discipline": by_disc, "discipline_shards": disc_shards,
    "latest": entries[:12]}, ensure_ascii=False, separators=(",", ":")))
write(R / "code-registry.json", json.dumps(registry, ensure_ascii=False, indent=1, sort_keys=True))
write(R / "code-legacy.json", json.dumps(legacy, ensure_ascii=False, indent=1, sort_keys=True))
write(R / "resolver-map.json", json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
write(R / "resolve-map.json", json.dumps(amap, ensure_ascii=False, separators=(",", ":")))

# 5. Sitemap + feed: append only the new URLs/entries.
sm = sorted(R.glob("sitemap-articles-*.xml"))
if sm:
    t = sm[-1].read_text(encoding="utf-8")
    add = "".join(f"<url><loc>{BASE}articles/{a['slug']}/</loc>"
                  f"<lastmod>{a.get('published_at','')}</lastmod></url>\n" for _, a, _ in done)
    write(sm[-1], t.replace("</urlset>", add + "</urlset>"))
feed = R / "feed.xml"
if feed.exists():
    t = feed.read_text(encoding="utf-8")
    add = "".join(
        f"<entry><title>{html.escape(a.get('title',''))}</title>"
        f"<link href=\"{BASE}articles/{a['slug']}/\"/>"
        f"<id>{BASE}articles/{a['slug']}/</id>"
        f"<updated>{a.get('published_at','')}</updated>"
        f"<summary>{html.escape(str(a.get('abstract',''))[:500])}</summary></entry>"
        for _, a, _ in done)
    t = re.sub(r"<updated>[^<]*</updated>", f"<updated>{done[0][1].get('published_at','')}</updated>", t, count=1)
    write(feed, t.replace("<rights>CC BY 4.0</rights>", "<rights>CC BY 4.0</rights>" + add, 1))

# 6. Verify ONLY the new codes (registered, exact URL, data file present).
errors = []
for _, a, code in done:
    slug = a["slug"]; url = f"{BASE}articles/{slug}/"
    if rmap.get(code) != url: errors.append(f"{slug}: code not registered to {url}")
    if (amap.get(code) or {}).get("url") != url: errors.append(f"{slug}: resolve-map entry wrong")
    if not (R / "data" / f"{slug}.json").exists(): errors.append(f"{slug}: data file missing")
    if not re.fullmatch(r"[A-Za-z0-9]{12}", code): errors.append(f"{slug}: invalid code {code}")
print(f"sync: {len(done)} new paper(s) indexed, total {len(entries)}"
      + (f", {len(waiting)} waiting article.json: {', '.join(waiting)}" if waiting else ""))
for _, a, code in done:
    print(f"  + {a.get('discipline','')} {a['slug']} Dragonfly-{code}")
if errors:
    print("SYNC FAILED:\n" + "\n".join(errors)); raise SystemExit(1)

#!/usr/bin/env python3
"""Lean central sync (Paulo 2026-12-22): only what is NOT indexed yet.

Old way: regenerate everything (all data files, hundreds of listing
pages, fixed pages, maps, feed, sitemap) every 10 minutes.
This way: read the 14 discipline listings, compare slugs with the
central index, and touch ONLY the new papers. Done is done: no
history kept, nothing already indexed is rechecked or rewritten.
"""
import concurrent.futures, datetime, hashlib, html, json, math, pathlib, re, time, urllib.request
from common import R, CFG, slugify, bare_code, display_code, mint_code, CODE_ALPHABET

BASE = "https://d-fly.pages.dev/"
# Scoreboard day = indexing day (Paulo 2026-12-22), not the paper date.
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"); START = time.monotonic(); CHANGED = []; log = lambda msg: print(f"[sync {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}] {msg}", flush=True); finish = lambda summary: (log(f"FIM UTC={datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} duracao={time.monotonic() - START:.1f}s"), log(f"RESUMO: {summary}")); pname = lambda p: p.get("name") or p.get("discipline") or p.get("repository") or "?"; log(f"INICIO UTC={NOW} etapa=carregar-indice-central disciplinas_configuradas={len(CFG.get('projects', []))}")
def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e: log(f'ERRO etapa=ler-arquivo-local arquivo={p} erro={type(e).__name__}: {e}'); return d
def write(p, text):
    if p.exists() and p.read_text(encoding="utf-8") == text: log(f'arquivo-sem-mudanca {p}'); return False
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8"); CHANGED.append(str(p)); log(f'arquivo-alterado {p} bytes={len(text.encode())}'); return True
def fetch(url):
    log(f'fetch INICIO url={url}'); req = urllib.request.Request(url, headers={"User-Agent": "Dragonfly-sync/2.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8")); log(f'fetch OK url={url} tipo={type(data).__name__}'); return data
def listing(p):
    raw = f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles.json"
    for url in (raw, p["articles_json"]):
        try:
            rows = fetch(url)
            if isinstance(rows, list): log(f'disciplina={pname(p)} etapa=ler-listagem OK url={url} artigos={len(rows)}'); return p, rows
        except Exception as e: log(f'ERRO etapa=fetch url={url} erro={type(e).__name__}: {e}'); continue
    log(f'::error::ERRO etapa=ler-listagem disciplina={pname(p)} url={p["articles_json"]} central-nao-tocado'); finish(f'ERRO etapa=ler-listagem disciplina={pname(p)}'); raise SystemExit(1)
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
legacy = load(R / "code-legacy.json", {}); TOTAL_ANTES = len(entries); log(f'etapa=indice-central total_antes={TOTAL_ANTES} manifest_total={manifest.get("total")} shards={manifest.get("shards")} slugs_conhecidos={len(known)} registry={len(registry)} legacy={len(legacy)}')

# 2. What arrived in the disciplines (14 listings, in parallel).
with concurrent.futures.ThreadPoolExecutor(max_workers=14) as ex:
    found = list(ex.map(listing, CFG["projects"]))
new = []
for p, rows in found:
    for a in rows:
        if isinstance(a, dict) and a.get("slug") and a["slug"] not in known:
            new.append((p, a)); known.add(a["slug"]); log(f"disciplina={pname(p)} NOVO slug={a['slug']} published_at={a.get('published_at') or 'AUSENTE/VAZIA'} discipline={a.get('discipline')}")
new.sort(key=lambda pa: str(pa[1].get("published_at", "")), reverse=True); log(f'etapa=comparacao novos_total={len(new)} slugs_novos={[a["slug"] for p, a in new]}'); [log(f'disciplina={pname(p)} artigos_recebidos={len(rows)} novos={sum(1 for q, x in new if q is p)} pulados_ja_indexados_ou_repetidos={sum(1 for a in rows if isinstance(a, dict) and a.get("slug") and a["slug"] not in [x["slug"] for q, x in new if q is p])} pulados_sem_slug={sum(1 for a in rows if not isinstance(a, dict) or not a.get("slug"))} sem_data={sum(1 for a in rows if isinstance(a, dict) and not a.get("published_at"))} mais_recentes_na_listagem={[(a.get("slug"), a.get("published_at")) for a in rows[:3] if isinstance(a, dict)]}') for p, rows in found]
if not new:
    log(f'NOVOS 0: nenhuma listagem trouxe slug fora do indice; total_antes={TOTAL_ANTES} total_depois={TOTAL_ANTES} arquivos_alterados=0 commit/push=nada mudou'); finish(f'INDEXOU 0 / NOVOS 0 / total {TOTAL_ANTES}->{TOTAL_ANTES}'); raise SystemExit(0)

# 3. Only the new papers: fetch article.json, write data/<slug>.json,
#    register the code. A paper without article.json waits for next sync.
def article(pa):
    p, a = pa; slug = a["slug"]
    for url in (f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles/{slug}/article.json",
                f"{p['url']}articles/{slug}/article.json"):
        try: return pa, fetch(url)
        except Exception as e: log(f'ERRO etapa=fetch url={url} erro={type(e).__name__}: {e}'); continue
    return pa, None
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    fetched = list(ex.map(article, new))
taken = {bare_code(c) for c in registry.values()} | {bare_code(c) for c in legacy.values()}
rmap = load(R / "resolver-map.json", {}); amap = load(R / "resolve-map.json", {})
done, waiting = [], []
for (p, a), obj in fetched:
    slug = a["slug"]
    if not isinstance(obj, dict):
        waiting.append(slug); log(f'::error::ERRO etapa=buscar-article.json disciplina={pname(p)} slug={slug} resultado={type(obj).__name__} (fetch falhou nas URLs acima ou JSON nao-objeto)'); continue
    log(f'disciplina={pname(p)} slug={slug} article.json OK campos={sorted(obj)}'); code = bare_code(registry.get(slug) or a.get("code") or obj.get("code"))
    leg = ""
    if code and len(code) == 10:
        leg = code; legacy[slug] = code
        h = hashlib.sha256(f"{slug}:{code}".encode()).digest()
        code = code + CODE_ALPHABET[h[0] % 62] + CODE_ALPHABET[h[1] % 62]
    if not code:
        code = mint_code(taken)
    taken.add(code); registry[slug] = code; log(f'slug={slug} codigo-registrado={code} legacy={leg or "-"}')
    obj["code"] = display_code(code)
    obj["canonical"] = f"{BASE}articles/{slug}/"
    fb = p["url"].rstrip("/")
    obj["pdf_url"] = f"{fb}/articles/{slug}/article.pdf"
    obj["tex_url"] = f"{fb}/articles/{slug}/article.tex"
    gravou = write(R / "data" / f"{slug}.json", json.dumps(obj, ensure_ascii=False, separators=(",", ":"))); log(f'slug={slug} data-gravada={gravou} arquivo=data/{slug}.json')
    url = f"{BASE}articles/{slug}/"
    for k in (code, leg):
        if k:
            rmap[k] = url
            amap[k] = {"code": code, "title": a.get("title", ""), "discipline": a.get("discipline", ""), "url": url}
    entries.append(light(a, code, leg)); done.append((p, a, code)); log(f'INDEXADO disciplina={pname(p)} slug={slug} codigo={code} indexados_ate_agora={len(done)} total_parcial={len(entries)}')
if not done:
    log(f'::error::ERRO etapa=buscar-article.json novos={len(new)} indexados=0 aguardando={waiting} total_antes={TOTAL_ANTES} total_depois={TOTAL_ANTES} arquivos_alterados={CHANGED}'); finish(f'INDEXOU 0 / NOVOS {len(new)} / ERRO etapa=buscar-article.json aguardando={waiting} total {TOTAL_ANTES}->{TOTAL_ANTES}')
    raise SystemExit(1)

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
log(f'etapa=verificacao erros={errors} total_antes={TOTAL_ANTES} total_depois={len(entries)} indexados={len(done)} aguardando={waiting} arquivos_alterados={len(CHANGED)} {CHANGED}'); log('commit/push: etapa seguinte do workflow (git commit/push); arquivos_alterados=0 significa nada mudou'); finish(f'INDEXOU {len(done)} / NOVOS {len(new)} / AGUARDANDO {len(waiting)} / total {TOTAL_ANTES}->{len(entries)}' + (' / ERRO etapa=verificacao ' + str(errors) if errors else '') + (' / ERRO etapa=buscar-article.json (parcial)' if waiting else '')); print(f"sync: {len(done)} new paper(s) indexed, total {len(entries)}"
      + (f", {len(waiting)} waiting article.json: {', '.join(waiting)}" if waiting else ""))
for _, a, code in done:
    print(f"  + {a.get('discipline','')} {a['slug']} Dragonfly-{code}")
if errors:
    print("SYNC FAILED:\n" + "\n".join(errors)); raise SystemExit(1)
# 7. Programinha a parte (sem alterar o indexador): corrige PDF, LaTeX e
# identificador. Regras genericas em _redirects: 1a vez vale p/ todo o
# site; depois, artigo novo ja nasce coberto. So acrescenta o que falta.
def fix_links():
    rules = [
        "/r/Dragonfly-:code /resolver.html?code=Dragonfly-:code 200",
        "/r/:code /resolver.html?code=:code 200",
        "/urn/:code /resolver.html?code=:code 200",
        "/api/resolve/Dragonfly-:code /resolver.html?code=Dragonfly-:code 200",
        "/api/resolve/:code /resolver.html?code=:code 200",
        "/download /resolver.html 200",
    ]
    p = R / "_redirects"
    old = p.read_text(encoding="utf-8") if p.exists() else ""
    add = [r for r in rules if r not in old]
    if add:
        write(p, old.rstrip("\n") + "\n" + "\n".join(add) + "\n")
    log(f"etapa=fix_links regras_adicionadas={len(add)}")
fix_links()

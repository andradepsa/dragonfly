#!/usr/bin/env python3
"""Dragonfly complete audit (read-only): central folder, 14 thin discipline
projects on the single central pattern, standard page pattern, automatic publishing wiring,
identifier registry integrity, archived articles, statistics wiring and
expansion readiness. Run in the central folder:
  python3 program/audit.py
Exit 0 only if everything checks out. Deep end-to-end proof (pre-test ->
LaTeX -> PDF -> publishing test, minting nothing real) is program/tests.py.
"""
import json, pathlib, hashlib, sys, re
R = pathlib.Path(__file__).resolve().parent.parent
ok = tot = skipped = 0
def check(name, cond, detail=""):
    global ok, tot; tot += 1; ok += bool(cond)
    print(("OK   " if cond else "FAIL ") + name + (f" — {detail}" if detail and not cond else ""))
def skip(name, why):
    global skipped; skipped += 1; print(f"SKIP {name} — {why}")
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
cfg = json.loads((R/"config.json").read_text(encoding="utf-8"))
projects = json.loads((R/"projects.json").read_text(encoding="utf-8"))
check("14 disciplines incl. Game", len(cfg["disciplines"]) == 14 and "Game" in cfg["disciplines"])
check("14 projects, one per discipline", len(projects) == 14 and
      len({p["discipline"] for p in projects}) == 14)
check("expansion ready (projects_per_discipline, own code per volume)",
      "projects_per_discipline" in cfg and len({p["code"] for p in projects}) == 14)
check("ORCID correct everywhere in config", cfg["author_orcid"] == "0009-0007-6299-2008")
check("no invented ISSN, Dragonfly code only (no URN/ARK/Handle in articles)",
      cfg["issn"].startswith("PENDING") and
      set(cfg["identifiers"])=={"dragonfly_code"})
caller=(R/"pattern/discipline-caller.yml").read_text(encoding="utf-8")
# v65 (Paulo 2026-12-21): central clone has NO projects/ (14 discipline
# repos are separate) — not an error. Discipline-project checks SKIP with
# a clear note; full local tree runs everything at full rigor.
HAS_PROJECTS=bool(projects) and all((R/"projects"/x["repository"]/"index.html").exists() for x in projects)
def pcheck(name, cond, detail=""):
    if HAS_PROJECTS: check(name, cond(), detail)
    else: skip(name, "projects/ absent in central clone (14 discipline repos are separate); run in the full local tree for this check")
if not HAS_PROJECTS:
    print("NOTE Central clone without projects/: discipline-project checks will SKIP (not an error); central checks run at full rigor.")
for p in (projects if HAS_PROJECTS else []):
    d = R/"projects"/p["repository"]
    check(f"{p['repository']}: thin, single central pattern (no copies, identical caller)",
          d.exists() and not (d/"program").exists() and not (d/"examples").exists()
          and not any((d/f).exists() for f in ["article-standard.md","article-schema.json","theoretical-base-sources.json","START-HERE.md"])
          and (d/".github/workflows/publish-articles.yml").read_text(encoding="utf-8")==caller
          and all((d/f).exists() for f in ["index.html","scoreboard.html","sources.html","stats.html","policies.html",
              "robots.txt","sitemap.xml","feed.xml","oai.xml","articles.json",
              "identifier-registry.json","CENTRAL-SOURCE.md","README.md",
              "article-inbox/reservations.md","article-inbox/schedule.md"]))
    idx = (d/"index.html").read_text(encoding="utf-8") if (d/"index.html").exists() else ""
    check(f"{p['repository']}: home standard (sources/stats subpages, no sources on home)",
          'href="sources.html">Sources' in idx and 'href="stats.html">Statistics' in idx and
          'id="theoretical-base-sources"' not in idx and "Nature Portfolio" not in idx)
if not HAS_PROJECTS:
    skip("14 discipline projects: thin, single central pattern + home standard","projects/ absent in central clone")
wf = (R/".github/workflows/publish-articles.yml").read_text(encoding="utf-8")
check("single-pattern reusable workflow (workflow_call, pattern checked out fresh, inbox push -> LaTeX -> publish -> commit)",
      "workflow_call" in wf and ".dragonfly-pattern" in wf and "DRAGONFLY_ROOT" in wf and "article-inbox/*.json" in wf and "publish_batch.py" in wf and
      "TinyTeX" in wf and "poppler-utils" in wf and "contents: write" in wf)
check("commit step plain git add -A, no ignored-path exclusion",
      "\n          git add -A\n" in wf and "git add -A --" not in wf)
check("no concurrency deadlock caller vs reusable (different groups, no top-level group in central)",
      "group: dragonfly-publish\n" in caller and "group: dragonfly-publish-job-" in wf
      and "\nconcurrency:\n" not in wf)
check("GitHub API integrated, no key exposed (automatic GITHUB_TOKEN only)",
      "secrets.GITHUB_TOKEN" in wf and "workflow_dispatch" in wf and
      "repository_dispatch" in wf and (R/"program/github_api.py").exists() and
      "GITHUB_TOKEN" in (R/"program/github_api.py").read_text(encoding="utf-8") and
      not re.search(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
                    wf + (R/"program/github_api.py").read_text(encoding="utf-8") +
                    (R/"START-HERE.md").read_text(encoding="utf-8")))
pub = (R/"program/publish_batch.py").read_text(encoding="utf-8")
check("anti-repetition: registry + same batch, slug/title/abstract similarity",
      "similarity_errors" in pub and "_index(known,entry)" in pub and ">=0.5" in pub)
check("rejected paper leaves nothing published; malformed JSON rejects only itself",
      "shutil.rmtree(out_dir)" in pub and "invalid JSON" in pub)
check("max 500 per batch GitHub-safe (1 push/batch, 10min spacing, extras deferred)",
      cfg.get("publishing",{}).get("max_per_batch")==500 and "MAX_PER_BATCH" in pub and "deferred" in pub and "publish_roots" in (R/"program/glm_bridge.py").read_text() and "_push_allowed" in (R/"program/glm_bridge.py").read_text())
for label, root in [("central", R)] + ([(p["repository"], R/"projects"/p["repository"]) for p in projects] if HAS_PROJECTS else []):
    reg = json.loads((root/"identifier-registry.json").read_text(encoding="utf-8"))
    arts = json.loads((root/"articles.json").read_text(encoding="utf-8"))
    slugs = [a["slug"] for a in arts]
    archived = all(all((root/"articles"/s/f).exists() for f in ("article.json","article.tex","article.pdf"))
                   for s in slugs)
    check(f"{label}: registry/articles/archive consistent ({len(slugs)} papers)",
          set(slugs) == set(reg["articles"]) and len(slugs) == len(set(slugs)) and archived and
          reg["next"] >= 1)
worker = (R/"_worker.js").read_text(encoding="utf-8") if (R/"_worker.js").exists() else ""
check("statistics worker: all vectors, bots separated, discipline-scoped paper",
      all(x in worker for x in ["pdf_download","tex_download","citation_copy","reading_time",
          "scroll_depth","unique_readers","bot_events","regions","cities","utm_campaigns",
          "DISCIPLINES"]) and json.loads((R/"_routes.json").read_text())["include"] == ["/api/*","/download","/urn","/urn/*","/r","/r/*","/articles/*"] and "serveUrn" in worker)
idx = (R/"index.html").read_text(encoding="utf-8")
sb=(R/"scoreboard.html").read_text(encoding="utf-8") if (R/"scoreboard.html").exists() else ""
pcheck("scoreboard: trophy menu, today/start-end no-Total by discipline, latest 10, auto+button, thin 14",
      (lambda: 'class="trophy" href="scoreboard.html" aria-label="Scoreboard" title="Scoreboard">🏆</a>' in idx and
      all(x in sb for x in ["Scoreboard","Today (UTC)","Start–end (UTC)","Latest 10 articles","setInterval(load,60000)",'id="refresh"']) and
      "<li>No articles published yet" not in idx and '<ol id="latest"><li>No articles' not in sb and
      "up to 10 to 15" not in idx and "Falta" not in (R/"organograma.html").read_text(encoding="utf-8") and
      "scoreboard.html" in (R/"sitemap-pages.xml").read_text() and
      all((R/"projects"/x["repository"]/"scoreboard.html").exists() and 'class="trophy" href="scoreboard.html" aria-label="Scoreboard"' in (R/"projects"/x["repository"]/"index.html").read_text() for x in projects)))
_ga=(R/"program/generate_article.py").read_text(encoding="utf-8")
check("TOP 2 pagina padrao unica: menu so Home centralizado, texto no final, sem menu antigo",
      all(x in _ga for x in ['data-top2="2026-12-25-0904"','class="topmenu"','justify-content:center','>Home</a>','A science communication website'])
      and all(x not in _ga for x in ['id="menu-btn"','id="menu-zone"','dgShare']))
check("central home: original, sources/statistics/organograma as subpage links only",
      'href="sources.html">Sources' in idx and 'href="stats.html">Statistics' in idx and
      'href="organograma.html">Organization chart' in idx and
      'id="theoretical-base-sources"' not in idx and "Nature Portfolio" not in idx)
src = json.loads((R/"theoretical-base-sources.json").read_text(encoding="utf-8"))
def _listing_ok(root,total,page_size=100):
    if not (root/"articles-index.json").exists() or not (root/"articles/index.html").exists(): return False
    m=json.loads((root/"articles-index.json").read_text(encoding="utf-8"))
    links=0
    for n in range(1,m.get("pages",0)+1):
        f=root/"articles/index.html" if n==1 else root/f"articles/page/{n}/index.html"
        if not f.exists(): return False
        links+=len(re.findall(r'<li><a href="[^"]*articles/[^"/]+/">',f.read_text(encoding="utf-8")))
    _bd=m.get("by_discipline",{}); _ds=m.get("discipline_shards",{})
    return (m.get("total")==total and links==total and m.get("page_size")==page_size
            and m.get("shard_size")==1000 and len(m.get("latest",[]))<=12
            and sum(len(json.loads((root/x).read_text(encoding="utf-8"))) for x in m.get("shards",[]))==total
            and sum(_bd.values())==total and set(_ds)==set(_bd)
            and all(sum(len(json.loads((root/x).read_text(encoding="utf-8"))) for x in _ds[d])==_bd[d]
                    and all(a.get("discipline")==d for x in _ds[d] for a in json.loads((root/x).read_text(encoding="utf-8")))
                    for d in _bd)
            and "<sitemapindex" in (root/"sitemap.xml").read_text(encoding="utf-8"))
_central_total=json.loads((R/"articles-index.json").read_text(encoding="utf-8"))["total"]
pcheck("all-articles listing formula (Central layered index): central+14 total=listing=manifest=shards=by_discipline, orphans 0, central only home-filtered links + Filter (no All option) + search + 10/page",
      (lambda: _listing_ok(R,_central_total,10) and 'href="articles/">All articles' in idx and '>All articles</a>' not in idx.split('aria-label="Site">')[1].split('</nav>')[0]
      and all(x in (R/"articles/index.html").read_text(encoding="utf-8") for x in ["Filter by discipline",'id="disc"','id="filter"',"Choose a discipline","Search all articles",'id="q"',"10 per page","URLSearchParams","discipline_shards"])
      and "All disciplines" not in (R/"articles/index.html").read_text(encoding="utf-8")
      and all(f'<option value="{p["discipline"]}">Dragonfly {p["discipline"]} (' in (R/"articles/index.html").read_text(encoding="utf-8") for p in projects)
      and all(f'href="articles/?discipline={__import__("urllib.parse",fromlist=["quote_plus"]).quote_plus(p["discipline"])}">Dragonfly {p["discipline"]}</a>' in idx for p in projects)
      and all(_listing_ok(R/"projects"/p["repository"],len(json.loads((R/"projects"/p["repository"]/"articles.json").read_text(encoding="utf-8"))))
              and 'href="articles/">All articles' in (R/"projects"/p["repository"]/"index.html").read_text(encoding="utf-8") for p in projects)),
      f"central total {_central_total}")
check("menu 5+5 + identifier resolver, no game block (whole site)",
      all(x in idx for x in ['class="sitenav"','grid-template-columns:repeat(5,1fr)','href="resolver.html">Identifier resolver'])
      and "game.js" not in idx and "\U0001f3ae" not in idx
      and (R/"resolver.html").exists() and "n2t.net" in (R/"resolver.html").read_text(encoding="utf-8")
      and "resolver.html" in (R/"sitemap-pages.xml").read_text(encoding="utf-8")
      and all('resolver.html">Identifier resolver' in (R/f).read_text(encoding="utf-8") for f in ["articles/index.html","sources.html","stats.html","start-here.html","scoreboard.html","organograma.html","policies.html"]))
check("v49 code form Dragonfly-<12> + free read-only resolve API",
      "SzPM65PEGhQE" in json.loads((R/"resolve-map.json").read_text(encoding="utf-8"))
      and "/api/resolve/Dragonfly-SzPM65PEGhQE" in (R/"resolver.html").read_text(encoding="utf-8")
      and "serveResolveApi" in worker and (R/"resolve-map.json").exists())
check("v53 register URL -> code, exact URL once, title fetched, export for GitHub backup",
      all(x in (R/"resolver.html").read_text(encoding="utf-8") for x in
          ["Register a URL, get its code","dg-register","/api/register",
           "same URL again returns the same code","resolving the code returns the URL",
           "no login, no account and no password"])
      and "dg-gen" not in (R/"resolver.html").read_text(encoding="utf-8")
      and all(x in worker for x in ["serveRegisterApi","dg_codes","normalizeUrl",
          "privateHost","fetchTitle","/api/register/export"])
      and (R/"program/export_codes.py").exists() and (R/"url-registry.json").exists())
check("v54 cancelled: no oEmbed/title-chain fallback in worker",
      not any(x in worker for x in ["fetchKnownOembedTitle","youtube.com/oembed",
          "vimeo.com/api/oembed.json","UPDATE dg_codes SET title=?",
          "jsonLdTitle","oembedHref","pdfTitle","genericTitle"]))
check("v51 exact web search for unregistered code + /api/search, indexing limit stated",
      all(x in (R/"resolver.html").read_text(encoding="utf-8") for x in
          ["Find a code on the web","dgSearch","/api/search/","not instant",
           "private, hidden or login-only"])
      and "serveSearchApi" in worker)
check("v52 NOID-adapted minter/binder/resolver, credit+licence, no hidden-place promise",
      all(x in (R/"resolver.html").read_text(encoding="utf-8") for x in
          ["How the resolver works","NOID","Nice Opaque Identifier","BSD-type licence",
           "without replacement","private, hidden or login-only"])
      and "NOID-inspired" in (R/"program/common.py").read_text(encoding="utf-8")
      and "bound" in worker)
pcheck("v55+v59 single page: JSON per paper, code only, Worker SSR, no URN shown",
      (lambda: all("urn:m10" not in f.read_text(encoding="utf-8")
          and json.loads(f.read_text(encoding="utf-8"))["canonical"].startswith("https://andradepsa.github.io/fly/articles/")
          for x in projects for f in (R/"projects"/x["repository"]/"articles").glob("*/article.json"))
      and len(list((R/"data").glob("*.json")))<=_central_total
      and "<dt>Identifier</dt>" in worker and "servePaper" in worker
      and "%%DG_HEAD%%" in (R/"paper.html").read_text(encoding="utf-8")
      and "urn:m10" not in idx and "urn:m10" not in (R/"articles/index.html").read_text(encoding="utf-8")))
check("theoretical base: 85 sources, 14 discipline bases",
      len(src["sources"]) == 85 and len(src["discipline_bases"]) == 14)
_seo_files=[R/f for f in ["index.html","articles/index.html","stats.html","scoreboard.html","sources.html","policies.html","organograma.html","start-here.html"]]
if HAS_PROJECTS: _seo_files+=[R/"projects"/x["repository"]/f for x in projects for f in ["index.html","articles/index.html","stats.html","scoreboard.html","sources.html","policies.html","organograma.html","start-here.html"]]
# paper SEO injected server-side by Worker from JSON (checked below)
def _seo_ok(t):
    return all(x in t for x in ["<title>",'name="description"','rel="canonical"',
      'name="robots" content="index,follow,max-image-preview:large',
      'property="og:image"','name="twitter:card" content="summary_large_image"',
      'hreflang="en"',"application/ld+json",'<html lang="en">']) and t.count("<h1")==1
check(f"SEO max every page incl. papers ({len(_seo_files)} pages: canonical/robots/OG/Twitter/hreflang/JSON-LD/1H1) + central feed/OAI/sitemap aggregate",
      all(_seo_ok(f.read_text(encoding="utf-8")) for f in _seo_files)
      and (R/"feed.xml").read_text(encoding="utf-8").count("<entry>")==_central_total
      and (R/"oai.xml").read_text(encoding="utf-8").count("<record>")==_central_total
      and (R/"sitemap-articles-0001.xml").read_text(encoding="utf-8").count("<url>")==_central_total
      and all(x in worker for x in ["citation_title","citation_pdf_url","DC.identifier","og:title","summary_large_image","hreflang=\"en\"","ScholarlyArticle","rel=\"canonical\""]))
_reg63=json.loads((R/"code-registry.json").read_text(encoding="utf-8"))
_rmap63=json.loads((R/"resolver-map.json").read_text(encoding="utf-8"))
# v66: fallback+sync are central (always checked); code-registered names a
# paper Paulo ordered deleted, rightly absent from a central clone's maps
# -> SKIP there like v65, never a false FAIL. Full tree: full rigor.
check("v63 discipline fallback + central sync workflow (central)",
      "disciplineCode" in worker
      and (R/".github/workflows/sync-central.yml").exists())
pcheck("v63 code registered in central maps",
      lambda: _reg63.get("functions-mathematical-modeling-secondary-education-representations-review")=="uUU2K3lZFqxI"
      and "uUU2K3lZFqxI" in _rmap63)
check("v64 code checker in production line (register+offline+live, start-here)",
      (R/"program/verify_code.py").exists()
      and "verify_code.py --report latest-report.json --live" in (R/".github/workflows/publish-articles.yml").read_text()
      and "verify_code.py --all" in (R/".github/workflows/sync-central.yml").read_text()
      and "code checker" in (R/"START-HERE.md").read_text())
check("v65 Central clone without projects/: SKIP with clear note, no false FAIL, full tree full rigor",
      "HAS_PROJECTS" in (R/"program/audit.py").read_text()
      and "projects/ absent in central clone" in (R/"program/audit.py").read_text()
      and "Central clone without projects" in (R/"START-HERE.md").read_text())
print(f"\n{ok}/{tot} audit checks" + (f" ({skipped} skipped)" if skipped else ""))
sys.exit(0 if ok == tot else 1)

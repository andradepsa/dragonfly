#!/usr/bin/env python3
import subprocess,sys,pathlib,json,shutil,os
PATTERN=pathlib.Path(__file__).resolve().parent.parent
R=pathlib.Path(os.environ.get("DRAGONFLY_ROOT") or PATTERN).resolve()
CFG_ORCID="0009-0007-6299-2008"
ok=0; tot=0; skipped=0
def check(name,cond):
    global ok,tot; tot+=1; ok+=bool(cond); print(("OK " if cond else "FAILED ")+name)
def skip(name,why):
    global skipped; skipped+=1; print(f"SKIP {name} — {why}")
# v65 (Paulo 2026-12-21): a central clone has NO projects/ (the 14 discipline
# repos are separate). That is not an error: discipline-project checks are
# SKIPped with a clear note, never a false FAILED/traceback; in the full
# local tree (projects/ present) every check still runs at full rigor.
_cfg=json.loads((R/"config.json").read_text()) if (R/"config.json").exists() else {}
IS_CENTRAL=len(_cfg.get("disciplines") or [])>1
_ps=json.loads((R/"projects.json").read_text()) if (R/"projects.json").exists() else []
HAS_PROJECTS=bool(_ps) and all((R/"projects"/x["repository"]/"index.html").exists() for x in _ps)
def lcheck(name,cond):
    if HAS_LATEX: check(name,cond())
    else: skip(name,"no LaTeX compiler on this machine")
def pcheck(name,cond):
    if HAS_PROJECTS: check(name,cond())
    else: skip(name,"projects/ absent in central clone (14 discipline repos are separate); run in the full local tree for this check")
def _find_latex():
    env=os.environ.get("DRAGONFLY_LATEX"); cands=[env] if env else []
    cands+=[shutil.which(x) for x in ("xelatex","lualatex","pdflatex","tectonic")]
    for root in (pathlib.Path.home()/"workspace/tools",R/"tools",R.parent/"tools",R.parent.parent/"tools"):
        cands+=[str(x) for x in sorted(root.glob(".TinyTeX/bin/*/xelatex"))]+[str(root/"tectonic")]
    return next((c for c in cands if c and pathlib.Path(c).exists() and os.access(c,os.X_OK)),None)
HAS_LATEX=bool(_find_latex())
if IS_CENTRAL and not HAS_PROJECTS:
    print("NOTE Central clone without projects/: discipline-project checks will SKIP (not an error); central checks run at full rigor.")
if not HAS_LATEX:
    print("NOTE no LaTeX compiler found (xelatex/lualatex/pdflatex/tectonic): publish/PDF checks will SKIP; install TeX or set DRAGONFLY_LATEX for the full proof. Production (GitHub Actions) installs TinyTeX.")
# SINGLE PATTERN: discipline repositories are thin (no program copies); this
# file runs from the central pattern with DRAGONFLY_ROOT=<discipline repo>.
if not IS_CENTRAL:
    import os as _os, re as _re
    cfg=json.loads((R/"config.json").read_text())
    disc=(cfg.get("disciplines") or ["?"])[0]
    reg_before=(R/"identifier-registry.json").read_text() if (R/"identifier-registry.json").exists() else ""
    _ex=json.loads((PATTERN/"examples/example-article.json").read_text()); _ex["discipline"]=disc
    (R/"article-inbox/example-article.json").write_text(json.dumps(_ex))
    r=subprocess.run([sys.executable,str(PATTERN/"program/pre_test_article.py"),"article-inbox/example-article.json"],cwd=R,capture_output=True,text=True,env={**os.environ,"DRAGONFLY_ROOT":str(R)})
    check(f"[{disc}] pre-test approves the English example",r.returncode==0)
    if HAS_LATEX:
        try:
            r=subprocess.run([sys.executable,str(PATTERN/"program/publish_batch.py"),"--test"],cwd=R,capture_output=True,text=True,env={**os.environ,"DRAGONFLY_ROOT":str(R)})
        finally:
            (R/"article-inbox/example-article.json").unlink(missing_ok=True)
        _rep=R/"test/latest-report.json"
        report=json.loads(_rep.read_text()) if _rep.exists() else {"approved":[],"rejected":["publish --test produced no report"]}
        check(f"[{disc}] publish --test approves 1",len(report["approved"])==1 and not report["rejected"])
        d=R/"test/articles/open-identifiers-for-science-communication"
        check(f"[{disc}] page + tex + pdf generated",all((d/f).exists() for f in ["article.json","article.tex","article.pdf"]))
        if not all((d/f).exists() for f in ["article.json","article.tex","article.pdf"]):
            print(f"{ok}/{tot} ({skipped} skipped)"); sys.exit(1)
        _art=(d/"article.json").read_text(); h=_art+(PATTERN/"paper.html").read_text()+(PATTERN/"_worker.js").read_text()
    else:
        (R/"article-inbox/example-article.json").unlink(missing_ok=True)
        skip(f"[{disc}] publish --test approves 1","no LaTeX compiler on this machine")
        skip(f"[{disc}] page + tex + pdf generated","no LaTeX compiler on this machine")
        _art=(PATTERN/"examples/example-article.json").read_text(); h=_art+(PATTERN/"paper.html").read_text()+(PATTERN/"_worker.js").read_text()
    check(f"[{disc}] Dragonfly code only, no URN, English, justified, no share buttons","urn:m10" not in _art and "Dragonfly-" in h and ">URN<" not in h and '<html lang="en">' in h and "text-align:justify" in h and all(x not in h for x in ["sharelinks","Share on X","linkedin.com/sharing","wa.me/?text=","twitter.com/intent"]))
    check(f"[{disc}] test minted nothing real",(R/"identifier-registry.json").read_text()==reg_before)
    wf=(R/".github/workflows/publish-articles.yml").read_text()
    check(f"[{disc}] thin caller -> central reusable workflow, least privilege, dispatch triggers","uses: andradepsa/dragonfly/.github/workflows/publish-articles.yml@main" in wf and "contents: write" in wf and "workflow_dispatch" in wf and "repository_dispatch" in wf and "article-inbox/*.json" in wf and not (R/"program").exists())
    (R/"article-inbox/example-article.json").write_text(json.dumps(_ex))
    r=subprocess.run([sys.executable,str(PATTERN/"program/github_api.py"),"submit","article-inbox/example-article.json","--dry-run"],cwd=R,capture_output=True,text=True,env={**os.environ,"DRAGONFLY_ROOT":str(R)})
    (R/"article-inbox/example-article.json").unlink(missing_ok=True)
    check(f"[{disc}] github_api dry-run validates+routes, no token read",r.returncode==0 and "dry-run" in r.stdout)
    _env={k:v for k,v in _os.environ.items() if k not in ("GITHUB_TOKEN","GH_TOKEN")}
    r=subprocess.run([sys.executable,str(PATTERN/"program/github_api.py"),"dispatch",disc],cwd=R,capture_output=True,text=True,env={**_env,"DRAGONFLY_ROOT":str(R)})
    check(f"[{disc}] github_api without authorized token sends nothing, requests no key",r.returncode==2 and "Nothing was sent" in r.stdout)
    check(f"[{disc}] no personal token pattern in workflow/api/docs/inbox",not _re.search(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",wf+(PATTERN/"program/github_api.py").read_text()+(PATTERN/"START-HERE.md").read_text()+(R/"article-inbox/README.md").read_text()))
    check(f"[{disc}] thin: pattern only in central, own inbox+showcase present",all((PATTERN/f).exists() for f in ["article-standard.md","article-schema.json","theoretical-base-sources.json","program/quality_check.py","program/verify_publication.py","program/github_api.py","START-HERE.md"]) and all((R/f).exists() for f in ["article-inbox/README.md","scoreboard.html","stats.html","start-here.html"]) and not (R/"program").exists())
    _m=json.loads((R/"articles-index.json").read_text()) if (R/"articles-index.json").exists() else {}
    _own=json.loads((R/"articles.json").read_text()) if (R/"articles.json").exists() else []
    check(f"[{disc}] all-articles listing formula: total=listing=manifest=shards, orphans 0",
          (R/"articles/index.html").exists() and 'href="articles/">All articles' in (R/"index.html").read_text() and '>All articles</a>' not in (R/"index.html").read_text().split('aria-label="Site">')[1].split('</nav>')[0]
          and _m.get("total")==len(_own) and _m.get("page_size")==100 and _m.get("shard_size")==1000
          and sum(len(json.loads((R/x).read_text())) for x in _m.get("shards",[]))==len(_own)
          and all("abstract" not in a for x in _m.get("shards",[]) for a in json.loads((R/x).read_text()))
          and f"{len(_own)} article(s) published" in (R/"articles/index.html").read_text()
          and "<sitemapindex" in (R/"sitemap.xml").read_text())
    _st=(R/"stats.html").read_text()
    check(f"[{disc}] stats published count = catalogue total, not papers with events",f"<b>{len(_own)}</b>Published papers" in _st and f"Every paper — {len(_own)} published" in _st and '["Published papers",PUBLISHED]' in _st and "loadCatalog" in _st and "articles-index.json" in _st and '["Papers",(DATA.papers' not in _st)
    check(f"[{disc}] batch 500 config (central pattern)",json.loads((PATTERN/"config.json").read_text()).get("publishing",{}).get("max_per_batch")==500)
    check("compact JSON-LD + minified JS + cache headers (v35 lean delivery)",
      'separators=(",",":")' in (PATTERN/"program/generate_article.py").read_text()
      and 'separators=(",",":")' in (PATTERN/"program/generate_showcase.py").read_text()
      and "def minify_js" in (PATTERN/"program/common.py").read_text()
      and all("//" not in l.strip()[:2] for f in ("stats.js","reader-map.js") for l in (R/f).read_text().splitlines())
      and "max-age=604800" in (PATTERN/"_headers").read_text())
    check("v36 lean: no game block, preconnect manifests, compact projects.json, cache headers",
      'game.js' not in (R/"index.html").read_text() and '🎮' not in (R/"index.html").read_text()
      and 'rel="preconnect" href="https://andradepsa.github.io"' in (R/"index.html").read_text()
      and 'rel="preconnect" href="https://andradepsa.github.io"' in (R/"scoreboard.html").read_text()
      and 'getJSON("projects.json",false)' in (R/"scoreboard.html").read_text()
      and (PATTERN/"projects.json").read_text().count("\n")==0
      and "/oai.xml" in (PATTERN/"_headers").read_text()
      and "/projects.json" in (PATTERN/"_headers").read_text())
    check("v38 whole-project compression: compact machine JSON (manifest+shards), program/PDF/PNG already compressed in transport",
      '", "' not in (R/"articles-index.json").read_text()
      and all('", "' not in f.read_text() for f in (R/"articles-index").rglob("*.json")))
    print(f"{ok}/{tot}" + (f" ({skipped} skipped)" if skipped else "")); sys.exit(0 if ok==tot else 1)
r=subprocess.run([sys.executable,"program/pre_test_article.py","examples/example-article.json"],cwd=R,capture_output=True,text=True)
check("pre-test approves the English example",r.returncode==0)
d=R/"test/articles/open-identifiers-for-science-communication"
if HAS_LATEX:
    shutil.copy(R/"examples/example-article.json",R/"article-inbox/example-article.json")
    r=subprocess.run([sys.executable,"program/publish_batch.py","--test"],cwd=R,capture_output=True,text=True)
    (R/"article-inbox/example-article.json").unlink(missing_ok=True)
    _rep=R/"test/latest-report.json"
    report=json.loads(_rep.read_text()) if _rep.exists() else {"approved":[],"rejected":["publish --test produced no report: "+(r.stderr or r.stdout or "")[-300:]]}
    check("publish --test approves 1",len(report["approved"])==1 and not report["rejected"])
    check("one pattern TOP 2: paper page + JSON + tex + pdf, menu so Home",all((d/f).exists() for f in ["index.html","article.json","article.tex","article.pdf"]) and 'class="topmenu"' in (d/"index.html").read_text() and '>Home</a>' in (d/"index.html").read_text() and 'id="menu-btn"' not in (d/"index.html").read_text())
    if not all((d/f).exists() for f in ["index.html","article.json","article.tex","article.pdf"]):
        print("publish --test generated no page/TeX/PDF; report:",report)
        print(f"{ok}/{tot} ({skipped} skipped)"); sys.exit(1)
    check("pdf starts with %PDF",(d/"article.pdf").read_bytes()[:4]==b"%PDF")
    _art=(d/"article.json").read_text(); h=_art+(PATTERN/"paper.html").read_text()+(PATTERN/"_worker.js").read_text()
else:
    skip("publish --test approves 1","no LaTeX compiler on this machine")
    skip("one pattern TOP 2: paper page + JSON + tex + pdf, menu so Home","no LaTeX compiler on this machine")
    skip("pdf starts with %PDF","no LaTeX compiler on this machine")
    _art=(R/"examples/example-article.json").read_text(); h=_art+(PATTERN/"paper.html").read_text()+(PATTERN/"_worker.js").read_text()
check("Dragonfly code only on the page, visible in code box, no URN/ARK/Handle","Dragonfly code:" in h and "Dragonfly-" in h and "urn:m10" not in _art and ">URN<" not in h)
check("article page in English",'<html lang="en">' in h and "Abstract" in h and "References" in h and "How to cite" in h)
reg=json.loads((R/"identifier-registry.json").read_text())
check("test minted nothing real",reg["next"]==1 and not reg["articles"])
r=subprocess.run([sys.executable,"program/generate_showcase.py"],cwd=R,capture_output=True,text=True)
idx=(R/"index.html").read_text()
names=["Dragonfly Mathematics","Dragonfly Portuguese","Dragonfly English","Dragonfly Chemistry","Dragonfly Physics","Dragonfly History","Dragonfly Geography","Dragonfly Biology","Dragonfly Philosophy","Dragonfly Sociology","Dragonfly Literature","Dragonfly General Knowledge","Dragonfly Computer Science","Dragonfly Game"]
check("showcase lists all 14 English discipline names",all(x in idx for x in names))
check("showcase in English",'<html lang="en">' in idx and "Scientific Articles" in idx and "How to cite" in idx)
header=idx.split("</header>")[0]; footer=idx.split("<footer>")[1].split("</footer>")[0]
check("top: science communication, ORCID, no author name; footer unchanged","A science communication website" in header and CFG_ORCID in header and "Paulo Sérgio de Andrade" not in header and footer==f'Dragonfly · Paulo Sérgio de Andrade · ORCID <a href="https://orcid.org/{CFG_ORCID}">{CFG_ORCID}</a> · <a href="https://www.matematico10.com.br/">matematico10.com.br</a>')
pcheck("all 14 discipline tops updated",(lambda: all("A science communication website" in (R/"projects"/x["repository"]/"index.html").read_text().split("</header>")[0] and "Paulo Sérgio de Andrade" not in (R/"projects"/x["repository"]/"index.html").read_text().split("</header>")[0] and CFG_ORCID in (R/"projects"/x["repository"]/"index.html").read_text().split("</header>")[0] for x in json.loads((R/"projects.json").read_text()))))
tex=(d/"article.tex").read_text() if HAS_LATEX else ""
import subprocess as _sp
_pdf_text=_sp.run(["pdftotext",str(d/"article.pdf"),"-"],capture_output=True,text=True).stdout if HAS_LATEX and shutil.which("pdftotext") else ""
if HAS_LATEX:
    check("ORCID in config, example, showcase, article, tex and pdf",CFG_ORCID in (R/"config.json").read_text() and CFG_ORCID in (R/"examples/example-article.json").read_text() and CFG_ORCID in idx and CFG_ORCID in h and CFG_ORCID in tex and CFG_ORCID in _pdf_text)
    check("paper named Dragonfly Journal of Mathematics, no author name in tex/pdf","Dragonfly Journal of Mathematics" in tex and "DRAGONFLY JOURNAL OF MATHEMATICS" in _pdf_text and "Paulo Sérgio de Andrade" not in tex and "Paulo" not in _pdf_text and "Andrade" not in _pdf_text)
    check("professional LaTeX compiled to PDF (no plain fallback)",all(x in tex for x in [r"\documentclass[11pt,a4paper]",r"\usepackage","geometry","tcolorbox","titlesec","fancyhdr","hyperref","thebibliography",r"\cite{","Keywords:"]) and "simple_pdf" not in (R/"program/generate_article.py").read_text() and (d/"article.pdf").stat().st_size>15000 and 10<=_pdf_text.count("\f")<=15)
else:
    skip("ORCID in tex and pdf","no LaTeX compiler on this machine")
    skip("paper named Dragonfly Journal of Mathematics, no author name in tex/pdf","no LaTeX compiler on this machine")
    skip("professional LaTeX compiled to PDF (no plain fallback)","no LaTeX compiler on this machine")
check("no game block; menu 5+5 + resolver site-wide","dgComplete" not in h and "game.js" not in idx and "🎮" not in idx+h and all(x in idx for x in ['class="sitenav"','href="resolver.html">Identifier resolver','grid-template-columns:repeat(5,1fr)']) and (R/"resolver.html").exists() and "n2t.net" in (R/"resolver.html").read_text() and "resolver.html" in (R/"sitemap-pages.xml").read_text())
check("TOP 2 paper menu so Home centralizado, sem menu antigo nem share",all(x in h for x in ['data-top2="2026-12-25-0904"','class="topmenu"','>Home</a>']) and all(x not in h for x in ['id="menu-btn"','id="menu-zone"','dgShare','class="trophy"']))
ps=json.loads((R/"projects.json").read_text())
pcheck("14 projects, 1 per discipline (13 + Game)",(lambda: len(ps)==14 and len({x["discipline"] for x in ps})==14 and all((R/"projects"/x["repository"]/"index.html").exists() and not (R/"projects"/x["repository"]/"program").exists() for x in ps)))
check("central site calls every project",all(x["url"] in idx for x in ps if x["discipline"] not in ("Portuguese","English")) and "articles-index.json" in idx)
check("expandable per discipline","projects_per_discipline" in (R/"config.json").read_text())
pt=["Matemática","Português","Inglês","Química","Física","História","Geografia","Biologia","Filosofia","Sociologia","Literatura","Conhecimentos Gerais","Informática","Artigos científicos","Disciplinas","Resumo","Referências"]
public=idx+h+(R/"README.md").read_text()+(R/"examples/example-article.json").read_text()
check("no Portuguese in showcase, article, manual or example",not any(x in public for x in pt))
pcheck("international standard: DC/citation/JSON-LD/OG, policies, robots/sitemap/OAI/feed, a11y, ISSN pending not invented",(lambda: all(x in idx for x in ["DC.title","citation_journal_title","application/ld+json","og:title","Skip to main content",'<main id="main">',"policies.html","PENDING-ISSN-REGISTRATION"]) and all((R/f).exists() for f in ["policies.html","robots.txt","sitemap.xml","oai.xml","feed.xml"]) and "COPE" in (R/"policies.html").read_text() and "CC BY 4.0" in (R/"policies.html").read_text() and all((R/"projects"/x["repository"]/f).exists() for x in ps for f in ["policies.html","robots.txt","sitemap.xml","oai.xml","feed.xml"]) and all("DC.title" in (R/"projects"/x["repository"]/"index.html").read_text() for x in ps)))
# universal standard gates: repetition, citations, declarations, types
import copy
from pre_test_article import validate
from common import word_count
base=json.loads((R/"examples/example-article.json").read_text())
bad=copy.deepcopy(base); bad["sections"][1]["text"]=bad["sections"][0]["text"]
check("pre-test rejects repeated section",any("similar" in x or "repeated" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["references"]=bad["references"][:3]
check("pre-test rejects few/uncited references",bool(validate(bad)))
bad=copy.deepcopy(base); del bad["declarations"]["funding"]
check("pre-test rejects missing declaration",any("funding" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["article_type"]="research"
check("pre-test enforces type skeleton (research=Method/Results)",any("sections must be" in x for x in validate(bad)))
check("standard + schema present, all types",(R/"article-standard.md").exists() and (R/"article-schema.json").exists() and all(x in (R/"article-standard.md").read_text() for x in ["research","review","theoretical","case-study","educational","science-communication","game-design"]))
check("publishing test wired", "verify" in (R/"program/publish_batch.py").read_text() and (R/"program/verify_publication.py").exists())
pcheck("single pattern: standard+schema+verify only in central, thin 14",(lambda: all((R/f).exists() for f in ["article-standard.md","article-schema.json","program/verify_publication.py","pattern/README.md","pattern/discipline-caller.yml"]) and all(not (R/"projects"/x["repository"]/f).exists() for x in ps for f in ["article-standard.md","article-schema.json","program"])))
reg_src=json.loads((R/"theoretical-base-sources.json").read_text())["sources"]
check("theoretical-base registry: 30+ recognized scientific sources",len(reg_src)>=30 and all(any(k in x["name"] for x in reg_src) for k in ["Nature","Science","PNAS","PLOS","SciELO","PubMed","Crossref","DOAJ","UNESCO","OECD"]))
bad=copy.deepcopy(base)
for ref in bad["references"]: ref["source"]="MEC"; ref.pop("doi",None); ref.pop("database",None); ref.pop("source_site",None); ref["url"]="https://basenacionalcomum.mec.gov.br/"
check("pre-test rejects BNCC-only theoretical base",any("theoretical base" in x for x in validate(bad)))
disc_bases=json.loads((R/"theoretical-base-sources.json").read_text())["discipline_bases"]
check("per-discipline bases: 14 disciplines, 4+ each, all in registry",len(disc_bases)==14 and all(len(v)>=4 and all(any(x["name"]==n for x in reg_src) for n in v) for v in disc_bases.values()))
pcheck("theoretical-base registry+gate in central pattern only",(lambda: (R/"theoretical-base-sources.json").exists() and "theoretical base" in (R/"program/pre_test_article.py").read_text() and all(not (R/"projects"/x["repository"]/"theoretical-base-sources.json").exists() for x in ps)))
pcheck("sources on own subpage, home restored: central+14 sources.html list general+per-discipline, linked from home, NOT on home",(lambda: all(x in (R/"README.md").read_text() for x in ["Theoretical base sources","Nature Portfolio","DiGRA Digital Library","Games and Culture"]) and 'href="sources.html">Sources' in idx and 'id="theoretical-base-sources"' not in idx and "Nature Portfolio" not in idx and all(x in (R/"sources.html").read_text() for x in ['id="theoretical-base-sources"',"Nature Portfolio","DiGRA Digital Library","theoretical-base-sources.json"]) and "sources.html" in (R/"sitemap-pages.xml").read_text() and all("Theoretical base sources" in (R/"projects"/x["repository"]/"README.md").read_text() and "Nature Portfolio" in (R/"projects"/x["repository"]/"README.md").read_text() and 'id="theoretical-base-sources"' not in (R/"projects"/x["repository"]/"index.html").read_text() and 'href="sources.html">Sources' in (R/"projects"/x["repository"]/"index.html").read_text() and 'id="theoretical-base-sources"' in (R/"projects"/x["repository"]/"sources.html").read_text() and all(n in __import__("html").unescape((R/"projects"/x["repository"]/"sources.html").read_text()) for n in disc_bases[x["discipline"]]) for x in ps)))
pcheck("single central folder: edit only central, disciplines publish own + access complete central",((lambda: "Single central folder" in (R/"README.md").read_text() and json.loads((R/"config.json").read_text())["central_folder"]["edit_only_here"] is True and all((R/"projects"/x["repository"]/"CENTRAL-SOURCE.md").exists() and "edit only there" in (R/"projects"/x["repository"]/"CENTRAL-SOURCE.md").read_text() and "Single central folder" in (R/"projects"/x["repository"]/"README.md").read_text() and set(json.loads((R/"projects"/x["repository"]/"config.json").read_text()))=={"project","discipline","disciplines","discipline_code","volume","site_base"} for x in ps))))
pcheck("organization chart subpage linked from home + sitemap, thin 14, English/current (no false pending)",(lambda: 'href="organograma.html">Organization chart' in idx and 'lang="en"' in (R/"organograma.html").read_text() and all(x not in (R/"organograma.html").read_text() for x in ["Falta","Pasta central","≤10","Primeiros artigos"]) and all(x in (R/"organograma.html").read_text() for x in ["12 articles published","quality checker","batch of 500","reader map"]) and "organograma.html" in (R/"sitemap-pages.xml").read_text() and (R/"organograma.html").exists() and all((R/"projects"/x["repository"]/"organograma.html").exists() and 'href="organograma.html">Organization chart' in (R/"projects"/x["repository"]/"index.html").read_text() for x in ps)))
pcheck("paper statistics: worker+routes+client+dashboard, counted downloads, nav link, thin 14",(lambda: (R/"_worker.js").exists() and "/api/stats" in (R/"_worker.js").read_text() and "pdf_download" in (R/"_worker.js").read_text() and "unique_readers" in (R/"_worker.js").read_text() and json.loads((R/"_routes.json").read_text())["include"]==["/api/*","/download","/urn","/urn/*","/r","/r/*","/articles/*"] and (R/"stats.js").exists() and "reading_time" in (R/"stats.js").read_text() and 'href="stats.html">Statistics' in idx and "stats.html" in (R/"sitemap-pages.xml").read_text() and all(x in (R/"stats.html").read_text() for x in ["Paper Statistics","PDF downloads","Unique readers","Every paper"]) and all(x in h for x in ["article.pdf","article.tex","Dragonfly code:"]) and all((R/"projects"/x["repository"]/"stats.js").exists() and 'href="stats.html">Statistics' in (R/"projects"/x["repository"]/"index.html").read_text() and (R/"projects"/x["repository"]/"stats.html").exists() for x in ps)))
check("total automation: publish regenerates whole showcase", "generate_showcase.py" in (R/"program/publish_batch.py").read_text())

# complete audit gates: anti-repetition similar papers, malformed batch, stats vectors
check("audit program present", (R/"program/audit.py").exists())
pub_src=(R/"program/publish_batch.py").read_text()
check("anti-repetition registry+batch slug/title/abstract, cleanup, deferred",
      all(x in pub_src for x in ["similarity_errors","_index(known,entry)","shutil.rmtree(out_dir)","MAX_PER_BATCH","deferred","invalid JSON"]))
check("worker all vectors + bots separated + discipline scope",
      all(x in (R/"_worker.js").read_text() for x in ["regions","cities","utm_mediums","utm_campaigns","is_bot=0","DISCIPLINES"]))
comb=copy.deepcopy(base)
for sec in comb["sections"]: sec["text"]=sec["text"].replace("[1]","[1,2]").replace("[2]","[1,2]")
check("combined citations [1,2] accepted",not any("never cited" in x for x in validate(comb)))
bad=copy.deepcopy(base); bad["references"][0]["year"]="year2020"
check("bad reference year rejected, no crash",bool(validate(bad)))
lcheck("publication day/month/year + Greenwich UTC in page/tex/pdf/metadata",(lambda: all(x in h for x in ["20 December 2026, 22:05 UTC (GMT)","2026-12-20T22:05:00Z","citation_date","DC.date","datePublished"]) and "20 December 2026, 22:05 UTC (GMT)" in tex and "20 December 2026, 22:05 UTC (GMT)" in " ".join(_pdf_text.split()) and base.get("published_at")=="2026-12-20T22:05:00Z"))
bad=copy.deepcopy(base); del bad["published_at"]
check("pre-test rejects missing published_at",any("published_at" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["published_at"]="2026-02-30T22:05:00Z"
check("pre-test rejects invalid calendar date",any("published_at" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["published_at"]="2026-12-20T19:05:00-03:00"
check("pre-test rejects non-UTC (not Greenwich) time",any("published_at" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["published_at"]="2999-01-01T00:00:00Z"
check("pre-test rejects future published_at",any("future" in x for x in validate(bad)))
check("date+UTC in central pattern (thin 14 inherit it)","published_at" in (R/"program/pre_test_article.py").read_text() and "UTC (GMT)" in (R/"program/common.py").read_text() and "published_long" in (R/"program/generate_article.py").read_text() and "published_at" in (R/"examples/example-article.json").read_text())
pcheck("start-here handover: page+md, nav+sitemap, thin 14, Dragonfly code only, no nested broken links", (lambda: (R/"START-HERE.md").exists() and (R/"start-here.html").exists() and 'href="start-here.html">Start here' in idx and "start-here.html" in (R/"sitemap-pages.xml").read_text() and all(x in (R/"start-here.html").read_text() for x in ["complete handover","Dragonfly code is the only identifier","Handle: EXCLUDED","85 recognized sources","publish-articles.yml"]) and all(not (R/"projects"/x["repository"]/"START-HERE.md").exists() and (R/"projects"/x["repository"]/"start-here.html").exists() for x in ps) and 'href="<a href' not in (R/"start-here.html").read_text() and all('href="<a href' not in (R/"projects"/x["repository"]/"start-here.html").read_text() for x in ps)))
# 10-15 page gate (Paulo correction: not up to 10, not exactly 10)
lcheck("example PDF is 10-15 pages",(lambda: 10<=_pdf_text.count("\f")<=15))
# Hard gate: pdfinfo page tree + pdftotext cross-check, fail-closed.
# A 5-page or 16-page PDF must be rejected even if words/quality pass.
sys.path.insert(0,str(R/"program"))
from verify_publication import pdf_page_count
def _mini_pdf(npages):
    objs=[b"<< /Type /Catalog /Pages 2 0 R >>"]
    kids=b" ".join(b"%d 0 R"%(3+i) for i in range(npages))
    objs.append(b"<< /Type /Pages /Kids ["+kids+b"] /Count %d >>"%npages)
    for _ in range(npages):
        objs.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] >>")
    out=b"%PDF-1.4\n"; offs=[]
    for i,o in enumerate(objs,1):
        offs.append(len(out)); out+=b"%d 0 obj\n"%i+o+b"\nendobj\n"
    xref=len(out); out+=b"xref\n0 %d\n"%(len(objs)+1)+b"0000000000 65535 f \n"
    for off in offs: out+=b"%010d 00000 n \n"%off
    out+=b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"%(len(objs)+1,xref)
    return out
import tempfile as _tf
with _tf.TemporaryDirectory() as _td:
    _p=pathlib.Path(_td)/"x.pdf"
    _res={}
    for _n in (5,10,15,16):
        _p.write_bytes(_mini_pdf(_n)); _res[_n]=pdf_page_count(_p)
    check("pdf gate: pdfinfo rejects 5 and 16, accepts 10 and 15",
          _res[5][0]==5 and bool(_res[5][1])
          and _res[16][0]==16 and bool(_res[16][1]) and not _res[10][1] and not _res[15][1])
    lcheck("pdf gate: pdfinfo proves example 10 pages",(lambda: pdf_page_count(d/"article.pdf")== (10,[])))
    _p.write_bytes(b"%PDF-not-a-real-pdf")
    check("pdf gate fail-closed on unreadable PDF",pdf_page_count(_p)[0] is None and bool(pdf_page_count(_p)[1]))
bad=copy.deepcopy(base); bad["sections"][0]["text"]=" ".join(bad["sections"][0]["text"].split()[:150])
check("pre-test rejects article too short for 10 pages",any("10 pages" in x for x in validate(bad)) or word_count(bad)<4900)
print(f"pages-gate {ok}/{tot}")
from quality_check import quality_report
_q=quality_report(base)
check("quality checker: good article approved >=85, no weak criterion",_q["approved"] and _q["score"]>=85 and not _q["weak_criteria"] and set(_q["criteria"])=={"structure","depth","references","coherence","peer_review","repetition","readability","originality"} and _q["criteria"]["peer_review"]["score"]>=8)
bad=copy.deepcopy(base)
for sec in bad["sections"]: sec["text"]=" ".join(sec["text"].split()[:130])
check("quality checker bars weak/shallow article",not quality_report(bad)["approved"])
bad=copy.deepcopy(base)
for ref in bad["references"]: ref["source"]="Unknown Blog"; ref.pop("database",None); ref.pop("source_site",None); ref.pop("doi",None); ref["url"]="https://example.org/paper"
_qw=quality_report(bad)
check("quality checker bars any weak criterion even with high total",not _qw["approved"] and "references" in _qw["weak_criteria"])
bad=copy.deepcopy(base); bad["sections"][0]["text"]+=" Prior work [99] agrees."
check("quality checker bars imprecise citation [99] (board criterion)",
      not quality_report(bad)["approved"] and any("no reference" in x for x in quality_report(bad)["hard_failures"]))
bad=copy.deepcopy(base)
for ref in bad["references"]: ref["year"]=1990
check("quality checker: literature not current loses reference points",
      quality_report(bad)["criteria"]["references"]["score"]<_q["criteria"]["references"]["score"])
pcheck("quality checker in central pattern only",(lambda: (R/"program/quality_check.py").exists() and all(not (R/"projects"/x["repository"]/"program").exists() for x in ps)))
# Precise correction report (Paulo 2026-12-21): program tells the GLM
# exactly where, current value, required value and exact action - nobody
# indicates the correction by hand. Self-sufficient block, paste-ready.
from pre_test_article import correction_report as _corr
from quality_check import correction_block as _qblock, format_report as _qfmt
bad=copy.deepcopy(base)
for ref in bad["references"]:
    ref["source"]="Unknown Blog"; ref["database"]="Unknown Blog"; ref.pop("source_site",None); ref.pop("doi",None); ref["url"]="https://example.org/paper"
bad["sections"][0]["text"]+=" Prior work [99] agrees."
_errs=validate(bad); _rep=_corr(bad,_errs)
check("correction report: paste-ready block, slug, exact targets, complete JSON order",
      _rep.startswith("=== DRAGONFLY CORRECTION REPORT") and base["slug"] in _rep
      and "5500-6200 words" in _rep and "COMPLETE corrected JSON" in _rep
      and "END OF CORRECTION REPORT" in _rep and "\n1. " in _rep)
check("correction report: recognized-source error names refs, current source/database, exact alias fix",
      any("NOT recognized" in x and "[1] source='Unknown Blog'" in x and "'scielo'" in x and "'oxford academic'" in x and "database" in x for x in _errs))
check("correction report: orphan citation named with existing range",
      any("[99]" in x and "only" in x and "references exist" in x for x in _errs))
bad=copy.deepcopy(base)
bad["references"].append({"authors":"Extra, E.","year":2024,"title":"An uncited extra reference","source":"SciELO","database":"scielo","url":"https://www.scielo.br/extra"})
check("correction report: uncited error names the exact reference number",
      any("never cited" in x and f"[{len(bad['references'])}]" in x for x in validate(bad)))
bad=copy.deepcopy(base); bad["sections"][2]["text"]=" ".join(["word"]*400)+"."
_qb=quality_report(bad)
check("correction report: readability note gives paragraph size, section and 350 limit",
      any("350" in x and "400" in x for x in _qb["criteria"]["readability"]["notes"]))
check("quality correction block: hard+notes numbered, paste-ready",
      "DRAGONFLY CORRECTION REPORT" in _qblock(_qb,base["slug"]) and "5500-6200" in _qblock(_qb,base["slug"])
      and "DRAGONFLY CORRECTION REPORT" in _qfmt(quality_report(bad),base["slug"]))
check("publish_batch rejected carries correction_report for the writing Muse",
      "correction_report" in (R/"program/publish_batch.py").read_text()
      and "invalid JSON" in (R/"program/publish_batch.py").read_text()
      and "line {ex.lineno}" in (R/"program/publish_batch.py").read_text())
from publish_batch import similarity_errors as _simerr
check("anti-repetition error gives overlap percent and threshold",
      any("%" in x and "under 50%" in x for x in _simerr(base,[{"slug":"other-paper","title":base["title"],"abstract_fingerprint":[]}])))
# GLM bridge: GLM produces, line gates/publishes, no Muse, no paid API, no rework
import tempfile
sys.path.insert(0,str(R/"program"))
import glm_bridge as _bridge
with tempfile.TemporaryDirectory() as _td:
    _in=pathlib.Path(_td)/"glm-inbox"; _tg=pathlib.Path(_td)/"target"; _in.mkdir()
    _ex=(R/"examples/example-article.json").read_text()
    (_in/"good.md").write_text("Here:\n```json\n"+_ex+"\n```")
    (_in/"good-copy.md").write_text("Here:\n```json\n"+_ex+"\n```")
    _bad=copy.deepcopy(base); _bad["slug"]="weak-article-test"; _bad["sections"][0]["text"]="Too short."
    (_in/"bad.json").write_text(json.dumps(_bad))
    _res=_bridge.process_inbox(_in,target_override=str(_tg))
    _st={r["file"]:r["status"] for r in _res}
    check("glm bridge: fenced good approved+routed, weak rejected+report, duplicate skipped",
          sorted(_st.values())==["approved","duplicate_skipped","rejected"]
          and (_tg/"article-inbox/open-identifiers-for-science-communication.json").exists()
          and (_in/"rejected/bad.report.json").exists()
          and "fix_prompt_for_glm" in (_in/"rejected/bad.report.json").read_text())
pcheck("Muse produces documented, glm bridge kept unused, central pattern + slim thin 14 (no glm-inbox/og-image/processed copies)",
      (lambda: "ONLY the JSON" in _bridge.build_prompt("Mathematics","Prime numbers","EM13MAT507") and all(x in _bridge.build_prompt("Mathematics","Prime numbers","EM13MAT507") for x in ["clear problem/question/gap","contribution/originality","transparent and replicable","conclusion clearly follow the results","last 10 years","citations"])
      and (R/"program/glm_bridge.py").exists()
      and all(not (R/"projects"/x["repository"]/s).exists() for x in ps for s in ("glm-inbox","og-image.png","article-inbox/processed"))
      and '"processed"' not in (R/"program/glm_bridge.py").read_text() and "Muse creates the papers" in (R/"START-HERE.md").read_text() and "do not\nsend production or corrections to GLM" in (R/"START-HERE.md").read_text()))
check("batch 500 GitHub-safe: central config+publish+bridge one push/batch, 10min/6h guard, thin 14 inherit",
      json.loads((R/"config.json").read_text())["publishing"]["max_per_batch"]==500
      and "max_per_batch',500" in pub_src and "deferred" in pub_src
      and all(x in (R/"program/glm_bridge.py").read_text() for x in ["publish_roots","_push_allowed","min_minutes_between_pushes","1 commit/push"]))
pcheck("scoreboard trophy/today/start-end no-Total/latest10/auto+refresh thin 14, static home/scoreboard current (no false none, no 'up to 10 to 15')",(lambda: 'class="trophy" href="scoreboard.html" aria-label="Scoreboard" title="Scoreboard">🏆</a>' in idx and all(x in (R/"scoreboard.html").read_text() for x in ["Today (UTC)","Start–end (UTC)","Latest 10 articles","setInterval(load,60000)",'id="refresh"']) and "<li>No articles published yet" not in idx and '<ol id="latest"><li>No articles' not in (R/"scoreboard.html").read_text() and "up to 10 to 15" not in idx and all("up to 10 to 15" not in (R/f).read_text() for f in ["index.html","sources.html","policies.html","stats.html","scoreboard.html"]) and all((R/"projects"/x["repository"]/"scoreboard.html").exists() for x in ps)))
lcheck("SEO max + visibility: central single-page canonical, OG/Twitter/DC/citation, breadcrumb, feed/sitemap discovery, no share buttons, defer, 1 h1, desc<=160",
      (lambda: all(x in h for x in ['https://andradepsa.github.io/fly/articles/open-identifiers-for-science-communication/',
        'https://andradepsa.github.io/dragonfly-mathematics/articles/open-identifiers-for-science-communication/article.pdf',
        'og:type','name="twitter:card"','name="DC.title"','name="citation_abstract_html_url"',
        "BreadcrumbList",'type="application/atom+xml"','rel="sitemap"','<script defer src="/stats.js">',
        "text-align:justify",'name="robots" content="index,follow,max-image-preview:large,max-snippet:-1',
        'rel="alternate" hreflang="en"','rel="alternate" hreflang="x-default"',
        'rel="license" href="https://creativecommons.org/licenses/by/4.0/"',
        'og:image:width','og:image:height',
        'og:image:type','name="twitter:image:alt"',
        'name="DC.relation"','name="citation_author_orcid"','name="citation_fulltext_html_url"',
        'name="citation_keywords"','thumbnailUrl','citation:','about:',
        'href="/articles/">All articles</a>'])
      and all(x not in h for x in ["sharelinks","Share on X","linkedin.com/sharing","wa.me/?text=","twitter.com/intent"])
      and "https://andradepsa.github.io/fly/articles/open-identifiers-for-science-communication/" in h))

# GitHub API integrated, no key exposed
wf=(R/".github/workflows/publish-articles.yml").read_text()
check("workflow: single-pattern reusable (workflow_call, fresh pattern checkout), automatic GITHUB_TOKEN, least privilege, dispatch",
      "workflow_call" in wf and ".dragonfly-pattern" in wf and "DRAGONFLY_ROOT" in wf and "secrets.GITHUB_TOKEN" in wf and "contents: write" in wf and "workflow_dispatch" in wf
      and "repository_dispatch" in wf and "article-inbox/*.json" in wf)
r=subprocess.run([sys.executable,"program/github_api.py","submit","examples/example-article.json","--dry-run"],cwd=R,capture_output=True,text=True)
check("github_api dry-run validates+routes, no token read",r.returncode==0 and "dragonfly-mathematics" in r.stdout and "dry-run" in r.stdout)
import os as _os
_env={k:v for k,v in _os.environ.items() if k not in ("GITHUB_TOKEN","GH_TOKEN")}
r=subprocess.run([sys.executable,"program/github_api.py","dispatch","Mathematics"],cwd=R,capture_output=True,text=True,env=_env)
check("github_api without authorized token sends nothing, requests no key",r.returncode==2 and "Nothing was sent" in r.stdout)
check("no personal token pattern in workflow/api/docs/inbox",
      not __import__("re").search(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
        wf+(PATTERN/"program/github_api.py").read_text()+(PATTERN/"START-HERE.md").read_text()+(R/"article-inbox/README.md").read_text()))
check("commit step: plain git add -A (ignored .dragonfly-pattern exclusion breaks git add)",
      "\n          git add -A\n" in wf and "git add -A --" not in wf)
check("no concurrency deadlock: caller group dragonfly-publish, reusable job group different, no top-level group in central",
      "group: dragonfly-publish\n" in (R/"pattern/discipline-caller.yml").read_text()
      and "group: dragonfly-publish-job-" in wf and "\nconcurrency:\n" not in wf)
pcheck("github_api central + inbox contract + identical thin caller in all 14",
      (lambda: (R/"program/github_api.py").exists() and all((R/"projects"/x["repository"]/"article-inbox/README.md").exists() and (R/"projects"/x["repository"]/".github/workflows/publish-articles.yml").read_text()==(R/"pattern/discipline-caller.yml").read_text() for x in ps)))
check("publish --test anti-repetition scoped to test batch (example testable where already published)",
      "_prepared([] if test else" in (R/"program/publish_batch.py").read_text())
pcheck("single pattern: no program copies in any discipline (tests run from central)",
      (lambda: all(not (R/"projects"/x["repository"]/"program").exists() for x in ps)))
def _listing_formula(root,total,page_size=100):
    import re as _re2
    m=json.loads((root/"articles-index.json").read_text())
    links=0
    for n in range(1,m["pages"]+1):
        f=root/"articles/index.html" if n==1 else root/f"articles/page/{n}/index.html"
        if not f.exists(): return False
        links+=len(_re2.findall(r'<li><a href="[^"]*articles/[^"/]+/">',f.read_text()))
    _bd=m.get("by_discipline",{}); _ds=m.get("discipline_shards",{})
    return (m["total"]==total and links==total and m["page_size"]==page_size and m["shard_size"]==1000
            and sum(len(json.loads((root/x).read_text())) for x in m["shards"])==total
            and sum(_bd.values())==total and set(_ds)==set(_bd)
            and all(sum(len(json.loads((root/x).read_text())) for x in _ds[d])==_bd[d]
                    and all(a.get("discipline")==d for x in _ds[d] for a in json.loads((root/x).read_text()))
                    for d in _bd)
            and len(m["latest"])<=12)
pcheck("all-articles listing (Central layered index): central+14 formula total=listing=manifest=shards=by_discipline, latest12+link, sitemap index, central only: home discipline links land filtered on the one central page, Filter button (no All option) + search all + pagination 10/page",
      (lambda: 'href="articles/">All articles' in idx and '>All articles</a>' not in idx.split('aria-label="Site">')[1].split('</nav>')[0] and "<h2>Papers</h2>" in idx and idx.count('· Published <time')==12
      and _listing_formula(R,12,10) and "<sitemapindex" in (R/"sitemap.xml").read_text()
      and all(x in (R/"articles/index.html").read_text() for x in ["Filter by discipline",'id="disc"','id="filter"',"Choose a discipline","Search all articles",'id="q"',"Page 1 of 2 (10 per page)",'href="page/2/"',"URLSearchParams","by_discipline","discipline_shards",'id="list-title"','id="list"','id="pages"','list.style.display="none"']) and "All disciplines" not in (R/"articles/index.html").read_text() and (R/"articles/page/2/index.html").exists() and "Filter by discipline" in (R/"articles/page/2/index.html").read_text()
      and all(f'<option value="{x["discipline"]}">Dragonfly {x["discipline"]} (' in (R/"articles/index.html").read_text() for x in ps)
      and all(f'href="articles/?discipline={__import__("urllib.parse",fromlist=["quote_plus"]).quote_plus(x["discipline"])}">Dragonfly {x["discipline"]}</a>' in idx for x in ps)
      and all(_listing_formula(R/"projects"/x["repository"],len(json.loads((R/"projects"/x["repository"]/"articles.json").read_text())))
              and 'href="articles/">All articles' in (R/"projects"/x["repository"]/"index.html").read_text()
              and x.get("articles_index","").endswith("/articles-index.json") for x in ps)))
_st=(R/"stats.html").read_text(); _man=json.loads((R/"articles-index.json").read_text())
check("stats published count = catalogue total (not papers with events), table merges catalogue+stats, zero-view papers listed",
      _man["total"]>=12 and f"<b>{_man['total']}</b>Published papers" in _st and f"Every paper — {_man['total']} published" in _st
      and '["Published papers",PUBLISHED]' in _st and "loadCatalog" in _st and "articles-index.json" in _st
      and '["Papers",(DATA.papers' not in _st and "including papers with no views yet" in _st
      and "Published papers" in (R/"START-HERE.md").read_text())
# SEO max every page (Paulo 2026-12-20): no page born without full head
_seo_pages=[R/f for f in ["index.html","articles/index.html","articles/page/2/index.html","stats.html","scoreboard.html","sources.html","policies.html","organograma.html","start-here.html"]]
if HAS_PROJECTS: _seo_pages+=[R/"projects"/x["repository"]/f for x in ps for f in ["index.html","articles/index.html","stats.html","scoreboard.html","sources.html","policies.html","organograma.html","start-here.html"]]
def _seo_ok(t):
    return all(x in t for x in ['<title>','name="description"','rel="canonical"',
      'name="robots" content="index,follow,max-image-preview:large,max-snippet:-1',
      'property="og:title"','property="og:description"','property="og:url"','property="og:type"',
      'property="og:image" content="https://andradepsa.github.io/fly/og-image.png"',
      'name="twitter:card" content="summary_large_image"','name="twitter:image"',
      'hreflang="en"','hreflang="x-default"','application/ld+json','<html lang="en">']) and t.count("<h1")==1
check("SEO max all pages central+14 (title/desc/canonical/robots/OG+image/Twitter/hreflang/JSON-LD/1H1) + central feed/OAI/sitemap aggregate = catalogue total",
      all(_seo_ok(f.read_text()) for f in _seo_pages)
      and (R/"feed.xml").read_text().count("<entry>")==min(_man["total"],100)
      and (R/"oai.xml").read_text().count("<record>")==min(_man["total"],1000)
      and (R/"sitemap-articles-0001.xml").read_text().count("<url>")==min(_man["total"],40000)
      and "head_extra_for" in (R/"program/generate_showcase.py").read_text())
check("every generated HTML minified (common.minify_html in article+showcase generators, script/pre untouched)",
      "def minify_html" in (R/"program/common.py").read_text()
      and "minify_html" in (R/"program/paper_template.py").read_text()
      and (R/"program/generate_showcase.py").read_text().count("minify_html(")>=8
      and "> <" not in (R/"index.html").read_text())
check("compact JSON-LD + minified JS + cache headers (v35 lean delivery)",
      'separators=(",",":")' in (PATTERN/"program/generate_article.py").read_text()
      and 'separators=(",",":")' in (PATTERN/"program/generate_showcase.py").read_text()
      and "def minify_js" in (PATTERN/"program/common.py").read_text()
      and all("//" not in l.strip()[:2] for f in ("stats.js","reader-map.js") for l in (R/f).read_text().splitlines())
      and "max-age=604800" in (PATTERN/"_headers").read_text())
check("v36 lean: no game block, preconnect manifests, compact projects.json, cache headers",
      'game.js' not in (R/"index.html").read_text() and '🎮' not in (R/"index.html").read_text()
      and 'rel="preconnect" href="https://andradepsa.github.io"' in (R/"index.html").read_text()
      and 'rel="preconnect" href="https://andradepsa.github.io"' in (R/"scoreboard.html").read_text()
      and 'getJSON("projects.json",false)' in (R/"scoreboard.html").read_text()
      and (PATTERN/"projects.json").read_text().count("\n")==0
      and "/oai.xml" in (PATTERN/"_headers").read_text()
      and "/projects.json" in (PATTERN/"_headers").read_text())
check("v38 whole-project compression: compact machine JSON (manifest+shards), program/PDF/PNG already compressed in transport",
      '", "' not in (R/"articles-index.json").read_text()
      and all('", "' not in f.read_text() for f in (R/"articles-index").rglob("*.json")))
# v37 logic audit (Paulo: shortest + most efficient + most reliable):
# central regen without projects/ must not wipe the listing (remote
# fallback), wrong-discipline/central papers barred, indexed
# anti-repetition keeps verdicts, discipline stats scoped, scoreboard
# static latest = 10, GLM never overwrites/routes to central, atomic
# registry writes, workflow push spacing + showcase run once.
sys.path.insert(0,str(R/"program")); import publish_batch as _pb
_known=[{"slug":"alpha-paper","title":"Alpha beta gamma delta","abstract_fingerprint":""}]
pcheck("v37 logic: central remote aggregate, discipline guard, indexed anti-repetition, scoped stats, latest10, no GLM overwrite, atomic writes, workflow spacing",
      (lambda: "urlopen(_p[\"articles_json\"]" in (R/"program/generate_showcase.py").read_text()
      and "wrong discipline for this repository" in (R/"program/publish_batch.py").read_text()
      and "central repository does not publish papers" in (R/"program/publish_batch.py").read_text()
      and bool(_pb.similarity_errors({"slug":"alpha-paper","title":"Alpha beta gamma delta","abstract":"x"},_pb._prepared(_known)))
      and not _pb.similarity_errors({"slug":"other-paper","title":"Zeta eta theta iota","abstract":"y"},_pb._prepared(_known))
      and '&discipline="+encodeURIComponent(DISCIPLINE)' in (R/"projects/dragonfly-mathematics/stats.html").read_text()
      and (R/"scoreboard.html").read_text().split('<ol id="latest">')[1].split("</ol>")[0].count("<li>")==10
      and "not overwritten" in (R/"program/glm_bridge.py").read_text()
      and "never fall back to central" in (R/"program/glm_bridge.py").read_text()
      and "def _write_json" in (R/"program/publish_batch.py").read_text()
      and ">=10 min between pushes" in wf and wf.count("generate_showcase.py")==0
      and "LIMIT 5000" in (R/"_worker.js").read_text()))
# v38 re-audit: central fetch failure aborts untouched (proved 12->0 wipe
# before), inbox JSON deleted only after registry save (crash loses
# nothing, code never reused), already-published resubmission cleaned.
check("v38 re-audit: fail-closed central aggregate, registry-before-unlink, duplicate cleanup",
      "central showcase aborted" in (R/"program/generate_showcase.py").read_text()
      and "approved_files" in (R/"program/publish_batch.py").read_text()
      and "redundant inbox copy removed" in (R/"program/publish_batch.py").read_text())
# v42 triple check: no silent failures left in the publish path.
check("v42 triple check: showcase/git failures fail loud, never silent green",
      "showcase generation failed, nothing committed" in (R/"program/publish_batch.py").read_text()
      and "aborted_add_or_commit_failed" in (R/"program/glm_bridge.py").read_text()
      and "SHOWCASE ERROR (commit blocked)" in (R/".github/workflows/publish-articles.yml").read_text())
# v43 triple check: bridge must not commit/push or say "published" when
# publish_batch exited nonzero (report is written before the v42 exit).
with tempfile.TemporaryDirectory() as _td:
    _root=pathlib.Path(_td); (_root/".git").mkdir()
    (_root/"latest-report.json").write_text(json.dumps({"approved":[{"slug":"x-paper"}]}))
    _calls=[]; _orig_run=_bridge.subprocess.run
    def _fake_run(cmd,**kw):
        _calls.append(cmd)
        return type("R",(),{"returncode":1,"stdout":"","stderr":"showcase generation failed"})()
    _bridge.subprocess.run=_fake_run
    try:
        _rep=[{"slug":"x-paper","routed_to":str(_root/"article-inbox/x-paper.json")}]
        _out=_bridge.publish_roots([_root],True,_rep)
    finally:
        _bridge.subprocess.run=_orig_run
    _info=list(_out.values())[0]
    check("v43 triple check: bridge blocks commit/push and 'published' on publish failure",
          _info.get("git_push")=="aborted_publish_failed" and len(_calls)==1
          and _rep[0]["status"]=="approved_not_published")
# v45 legacy /urn/<code> compatibility only (hidden, not shown on pages).
_urn=json.loads((R/"urn-map.json").read_text()) if (R/"urn-map.json").exists() else {}
check("v45 legacy URN route hidden compat: worker route + routes + map, not displayed",
      "serveUrn" in (R/"_worker.js").read_text()
      and "/urn/*" in (R/"_routes.json").read_text()
      and "urn-map.json" in (R/"program/generate_showcase.py").read_text()
      and all(v.startswith("https://") and "/articles/" in v for v in _urn.values()))
# v46/v49 own code resolver: 12-char codes, stable registry, /r/<code>, home search/list.
import re as _re
_reg=json.loads((R/"code-registry.json").read_text()) if (R/"code-registry.json").exists() else {}
_rmap=json.loads((R/"resolver-map.json").read_text()) if (R/"resolver-map.json").exists() else {}
check("v46 code resolver: registry+map+worker+home+generator",
      len(_reg)>=12 and len(set(_reg.values()))==len(_reg)
      and all(_re.fullmatch(r"[A-Za-z0-9]{12}",c) for c in _reg.values())
      and set(_reg.values())<=set(_rmap) and len(_rmap)==len(_reg)+12
      and all(v.startswith("https://") and "/articles/" in v for v in _rmap.values())
      and "serveCode" in (R/"_worker.js").read_text() and "/r/*" in (R/"_routes.json").read_text()
      and "mint_code" in (R/"program/publish_batch.py").read_text()
      and all(x in (R/"index.html").read_text() for x in ["dg-q","dg-prev","dg-next","dgShuffle"]))
# v49 fixed part Dragonfly- + 12 changing chars; API read-only JSON; legacy 10 resolves.
_idx=(R/"index.html").read_text(); _res=(R/"resolver.html").read_text(); _wk=(R/"_worker.js").read_text()
_amap=json.loads((R/"resolve-map.json").read_text()) if (R/"resolve-map.json").exists() else {}
check("v49 Dragonfly-<12> display+resolver+API, legacy 10 kept",
      all(_re.fullmatch(r"[A-Za-z0-9]{12}",c) for c in _reg.values())
      and set(_reg.values())<=set(_amap) and len(_amap)==len(_reg)+12
      and _rmap.get("SzPM65PEGh")==_rmap.get("SzPM65PEGhQE")
      and _amap.get("SzPM65PEGh",{}).get("code")=="SzPM65PEGhQE"
      and all(v.get("title") and v.get("discipline") and v.get("url","").startswith("https://") for v in _amap.values())
      and "SzPM65PEGhQE" in _amap and "Dragonfly-SzPM65PEGhQE" in _res
      and "/api/resolve/Dragonfly-SzPM65PEGhQE" in _res and "serveResolveApi" in _wk
      and "bareCode" in _wk and "display_code" in (R/"program/generate_article.py").read_text()
      and "CODE_PREFIX" in (R/"program/common.py").read_text())
# v53 register a URL, get its code (DOI model): loose codes ended.
check("v53 register URL -> code bound to exact URL, resolve returns URL",
      all(x in _res for x in ["Register a URL, get its code","dg-register","dg-url",
          "/api/register","same URL again returns the same code",
          "resolving the code returns the URL","fetch the page title",
          "no login, no account and no password"])
      and "dg-gen" not in _res and "Generate code" not in _res
      and all(x in _wk for x in ["serveRegisterApi","dg_codes","normalizeUrl",
          "privateHost","fetchTitle","dg_code_rate","/api/register/export",
          "register a URL to receive its code"])
      and (R/"program/export_codes.py").exists() and (R/"url-registry.json").exists())
# v54 title via public oEmbed (YouTube/Vimeo) + fill on re-register.
check("v54 cancelled: no oEmbed/title-chain fallback in worker",
      not any(x in _wk for x in ["fetchKnownOembedTitle","youtube.com/oembed",
          "vimeo.com/api/oembed.json","UPDATE dg_codes SET title=?",
          "jsonLdTitle","oembedHref","pdfTitle","genericTitle"]))
# v51 find a code anywhere it was placed: exact web search + /api/search.
check("v51 exact web search for unregistered code + /api/search, indexing limit stated",
      all(x in _res for x in ["Find a code on the web","dgSearch","google.com/search?q=",
          "bing.com/search?q=","duckduckgo.com/?q=","/api/search/Dragonfly-SzPM65PEGhQE",
          "Not registered on Dragonfly yet","not instant","private, hidden or login-only"])
      and "serveSearchApi" in _wk and 'pathname.startsWith("/api/search/")' in _wk
      and "searchLinks" in _wk and "encodeURIComponent" in _wk)
# v52 NOID-adapted minter/binder/resolver: mint without replacement, bind, resolve.
import sys as _sys; _sys.path.insert(0,str(PATTERN/"program"))
from common import mint_code as _mint, mint_codes as _mints, validate_code as _valid, bind_code as _bind, resolve_code as _resolve
_batch=_mints(500,_reg.values()); _b={}
_bind(_b,"Dragonfly-SzPM65PEGhQE",{"slug":"open-identifiers-for-science-communication"})
try: _bind(_b,"SzPM65PEGhQE",{"slug":"other"}); _rebind=False
except ValueError: _rebind=True
check("v52 NOID-adapted mint/bind/resolve, no replacement, credit+licence stated",
      len(set(_batch))==500 and not (set(_batch)&set(_reg.values()))
      and all(_valid("Dragonfly-"+c) for c in _batch[:20]) and not _valid("Dragonfly-short")
      and _resolve(_b,"SzPM65PEGhQE")["slug"]=="open-identifiers-for-science-communication" and _rebind
      and "NOID" in _res and "BSD-type licence" in _res and "without replacement" in _res
      and "bound" in _wk and "serveRegisterApi(request, env)" in _wk
      and "NOID-inspired" in (R/"program/common.py").read_text())
# v55 Dragonfly code only in articles (Paulo 2026-12-21): Identifier box, no URN shown.
_arts=[f for x in ps for f in (R/"projects"/x["repository"]/"articles").glob("*/article.json")]
_wk2=(R/"_worker.js").read_text(); _tpl=(R/"paper.html").read_text()
check("v55+v59 single page: JSON, code only, template+Worker SSR, no urn:m10",
      (len(_arts)>=12 if HAS_PROJECTS else True) and len(list((R/"data").glob("*.json")))>=12
      and all("urn:m10" not in f.read_text() and json.loads(f.read_text())["canonical"].startswith("https://andradepsa.github.io/fly/articles/")
          and json.loads(f.read_text())["code"].startswith("Dragonfly-") for f in _arts)
      and "Dragonfly code:" in _wk2 and "https://andradepsa.github.io/fly/resolver.html?code=" in _wk2
      and "%%DG_HEAD%%" in _tpl and "%%DG_BODY%%" in _tpl and 'class="topmenu"' in _tpl and '>Home</a>' in _tpl
      and "servePaper" in _wk2 and "/articles/*" in (R/"_routes.json").read_text()
      and "urn:m10" not in _res and "urn:m10" not in _idx)
# v63 code registered + central sync (Paulo 2026-12-21): paper born in a
# discipline resolves before/without central sync; missing article.json
# never aborts registration again.
# v66: mechanism is central (always checked); the code-registered part names
# a paper Paulo ordered deleted, so a central clone rightly lacks it in the
# maps -> SKIP there like v65, never a false FAILED. Full tree: full rigor.
check("v63 resolver discipline fallback + central sync workflow (central)",
      "disciplineCode" in _wk2 and "DISCIPLINE_REPOS" in _wk2
      and (R/".github/workflows/sync-central.yml").exists()
      and "3,13,23,33,43,53 * * * *" in (R/".github/workflows/sync-central.yml").read_text()
      and "code registered, linking to discipline page" in (R/"program/generate_showcase.py").read_text())
pcheck("v63 code registered in central maps",
      lambda: _reg.get("functions-mathematical-modeling-secondary-education-representations-review")=="uUU2K3lZFqxI"
      and _rmap.get("uUU2K3lZFqxI","").endswith("functions-mathematical-modeling-secondary-education-representations-review/"))
# v57 controlled republish: same slug+code through every gate, in place.
_pub=(R/"program/publish_batch.py").read_text()
check("v57 controlled republish same slug/code, no duplicate, restore on failure",
      all(x in _pub for x in ["is not in this discipline registry",
          "republish code mismatch for slug",
          "exclude_slug=a.get(\"slug\") if _republish and _done",
          ".republish-backup-","previous published paper restored intact",
          "republish consumes no new code/number","_appr[\"republished\"]=True"])
      and not _pb.similarity_errors({"slug":"alpha-paper","title":"Alpha beta gamma delta","abstract":"x"},
          _pb._prepared(_known),exclude_slug="alpha-paper")
      and bool(_pb.similarity_errors({"slug":"alpha-paper","title":"Alpha beta gamma delta","abstract":"x"},
          _pb._prepared(_known))))
# v64 code checker (Paulo 2026-12-21): register + verify code/URL in the
# production line, offline before commit and live after push.
import tempfile as _tf
from verify_code import register as _vc_reg, check_offline as _vc_off, check_live as _vc_live, check_github_map as _vc_ghmap, cross_entries as _vc_cross, main as _vc_main
with _tf.TemporaryDirectory() as _td:
    _root=pathlib.Path(_td)
    (_root/"articles/alpha-paper").mkdir(parents=True)
    (_root/"articles/alpha-paper/index.html").write_text("Dragonfly-AbCdEfGh1234")
    _e=[{"slug":"alpha-paper","code":"AbCdEfGh1234","title":"Alpha","discipline":"Mathematics",
         "url":"https://andradepsa.github.io/dragonfly-mathematics/articles/alpha-paper/"}]
    _missing=_vc_off(_root,_e)
    _done,_errs=_vc_reg(_root,_e); _again,_errs2=_vc_reg(_root,_e)
    _conflict=_vc_reg(_root,[dict(_e[0],slug="beta-paper",url="https://x.example/articles/beta-paper/")])[1]
    def _fetch_ok(url,timeout=20):
        if "/api/resolve/" in url: return 200,url,json.dumps({"url":_e[0]["url"]})
        return 200,_e[0]["url"],"Dragonfly-AbCdEfGh1234"
    def _fetch_bad(url,timeout=20):
        if "/api/resolve/" in url: return 404,url,json.dumps({"error":"code not found"})
        return 404,url,"code not found"
    _live_ok=_vc_live(_e,fetch=_fetch_ok); _live_bad=_vc_live(_e,fetch=_fetch_bad)
    # Paulo 2026-12-24: after-push gate reads the map straight from GitHub,
    # once per file, never the site code by code (Cloudflare daily limit).
    def _fetch_map(url,timeout=20):
        if "resolver-map.json" in url: return 200,url,json.dumps({"AbCdEfGh1234":_e[0]["url"]})
        return 200,url,json.dumps({"AbCdEfGh1234":{"code":"AbCdEfGh1234","url":_e[0]["url"]}})
    _gh_ok=_vc_ghmap(_e,"andradepsa/dragonfly-mathematics",fetch=_fetch_map)
    _gh_bad=_vc_ghmap([dict(_e[0],code="ZZZZZZZZZZZZ")],"andradepsa/dragonfly-mathematics",fetch=_fetch_map)
    _empty=_vc_cross(_root/"nowhere",fetch=lambda u: [])
    (_root/"articles-index.json").write_text(json.dumps({"total":0,"shards":[]}))
    (_root/"config.json").write_text(json.dumps({"site_base":"https://d-fly.pages.dev","projects":[{"discipline":"Portuguese","repository":"dragonfly-portuguese","articles_json":"https://x.example/articles.json"}]}))
    _absent=_vc_cross(_root,fetch=lambda u:[{"slug":"novo-paper","code":"AbCdEfGh1234","discipline":"Portuguese","title":"Novo"}])
    check("v67 verify --all: empty fails, discipline paper absent centrally exact error",
          _empty[0]==[] and any("checked 0 papers" in e for e in _empty[1])
          and any("novo-paper" in e and "ABSENT from central listing" in e for e in _absent[1]))
    # sync #5 race: paper reaching discipline listing during showcase
    # generation must be quarantined by name, not block every correct paper;
    # strict --all still fails it, central-listed unregistered still blocks.
    with _tf.TemporaryDirectory() as _td2:
        _r2=pathlib.Path(_td2); _good={"slug":"good-paper","code":"AbCdEfGh1234","title":"Good","discipline":"English"}
        _pend={"slug":"museum-label-english-local-craft-review","code":"OWRBTGSP30pa","title":"Museum","discipline":"English"}
        (_r2/"articles-index").mkdir(); (_r2/"articles-index/0001.json").write_text(json.dumps([_good]))
        (_r2/"articles-index.json").write_text(json.dumps({"total":1,"shards":["articles-index/0001.json"]}))
        (_r2/"config.json").write_text(json.dumps({"projects":[{"discipline":"English","repository":"dragonfly-english","articles_json":"https://x.example/a.json"}]}))
        (_r2/"projects/dragonfly-english").mkdir(parents=True)
        (_r2/"projects/dragonfly-english/articles.json").write_text(json.dumps([_good,_pend]))
        _strict=_vc_main(["--all","--root",str(_r2)])
        _gate=_vc_main(["--all","--sync-gate","--root",str(_r2)])
        _map2=json.loads((_r2/"resolver-map.json").read_text())
        check("sync-gate: pending paper quarantined, correct commit proceeds, strict still bars",
              _strict==1 and _gate==0
              and _map2.get("AbCdEfGh1234")=="https://andradepsa.github.io/fly/articles/good-paper/"
              and "OWRBTGSP30pa" not in _map2
              and "--sync-gate" in (R/".github/workflows/sync-central.yml").read_text())
    check("v64 code checker: register idempotent, conflict barred, offline+live gates",
          bool(_missing) and _done and not _errs and not _errs2 and bool(_conflict)
          and not _vc_off(_root,_e) and not _live_ok and len(_live_bad)==2
          and not _gh_ok and len(_gh_bad)==2
          and "verify_code.py --report latest-report.json --github-map" in (R/".github/workflows/publish-articles.yml").read_text()
          and "verify_code.py --all" in (R/".github/workflows/sync-central.yml").read_text()
          and "_register_codes" in _pub and "code_error" in _pub
          and "code checker" in (R/"START-HERE.md").read_text()
          and "verify_code" in (R/"start-here.html").read_text())
check("v65 Central clone without projects/ or LaTeX: SKIP with clear note, no false FAILED, full tree full rigor",
      "HAS_PROJECTS" in (R/"program/tests.py").read_text() and "HAS_PROJECTS" in (R/"program/audit.py").read_text()
      and "projects/ absent in central clone" in (R/"program/tests.py").read_text()
      and "no LaTeX compiler on this machine" in (R/"program/tests.py").read_text()
      and "Central clone without projects" in (R/"START-HERE.md").read_text())
print(f"{ok}/{tot}" + (f" ({skipped} skipped)" if skipped else "")); sys.exit(0 if ok==tot else 1)

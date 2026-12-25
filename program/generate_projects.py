#!/usr/bin/env python3
"""Generate one THIN project/repository per discipline (13 + Game = 14) under
projects/: own articles/inbox/registry only (about 1 GB), NO program copies.
SINGLE PATTERN (Paulo 2026-12-20): all logic lives in the central pattern;
each discipline carries only the identical 10-line caller workflow.
The central Dragonfly site calls every project through projects.json.
All names and articles in English: Dragonfly Mathematics, Dragonfly Portuguese,
Dragonfly Geography, Dragonfly Biology, and so on.
Usage: python3 program/generate_projects.py"""
import json,shutil,pathlib,subprocess,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from common import slugify as slug
R=pathlib.Path(__file__).resolve().parent.parent
CFG=json.loads((R/"config.json").read_text(encoding="utf-8"))
CODES={"Mathematics":"mat","Portuguese":"por","English":"eng","Chemistry":"che","Physics":"phy","History":"his","Geography":"geo","Biology":"bio","Philosophy":"phi","Sociology":"soc","Literature":"lit","General Knowledge":"gen","Computer Science":"com","Game":"gam"}
projects=[]
# Grow whenever needed: config "projects_per_discipline": a number (all disciplines)
# or {"Mathematics": 3} (one discipline). A new project is dragonfly-<discipline>-2, -3...
# (1 new GB each); the central site calls them all through projects.json, no code change.
qty=CFG.get("projects_per_discipline",1)
for d in CFG["disciplines"]:
  n=qty.get(d,1) if isinstance(qty,dict) else qty
  for vol in range(1,int(n)+1):
    repo=f"dragonfly-{slug(d)}"+(f"-{vol}" if vol>1 else ""); p=R/"projects"/repo
    (p/"article-inbox").mkdir(parents=True,exist_ok=True)
    (p/"articles").mkdir(exist_ok=True)
    # .gitkeep only while the discipline has no paper yet (dead otherwise)
    _keep=p/"articles/.gitkeep"
    if any(f.name!=".gitkeep" for f in (p/"articles").rglob("*") if f.is_file()):
        _keep.unlink(missing_ok=True)
    elif not _keep.exists(): _keep.write_text("",encoding="utf-8")
    if (R/".gitignore").exists(): shutil.copy(R/".gitignore",p/".gitignore")
    for _stale in ("program","examples","test","glm-inbox","article-inbox/processed"):
        shutil.rmtree(p/_stale,ignore_errors=True)
    for _stale in ("article-standard.md","article-schema.json","theoretical-base-sources.json","START-HERE.md","og-image.png"):
        (p/_stale).unlink(missing_ok=True)
    (p/".github/workflows").mkdir(parents=True,exist_ok=True)
    shutil.copy(R/"pattern/discipline-caller.yml",p/".github/workflows/publish-articles.yml")
    # Slim (audit 2026-12-20): discipline config = identity ONLY, the exact
    # keys common.py reads as overrides. Every shared setting lives once in
    # the central config; copying it into 14 repos was dead duplication.
    cfg={"project":f"Dragonfly {d}","discipline":d,"disciplines":[d],
        "discipline_code":CODES[d]+(str(vol) if vol>1 else ""),"volume":vol,"site_base":f"https://andradepsa.github.io/{repo}"}
    (p/"config.json").write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding="utf-8")
    for f,txt in [("articles.json","[]"),("identifier-registry.json",json.dumps({"next":1,"articles":{}},indent=2))]:
        if not (p/f).exists(): (p/f).write_text(txt,encoding="utf-8")
    if not (p/"article-inbox/reservations.md").exists(): shutil.copy(R/"article-inbox/reservations.md",p/"article-inbox/reservations.md")
    shutil.copy(R/"article-inbox/schedule.md",p/"article-inbox/schedule.md")  # shared: always synced (batch 500 rule)
    shutil.copy(R/"article-inbox/README.md",p/"article-inbox/README.md")  # shared: GitHub API inbox contract
    _reg=json.loads((R/"theoretical-base-sources.json").read_text(encoding="utf-8"))
    _general=", ".join(s["name"] for s in _reg["sources"] if "*" in s.get("disciplines",[]))
    _mine=", ".join(_reg.get("discipline_bases",{}).get(d,[]))
    _all="\n".join(f"- **{k}:** {', '.join(v)}" for k,v in _reg.get("discipline_bases",{}).items())
    _central=CFG.get("central_folder",{})
    (p/"CENTRAL-SOURCE.md").write_text(f"# Single central folder — edit only there\n\nThis discipline project publishes its own articles here ({repo}, about 1 GB), but the complete Dragonfly project lives in ONE central folder/repository: {_central.get('repository_url','https://github.com/andradepsa/dragonfly')} (site: {_central.get('url','https://andradepsa.github.io/dragonfly/')}).\n\n**Rule for every AI:** make every shared change ONLY in the central folder, that is the single pattern for everything. This project is THIN: no program/standard copies live here; its 10-line caller workflow invokes the central reusable workflow, which checks out the pattern fresh on every run. Changing the pattern = one central commit; never edit pattern behaviour here. Only this discipline's own articles, inbox, reservations and identifier registry belong here.\n\nAccess the complete central folder: manual (README), article standard, theoretical base sources for all 14 disciplines, policies and every discipline project are linked from the central site.\n",encoding="utf-8")
    (p/"README.md").write_text(f"# Dragonfly {d} 🪰\nStandalone project for the **{d}** discipline (1 of the 14 Dragonfly projects, about 1 GB for this discipline alone). Scientific articles of 10 to 15 pages, in English only, by Paulo Sérgio de Andrade (ORCID https://orcid.org/0009-0007-6299-2008), with its Dragonfly code, showcase page + LaTeX + PDF.\n\nTo publish: reserve the topic in `article-inbox/reservations.md`, drop the article JSON into `article-inbox/` in your time window, pre-test with the central pattern (`DRAGONFLY_ROOT=. python3 <central>/program/pre_test_article.py article.json`); GitHub Actions publishes automatically in batches of up to 500 articles (1 batch = 1 commit/push, pushes spaced at least 10 minutes apart, max 6/hour — safely below GitHub limits; extras deferred, never lost). The central site calls this project: https://andradepsa.github.io/dragonfly/\n\n## Single central folder — edit only there\nThis project publishes {d} articles here, but accesses the complete central Dragonfly folder/repository (https://github.com/andradepsa/dragonfly). Make every pattern change ONLY in the central folder (one commit reaches all 14 on their next run); this repo is thin and carries no pattern copies. See `CENTRAL-SOURCE.md`.\n\n## Theoretical base sources (for authors and AIs entering this project)\nThese recognized scientific sources are available as the theoretical base of every article, beyond BNCC (BNCC is curricular alignment only and never counts as theoretical base). Every article needs at least 3 references from these sources, at least 2 distinct ones, with the Theoretical Background citing at least 2 distinct ones — the pre-test enforces it. Full registry in the central pattern: `theoretical-base-sources.json` ({len(_reg['sources'])} sources), also listed on the site's own sources subpage (`sources.html`, linked from the home page).\n\n**General sources (all disciplines):** {_general}.\n\n**{d} sources:** {_mine}.\n\n**Sources by discipline (all 14):**\n{_all}\n\n## Paper statistics (automatic)\nEvery paper counts views, unique readers, PDF and LaTeX downloads, citation copies, shares, reading completions, reading time and scroll depth, shown on the paper page itself and on the central dashboard https://andradepsa.github.io/fly/stats.html . This discipline posts its events to the central endpoint https://d-fly.pages.dev/api/stats (stats.js output copy refreshed by the central pattern on every publish); downloads go through the counted central /download endpoint. Nothing to configure per paper: publishing wires it automatically.\n",encoding="utf-8")
    _show=subprocess.run([sys.executable,str(R/"program/generate_showcase.py")],cwd=p,capture_output=True,text=True,check=False,env={**__import__("os").environ,"DRAGONFLY_ROOT":str(p)})
    if _show.returncode!=0: raise SystemExit(f"showcase failed for {p.name}: {(_show.stderr or _show.stdout or '')[-500:]}")
    projects.append({"discipline":d,"name":f"Dragonfly {d}","volume":vol,"code":CODES[d]+(str(vol) if vol>1 else ""),"repository":repo,
        "url":f"https://andradepsa.github.io/{repo}/","articles_json":f"https://andradepsa.github.io/{repo}/articles.json","articles_index":f"https://andradepsa.github.io/{repo}/articles-index.json","articles_url":f"https://andradepsa.github.io/{repo}/articles/"})
(R/"projects.json").write_text(json.dumps(projects,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
CFG["projects"]=projects
(R/"config.json").write_text(json.dumps(CFG,ensure_ascii=False,indent=2),encoding="utf-8")
print(len(projects),"projects:",", ".join(p["repository"] for p in projects))

# Central (separada, nao e disciplina): config central_volumes=3 gera
# projects/dragonfly-2 e dragonfly-3 (terceiras criadas 2026-12-25), e assim por diante.
# A central antiga continua chamada e usada; nada e movido ou apagado.
central_qty=int(CFG.get("central_volumes",1))
central_volumes=["dragonfly"]+[f"dragonfly-{v}" for v in range(2,central_qty+1)]
for vol,repo in enumerate(central_volumes,1):
 if vol==1: continue
 p=R/"projects"/repo; p.mkdir(parents=True,exist_ok=True)
 (p/"README.md").write_text(f"# Dragonfly central (volume {vol})\n\nVolume novo da central, criado ao atingir 1 GB no volume anterior. A central anterior continua chamada e usada (lista, dados, mapa de codigos, pagina, submissao e programas); nada foi movido ou apagado.\n",encoding="utf-8")
 (p/"config.json").write_text(json.dumps({"project":"Dragonfly central","volume":vol,"repository":repo,"central_source":"andradepsa/dragonfly"},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 (p/"volumes.json").write_text(json.dumps({"central_volumes":central_volumes,"active":repo},indent=2)+"\n",encoding="utf-8")
CFG.setdefault("central_folder",{})["volumes"]=central_volumes
CFG["central_folder"].setdefault("active_volume","dragonfly")
CFG["central_folder"].setdefault("next_volume","dragonfly-2")
CFG["central_folder"].setdefault("after_next_volume","dragonfly-3")
(R/"config.json").write_text(json.dumps(CFG,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("central volumes:",central_volumes)

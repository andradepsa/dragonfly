#!/usr/bin/env python3
"""Generate one project/repository per discipline (13 + Game = 14) under projects/,
each autonomous (own program, inbox, workflow; about 1 GB for its own articles).
The central Dragonfly site calls every project through projects.json.
All names and articles in English: Dragonfly Mathematics, Dragonfly Portuguese,
Dragonfly Geography, Dragonfly Biology, and so on.
Usage: python3 program/generate_projects.py"""
import json,shutil,pathlib,re,subprocess,sys
R=pathlib.Path(__file__).resolve().parent.parent
CFG=json.loads((R/"config.json").read_text(encoding="utf-8"))
CODES={"Mathematics":"mat","Portuguese":"por","English":"eng","Chemistry":"che","Physics":"phy","History":"his","Geography":"geo","Biology":"bio","Philosophy":"phi","Sociology":"soc","Literature":"lit","General Knowledge":"gen","Computer Science":"com","Game":"gam"}
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
projects=[]
# Grow whenever needed: config "projects_per_discipline": a number (all disciplines)
# or {"Mathematics": 3} (one discipline). A new project is dragonfly-<discipline>-2, -3...
# (1 new GB each); the central site calls them all through projects.json, no code change.
qty=CFG.get("projects_per_discipline",1)
for d in CFG["disciplines"]:
  n=qty.get(d,1) if isinstance(qty,dict) else qty
  for vol in range(1,int(n)+1):
    repo=f"dragonfly-{slug(d)}"+(f"-{vol}" if vol>1 else ""); p=R/"projects"/repo
    (p/"article-inbox/processed").mkdir(parents=True,exist_ok=True)
    for _sub in ("processed","rejected","prompts"):
        (p/"glm-inbox"/_sub).mkdir(parents=True,exist_ok=True)
    if not (p/"glm-inbox/.gitkeep").exists(): (p/"glm-inbox/.gitkeep").write_text("",encoding="utf-8")
    (p/"articles").mkdir(exist_ok=True); (p/"examples").mkdir(exist_ok=True)
    for keep in (p/"articles/.gitkeep",p/"article-inbox/processed/.gitkeep"):
        if not keep.exists(): keep.write_text("",encoding="utf-8")
    shutil.copytree(R/"program",p/"program",dirs_exist_ok=True,ignore=shutil.ignore_patterns("__pycache__","generate_projects.py","audit.py"))
    shutil.copytree(R/".github",p/".github",dirs_exist_ok=True)
    shutil.copy(R/"game.js",p/"game.js"); shutil.copy(R/"stats.js",p/"stats.js"); shutil.copy(R/"reader-map.js",p/"reader-map.js")
    if (R/".gitignore").exists(): shutil.copy(R/".gitignore",p/".gitignore")
    for f in ("article-standard.md","article-schema.json","theoretical-base-sources.json","organograma.html","START-HERE.md"):
        shutil.copy(R/f,p/f)
    cfg=dict(CFG); cfg.update({"project":f"Dragonfly {d}","discipline":d,"disciplines":[d],
        "discipline_code":CODES[d]+(str(vol) if vol>1 else ""),"volume":vol,"site_base":f"https://andradepsa.github.io/{repo}"})
    cfg.pop("projects",None); cfg.pop("projects_per_discipline",None)
    cfg["central_folder"]=CFG.get("central_folder",{})
    (p/"config.json").write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding="utf-8")
    for f,txt in [("articles.json","[]"),("identifier-registry.json",json.dumps({"next":1,"articles":{}},indent=2))]:
        if not (p/f).exists(): (p/f).write_text(txt,encoding="utf-8")
    if not (p/"article-inbox/reservations.md").exists(): shutil.copy(R/"article-inbox/reservations.md",p/"article-inbox/reservations.md")
    shutil.copy(R/"article-inbox/schedule.md",p/"article-inbox/schedule.md")  # shared: always synced (batch 500 rule)
    shutil.copy(R/"article-inbox/README.md",p/"article-inbox/README.md")  # shared: GitHub API inbox contract
    ex=json.loads((R/"examples/example-article.json").read_text(encoding="utf-8")); ex["discipline"]=d
    (p/"examples/example-article.json").write_text(json.dumps(ex,ensure_ascii=False,indent=2),encoding="utf-8")
    _reg=json.loads((R/"theoretical-base-sources.json").read_text(encoding="utf-8"))
    _general=", ".join(s["name"] for s in _reg["sources"] if "*" in s.get("disciplines",[]))
    _mine=", ".join(_reg.get("discipline_bases",{}).get(d,[]))
    _all="\n".join(f"- **{k}:** {', '.join(v)}" for k,v in _reg.get("discipline_bases",{}).items())
    _central=CFG.get("central_folder",{})
    (p/"CENTRAL-SOURCE.md").write_text(f"# Single central folder — edit only there\n\nThis discipline project publishes its own articles here ({repo}, about 1 GB), but the complete Dragonfly project lives in ONE central folder/repository: {_central.get('repository_url','https://github.com/andradepsa/dragonfly')} (site: {_central.get('url','https://andradepsa.github.io/dragonfly/')}).\n\n**Rule for every AI:** make every shared change ONLY in the central folder, then run `{_central.get('sync_command','python3 program/generate_projects.py')}` there to sync all discipline projects. Shared files in this project (program/, article-standard.md, article-schema.json, theoretical-base-sources.json, organograma.html, START-HERE.md/start-here.html, game.js, stats.js, reader-map.js, workflow, showcase) are generated copies and are overwritten on sync — never edit them here. Only this discipline's own articles, inbox, reservations and identifier registry belong here.\n\nAccess the complete central folder: manual (README), article standard, theoretical base sources for all 14 disciplines, policies and every discipline project are linked from the central site.\n",encoding="utf-8")
    (p/"README.md").write_text(f"# Dragonfly {d} 🪰\nStandalone project for the **{d}** discipline (1 of the 14 Dragonfly projects, about 1 GB for this discipline alone). Scientific articles of 10 to 15 pages, in English only, by Paulo Sérgio de Andrade (ORCID https://orcid.org/0009-0007-6299-2008), with URN (code `{CODES[d]}`), showcase page + LaTeX + PDF.\n\nTo publish: reserve the topic in `article-inbox/reservations.md`, drop the article JSON into `article-inbox/` in your time window, pre-test with `python3 program/pre_test_article.py article.json`; GitHub Actions publishes automatically in batches of up to 500 articles (1 batch = 1 commit/push, pushes spaced at least 10 minutes apart, max 6/hour — safely below GitHub limits; extras deferred, never lost). The central site calls this project: https://andradepsa.github.io/dragonfly/\n\n## Single central folder — edit only there\nThis project publishes {d} articles here, but accesses the complete central Dragonfly folder/repository (https://github.com/andradepsa/dragonfly). Make every shared change ONLY in the central folder and sync with `python3 program/generate_projects.py`; shared files here are generated copies, overwritten on sync. See `CENTRAL-SOURCE.md`.\n\n## Theoretical base sources (for authors and AIs entering this project)\nThese recognized scientific sources are available as the theoretical base of every article, beyond BNCC (BNCC is curricular alignment only and never counts as theoretical base). Every article needs at least 3 references from these sources, at least 2 distinct ones, with the Theoretical Background citing at least 2 distinct ones — the pre-test enforces it. Full registry: `theoretical-base-sources.json` ({len(_reg['sources'])} sources), also listed on the site's own sources subpage (`sources.html`, linked from the home page).\n\n**General sources (all disciplines):** {_general}.\n\n**{d} sources:** {_mine}.\n\n**Sources by discipline (all 14):**\n{_all}\n\n## Paper statistics (automatic)\nEvery paper counts views, unique readers, PDF and LaTeX downloads, citation copies, shares, reading completions, reading time and scroll depth, shown on the paper page itself and on the central dashboard https://d-fly.pages.dev/stats.html . This discipline posts its events to the central endpoint https://d-fly.pages.dev/api/stats (stats.js, generated copy - edit only in the central folder); downloads go through the counted central /download endpoint. Nothing to configure per paper: publishing wires it automatically.\n",encoding="utf-8")
    subprocess.run([sys.executable,"program/generate_showcase.py"],cwd=p,capture_output=True)
    projects.append({"discipline":d,"name":f"Dragonfly {d}","volume":vol,"code":CODES[d]+(str(vol) if vol>1 else ""),"repository":repo,
        "url":f"https://andradepsa.github.io/{repo}/","articles_json":f"https://andradepsa.github.io/{repo}/articles.json","articles_index":f"https://andradepsa.github.io/{repo}/articles-index.json","articles_url":f"https://andradepsa.github.io/{repo}/articles/"})
(R/"projects.json").write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding="utf-8")
CFG["projects"]=projects
(R/"config.json").write_text(json.dumps(CFG,ensure_ascii=False,indent=2),encoding="utf-8")
print(len(projects),"projects:",", ".join(p["repository"] for p in projects))

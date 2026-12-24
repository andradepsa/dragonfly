#!/usr/bin/env python3
"""Dragonfly code checker (Paulo 2026-12-21): the little program in the
production line that registers and verifies every paper's Dragonfly code.

Why: a paper was published with code Dragonfly-uUU2K3lZFqxI printed on it,
but the code was never registered centrally, so the resolver returned
"code not found". Nobody had tested the code itself. Now the line does,
automatically, in two gates:

1. OFFLINE, before commit (publish_batch + central sync): register the
   code -> URL in resolver-map.json/resolve-map.json (idempotent, never
   overwrites a different URL for the same code) and verify format,
   registration, exact URL, no duplicate code, code printed on the page.
   Failure blocks the commit (fail closed, like the showcase gate).
2. AFTER PUSH (publish workflow, Paulo 2026-12-24): read the code map
   files straight from GitHub (resolver-map.json + resolve-map.json of
   the discipline repo, one fetch each) and verify every approved
   paper's code -> URL pair is registered there. Calling the site code
   by code (/api/resolve + /r on d-fly) burned the free Cloudflare
   daily limit and closed red even when publishing passed; the map on
   GitHub is the same registration, read once. --live keeps the old
   site test for manual use only. Retries while GitHub propagates;
   still failing = workflow red, exact error per paper.

Usage:
  python3 program/verify_code.py --report latest-report.json --register
  python3 program/verify_code.py --report latest-report.json --live
  python3 program/verify_code.py --all            # offline, every code
  python3 program/verify_code.py Dragonfly-<code> --live
Root: $DRAGONFLY_ROOT or cwd (discipline repo or central)."""
import argparse,concurrent.futures,json,os,pathlib,re,sys,time,urllib.request,urllib.error
RESOLVER="https://d-fly.pages.dev"
CODE_RE=re.compile(r"^[A-Za-z0-9]{12}$")
def bare(v):
    v=str(v or "").strip()
    return v[len("Dragonfly-"):] if v.lower().startswith("dragonfly-") else v
def _load(path,default):
    try: return json.loads(path.read_text(encoding="utf-8"))
    except Exception: return default
def _write(path,obj):
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,separators=(",",":")),encoding="utf-8"); tmp.replace(path)
def entries_from_report(root,report_path):
    rep=_load(pathlib.Path(report_path),{})
    cfg=_load(root/"config.json",{})
    base=RESOLVER  # o codigo registra sempre a pagina central do artigo, nunca a da disciplina (GitHub)
    out=[]
    for a in rep.get("approved",[]):
        if not isinstance(a,dict) or not a.get("slug") or not a.get("code"): continue
        out.append({"slug":a["slug"],"code":bare(a["code"]),"title":a.get("title",""),
                    "discipline":a.get("discipline",""),
                    "url":f"{base}/articles/{a['slug']}/"})
    return out
def _rows(v): return [x for x in v if isinstance(x,dict) and x.get("slug")] if isinstance(v,list) else []
def cross_entries(root,fetch=None):
    """--all source of truth: central listing CROSSED with discipline
    listings (never the resolver map alone: that was circular, a paper
    absent centrally was absent from the map and passed unchecked, and an
    empty map passed with checked=[]). Returns (entries, exact errors)."""
    cfg=_load(root/"config.json",{}); base=RESOLVER  # o codigo registra sempre a pagina central do artigo, nunca a da disciplina (GitHub)
    errors=[]; central={}
    idx=_load(root/"articles-index.json",{})
    if isinstance(idx,dict) and idx.get("shards"):
        for shard in idx["shards"]:
            for a in _rows(_load(root/str(shard),[])): central[a["slug"]]=a
        if idx.get("total")!=len(central):
            errors.append(f"central listing: articles-index.json total={idx.get('total')!r} but shards hold {len(central)} papers; regenerate central showcase (sync-central)")
    if not central:
        for a in _rows(_load(root/"articles.json",[])): central[a["slug"]]=a
    disc={}
    projects=cfg.get("projects") or _load(root/"projects.json",[])
    if isinstance(projects,list) and projects:
        for pr in projects:
            if not isinstance(pr,dict): continue
            f=root/"projects"/str(pr.get("repository",""))/"articles.json"; rows=None
            if f.exists(): rows=_rows(_load(f,[]))
            elif pr.get("articles_json"):
                try:
                    if fetch is not None: rows=_rows(fetch(pr["articles_json"]))
                    else:
                        req=urllib.request.Request(pr["articles_json"],headers={"User-Agent":"Dragonfly-code-check/1.0"})
                        with urllib.request.urlopen(req,timeout=20) as r: rows=_rows(json.loads(r.read().decode("utf-8")))
                except Exception as ex:
                    errors.append(f"{pr.get('discipline','?')}: cannot read discipline listing {pr['articles_json']} ({type(ex).__name__}: {str(ex)[:160]}); cannot prove central is complete"); rows=[]
            for a in rows or []: disc[a["slug"]]=a
    else:
        for f in sorted((root/"projects").glob("*/articles.json")):
            for a in _rows(_load(f,[])): disc[a["slug"]]=a
    data={f.stem for f in (root/"data").glob("*.json")} if (root/"data").exists() else set()
    reg=_load(root/"code-registry.json",{}); amap=_load(root/"resolve-map.json",{})
    entries=[]
    for slug in sorted(set(central)|set(disc)|data):
        c,d=central.get(slug),disc.get(slug)
        if d and not c: errors.append(f"{slug}: published in discipline {d.get('discipline','?')} but ABSENT from central listing (articles-index.json); run sync-central, entered A must exit A")
        if c and disc and not d: errors.append(f"{slug}: in central listing but ABSENT from discipline listings; stale central entry or discipline listing broken")
        if slug in data and not c: errors.append(f"{slug}: data/{slug}.json exists but ABSENT from central listing; run sync-central")
        codes={bare(x.get("code")) for x in (c,d) if x and x.get("code")}
        if reg.get(slug): codes.add(bare(reg[slug]))
        codes.discard("")
        if len(codes)>1: errors.append(f"{slug}: code mismatch across central/discipline/registry: {sorted(codes)}; keep the registered code")
        code=next(iter(codes),"")
        if not code:
            errors.append(f"{slug}: no Dragonfly code in central listing, discipline listing or code-registry.json; register it before publishing"); continue
        url=f"{base}/articles/{slug}/"; mapped=(amap.get(code) or {}).get("url","")
        if mapped and str(mapped).rstrip("/").endswith(f"/articles/{slug}"): url=mapped
        a=c or d or {}
        entries.append({"slug":slug,"code":code,"title":a.get("title",""),"discipline":a.get("discipline",""),"url":url,
                        "in_central":bool(c),"in_discipline":bool(d)})
    if not entries:
        errors.append("verify --all: checked 0 papers (central listing and discipline listings empty/unreadable); refusing to pass empty")
    return entries,errors
def entries_all(root):
    return cross_entries(root)[0]
def register(root,entries):
    """Bind code -> URL in the maps. Idempotent; a code already bound to a
    DIFFERENT url/slug is an error and nothing is written (never steal or
    silently move a code). Returns (registered, errors)."""
    rmap=_load(root/"resolver-map.json",{}); amap=_load(root/"resolve-map.json",{})
    creg_path=root/"code-registry.json"; creg=_load(creg_path,{}) if creg_path.exists() else None
    errors=[]; done=[]
    for e in entries:
        code,url,slug=e["code"],e["url"],e["slug"]
        if not CODE_RE.match(code):
            errors.append(f"{slug}: code {code!r} is not Dragonfly-<12> (12 letters/digits); mint a valid code"); continue
        old=rmap.get(code)
        if old and old!=url and not old.rstrip("/").endswith(f"/articles/{slug}"):
            errors.append(f"{slug}: code Dragonfly-{code} already registered to {old!r}, not {url!r}; codes are never moved or reused"); continue
        if creg is not None and creg.get(slug) and bare(creg[slug])!=code:
            errors.append(f"{slug}: code-registry has {creg[slug]!r}, paper has Dragonfly-{code}; keep the registered code"); continue
        rmap[code]=url
        amap[code]={"code":code,"title":e.get("title",""),"discipline":e.get("discipline",""),"url":url}
        if creg is not None: creg[slug]=code
        done.append(e)
    if errors: return [],errors
    _write(root/"resolver-map.json",rmap); _write(root/"resolve-map.json",amap)
    if creg is not None:
        tmp=creg_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(creg,ensure_ascii=False,indent=1,sort_keys=True),encoding="utf-8"); tmp.replace(creg_path)
    return done,[]
def check_offline(root,entries):
    """Registration + URL + printed code, no network. Exact errors."""
    rmap=_load(root/"resolver-map.json",{}); amap=_load(root/"resolve-map.json",{})
    errors=[]; seen={}
    for e in entries:
        slug,code,url=e["slug"],e["code"],e["url"]
        if not CODE_RE.match(code):
            errors.append(f"{slug}: invalid code {code!r} (must be Dragonfly-<12>)"); continue
        if code in seen and seen[code]!=slug:
            errors.append(f"duplicate code Dragonfly-{code} for {seen[code]} and {slug}"); continue
        seen[code]=slug
        if rmap.get(code)!=url:
            errors.append(f"{slug}: code Dragonfly-{code} not registered to {url!r} in resolver-map.json (found {rmap.get(code)!r}); register it before publishing")
        a=amap.get(code) or {}
        if a.get("url")!=url or bare(a.get("code"))!=code:
            errors.append(f"{slug}: resolve-map.json entry for Dragonfly-{code} is {a!r}, expected url {url!r}; register it before publishing")
        page=root/"articles"/slug/"index.html"
        if page.exists() and f"Dragonfly-{code}" not in page.read_text(encoding="utf-8",errors="ignore"):
            errors.append(f"{slug}: page articles/{slug}/index.html does not print Dragonfly-{code}")
    return errors
def _get(url,timeout=20):
    req=urllib.request.Request(url,headers={"User-Agent":"Dragonfly-code-check/1.0"})
    with urllib.request.urlopen(req,timeout=timeout) as r:
        return r.status,r.geturl(),r.read().decode("utf-8","ignore")
def _same_paper(url,slug):
    return str(url or "").rstrip("/").endswith(f"/articles/{slug}")
def check_live_one(e,fetch=_get):
    """Test the generated code + URL resolving, for real. Central canonical
    and discipline URL are both this paper (path must end /articles/<slug>/)."""
    slug,code=e["slug"],e["code"]; errors=[]
    try:
        st,_,body=fetch(f"{RESOLVER}/api/resolve/Dragonfly-{code}")
        got=json.loads(body)
        if st!=200 or not _same_paper(got.get("url"),slug):
            errors.append(f"{slug}: /api/resolve/Dragonfly-{code} returned {st} {body[:200]!r}, expected this paper's URL")
    except Exception as ex:
        errors.append(f"{slug}: /api/resolve/Dragonfly-{code} failed ({type(ex).__name__}: {str(ex)[:200]}); code not resolving")
    try:
        st,final,body=fetch(f"{RESOLVER}/r/Dragonfly-{code}")
        if st!=200 or not _same_paper(final,slug):
            errors.append(f"{slug}: /r/Dragonfly-{code} opened {st} {final!r}, expected the paper page")
        elif f"Dragonfly-{code}" not in body:
            errors.append(f"{slug}: resolved page {final} does not print Dragonfly-{code}")
    except Exception as ex:
        errors.append(f"{slug}: /r/Dragonfly-{code} failed ({type(ex).__name__}: {str(ex)[:200]}); code not resolving")
    return errors
def check_github_map(entries,repo,retries=1,delay=30,fetch=_get,sleep=time.sleep):
    """After-push gate (Paulo 2026-12-24): read resolver-map.json and
    resolve-map.json straight from GitHub, once each per attempt, and
    verify every approved code -> URL pair. No site call per code, so
    the Cloudflare daily limit is never burned by verification."""
    errors=[]
    for attempt in range(max(1,retries)):
        errors=[]; maps={}
        for name in ("resolver-map.json","resolve-map.json"):
            url=f"https://raw.githubusercontent.com/{repo}/main/{name}?v={int(time.time())}"
            try:
                st,_,body=fetch(url,timeout=60); maps[name]=json.loads(body)
                if st!=200 or not isinstance(maps[name],dict): raise ValueError(f"HTTP {st}")
            except Exception as ex:
                errors.append(f"github map {repo}/{name} unreadable ({type(ex).__name__}: {str(ex)[:160]}); cannot verify codes")
        if not errors:
            rmap,amap=maps["resolver-map.json"],maps["resolve-map.json"]
            for e in entries:
                slug,code,url=e["slug"],e["code"],e["url"]
                if rmap.get(code)!=url:
                    errors.append(f"{slug}: code Dragonfly-{code} not registered to {url!r} in GitHub {repo}/resolver-map.json (found {rmap.get(code)!r})")
                a=amap.get(code) or {}
                if a.get("url")!=url or bare(a.get("code"))!=code:
                    errors.append(f"{slug}: GitHub {repo}/resolve-map.json entry for Dragonfly-{code} is {a!r}, expected url {url!r}")
        if not errors: return []
        if attempt+1<retries: sleep(delay)
    return errors
def check_live(entries,retries=1,delay=30,fetch=_get,sleep=time.sleep):
    pending=list(entries); errors=[]
    for attempt in range(max(1,retries)):
        errors=[]
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for errs in ex.map(lambda e: check_live_one(e,fetch),pending):
                errors+=errs
        if not errors: return []
        bad={e["slug"] for e in pending if any(x.startswith(e["slug"]+":") for x in errors)}
        pending=[e for e in pending if e["slug"] in bad]
        if attempt+1<retries: sleep(delay)
    return errors
def main(argv=None):
    p=argparse.ArgumentParser(description="Register and verify Dragonfly codes (offline + live).")
    p.add_argument("codes",nargs="*",help="Dragonfly-<code> to check")
    p.add_argument("--root",default=os.environ.get("DRAGONFLY_ROOT") or ".")
    p.add_argument("--report",help="latest-report.json: check its approved papers")
    p.add_argument("--all",action="store_true",help="check every registered code")
    p.add_argument("--register",action="store_true",help="register code->URL in the maps first")
    p.add_argument("--sync-gate",action="store_true",
                   help="with --all, in sync-central only: papers that reached a discipline "
                        "listing after the showcase snapshot was generated are quarantined "
                        "by name for the next sync instead of blocking the commit of every "
                        "correct paper; a paper IN the central listing without its code "
                        "registered to the central URL still blocks")
    p.add_argument("--live",action="store_true",help="also test code+URL resolving live (manual only)")
    p.add_argument("--github-map",nargs="?",const="",default=None,metavar="OWNER/REPO",
                   help="after push: verify code->URL in resolver-map.json/resolve-map.json "
                        "read straight from GitHub (default repo: $GITHUB_REPOSITORY); "
                        "no site call per code")
    p.add_argument("--retries",type=int,default=1); p.add_argument("--delay",type=int,default=30)
    a=p.parse_args(argv); root=pathlib.Path(a.root).resolve()
    cross_errors=[]
    if a.report: entries=entries_from_report(root,a.report)
    elif a.all: entries,cross_errors=cross_entries(root)
    else:
        amap=_load(root/"resolve-map.json",{})
        entries=[]
        for c in a.codes:
            v=amap.get(bare(c)) or {}
            entries.append({"slug":str(v.get("url","")).rstrip("/").rsplit("/",1)[-1] or bare(c),
                            "code":bare(c),"title":v.get("title",""),"discipline":v.get("discipline",""),
                            "url":v.get("url","")})
    errors=list(cross_errors); quarantined=[]; warnings=[]
    if a.sync_gate and a.all:
        # Sync race (2026-12-21, sync #5): showcase generation takes minutes
        # fetching every discipline; a paper published meanwhile is in the
        # discipline listing this gate re-reads but not in the snapshot just
        # generated, so the strict cross-check blocked the commit of ALL
        # correct papers (the ten stayed HTTP 500). Quarantine only those
        # not-yet-central papers, named in the report: the next sync (10 min,
        # or check-central auto_fix) generates their data/<slug>.json, listing
        # entry and code registration. Papers already IN the central listing
        # keep the hard rule: register + verify code -> central URL, or block.
        pending={e["slug"] for e in entries if e.get("in_discipline") and not e.get("in_central")}
        quarantined=sorted(pending)
        # Same code, central URL: until the next sync lands the central map,
        # the resolver fallback may still answer the discipline URL for these
        # (e.g. Dragonfly-OWRBTGSP30pa, 2026-12-21). Name the exact target
        # the next sync must register; never mint a second code for it.
        warnings=[e for e in errors if e.split(":",1)[0] in pending
                  or "cannot read discipline listing" in e]
        warnings += [f"{e['slug']}: quarantined for next sync; register existing "
                     f"Dragonfly-{e['code']} to https://d-fly.pages.dev/articles/{e['slug']}/"
                     for e in entries if e["slug"] in pending]
        errors=[e for e in errors if e not in warnings]
        entries=[e for e in entries if e["slug"] not in pending]
        if not entries:
            errors.append("sync-gate: no paper in central listing; refusing to commit an empty central")
        elif not errors:
            _,errors=register(root,entries)
    elif a.register and entries and not errors:
        _,errors=register(root,entries)
    if entries and (a.report or a.all or a.register):
        errors+=check_offline(root,entries)
    if not errors and a.github_map is not None and entries:
        repo=a.github_map or os.environ.get("GITHUB_REPOSITORY","")
        if "/" not in repo:
            errors=[f"github-map: repo {repo!r} unknown (pass OWNER/REPO or set GITHUB_REPOSITORY); cannot verify codes"]
        else:
            errors=check_github_map(entries,repo,retries=a.retries,delay=a.delay)
    if not errors and a.live and entries:
        errors=check_live(entries,retries=a.retries,delay=a.delay)
    report={"checked":[f"Dragonfly-{e['code']}" for e in entries],"errors":errors,
            "quarantined":quarantined,"warnings":warnings,
            "live":bool(a.live),"github_map":a.github_map is not None,
            "registered":bool(a.register or (a.sync_gate and a.all))}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if quarantined:
        print(f"SYNC-GATE QUARANTINE (next sync includes/registers them, commit of correct papers proceeds): {', '.join(quarantined)}",file=sys.stderr)
    if errors:
        print("CODE CHECK FAILED: do not announce these papers; fix registration/resolver first.",file=sys.stderr)
        return 1
    return 0
if __name__=="__main__": sys.exit(main())

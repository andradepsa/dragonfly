#!/usr/bin/env python3
"""Dragonfly automatic publishing (same inbox pattern as the question pages).
Reads article-inbox/*.json -> pre-test -> anti-repetition (registry AND the
same batch: duplicate slug, similar title, similar abstract - the same paper
with a different name does not pass) -> mints the Dragonfly code (append-only registry, codes are never reused) -> standard showcase page + professional
LaTeX + PDF compiled from it -> publishing test -> index + sitemap + feed +
OAI + statistics page + report. English only. Maximum 500 articles per batch (Paulo, 2026-12-20);
extras stay in the inbox for the next batch (deferred, never lost).
GitHub safety: one batch = one commit/push per repository; pushes are
spaced >=10 minutes (max 6/hour/repo, below the GitHub Pages soft limit)
by glm_bridge/workflow concurrency, never 50 separate pushes.
A rejected article leaves nothing behind: its generated folder is removed,
so a failed paper is never half-published. A malformed JSON rejects only
itself, never the whole batch.
Usage: python3 program/publish_batch.py [--test]  (--test writes to test/, mints nothing real)"""
import json,os,sys,shutil,pathlib,subprocess
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from common import R,CFG,PATTERN,norm,published_iso,published_long,mint_code
from pre_test_article import validate,fingerprint,normalize_fingerprint,sim,correction_report
from verify_publication import verify
from verify_code import register as _register_codes,check_offline as _check_codes
from generate_article import generate
_PUB=CFG.get('publishing',{})
MAX_PER_BATCH=int(_PUB.get('max_per_batch',500))
MAX_BATCH_BYTES=int(_PUB.get('max_batch_inbox_mb',100))*1024*1024
def _prepared(known):
    """Index known papers ONCE (slug/title-token/fingerprint-hash): a
    500-batch against a full discipline must not re-normalize every
    fingerprint for every comparison. Same thresholds, same verdicts."""
    idx={"slug":{},"tok":{},"fp":{},"rows":[]}
    for info in known: _index(idx,info)
    return idx
def _index(idx,info):
    i=len(idx["rows"]); toks=set(norm(info.get("title","")))
    fp=normalize_fingerprint(info.get("abstract_fingerprint",[]))
    idx["rows"].append((info,toks,fp)); idx["slug"].setdefault(info.get("slug"),[]).append(i)
    for t in toks: idx["tok"].setdefault(t,[]).append(i)
    for h in fp: idx["fp"].setdefault(h,[]).append(i)
def similarity_errors(a,known,exclude_slug=None):
    """known: _prepared() index (a plain list is prepared on the fly).
    exclude_slug: controlled republish of that same paper only."""
    if isinstance(known,list): known=_prepared(known)
    errors=[]; _STOP=set("the a an and or of to in for on with as by is are from at".split()); toks=set(norm(a.get("title","")))-_STOP; fp=normalize_fingerprint(fingerprint(a))
    cand=set(known["slug"].get(a.get("slug"),[]))
    for t in toks: cand.update(known["tok"].get(t,[]))
    for h in fp: cand.update(known["fp"].get(h,[]))
    for i in sorted(cand):
        info,t2,fp2=known["rows"][i]; t2=t2-_STOP
        if exclude_slug and info.get("slug")==exclude_slug: continue
        if a.get("slug")==info.get("slug"):
            errors.append(f"duplicate slug {a.get('slug')!r} (already published or in this batch as '{info.get('title')}'); use a different slug/topic or controlled republish with republish=true and the same code")
        _tov=len(toks&t2)/max(1,min(len(toks),len(t2))) if toks and t2 else 0
        _tov2=len(toks&t2)/max(1,len(toks|t2)) if toks and t2 else 0
        if toks and t2 and (_tov>=0.4 or _tov2>=0.4):
            errors.append(f"theme already published or too similar to published '{info.get('slug')}' title {info.get('title')!r} (title word overlap {_tov:.0%}/{_tov2:.0%}, must be under 40%; shared words: {sorted(toks&t2)}); choose an unpublished, strong theme: specific, with a real anchor in the discipline, not a generic mould, not a repeated series, do not rename a repeated paper")
        _as=sim(fp,fp2) if fp else 0
        if fp and _as>=0.5:
            errors.append(f"abstract too similar to published '{info.get('slug')}' (abstract similarity {_as:.2f}, must be under 0.50); choose an unpublished, strong theme, do not reword a repeated paper")
    _prefix = norm(a.get("title", ""))[:2]
    if len(_prefix) == 2 and not exclude_slug:
        _series = [info.get("slug") for info, t2, fp2 in known["rows"]
                   if norm(info.get("title", ""))[:2] == _prefix]
        if len(_series) >= 2:
            errors.append(f"repeated series theme: title starts with {' '.join(_prefix)!r} like {len(_series)} already published in this discipline {_series[:3]}; choose an unpublished, strong theme, specific with a real anchor in the discipline, not another item of the same series")
    return errors
def _write_json(path,obj,**kw):
    """Atomic: a crash mid-write never corrupts registry/articles/report."""
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,**kw),encoding="utf-8"); tmp.replace(path)
def main():
    test="--test" in sys.argv
    base=R/"test" if test else R
    reg_path=R/"identifier-registry.json"
    reg=json.loads(reg_path.read_text(encoding="utf-8")) if reg_path.exists() else {"next":1,"articles":{}}
    inbox=sorted((R/"article-inbox").glob("*.json"))
    selected=[]; deferred=[]; total_bytes=0
    for f in inbox:  # 500/batch + size cap: extras deferred, never lost
        size=f.stat().st_size
        if len(selected)<MAX_PER_BATCH and total_bytes+size<=MAX_BATCH_BYTES:
            selected.append(f); total_bytes+=size
        else: deferred.append(f.name)
    inbox=selected
    approved=[]; rejected=[]; approved_files=[]
    known=_prepared([] if test else list(reg["articles"].values()))  # --test writes to test/ and mints nothing: anti-repetition scopes to the test batch only, so the example stays testable even where already published for real
    for f in inbox:
        try:
            a=json.load(open(f,encoding="utf-8"))
        except Exception as ex:
            _where=f" at line {ex.lineno}, column {ex.colno}" if isinstance(ex,json.JSONDecodeError) else ""
            _reason=f"invalid JSON in {f.name}{_where}: {ex}; fix the JSON syntax exactly there (check quotes, commas, braces and HTML entities like &quot; - use plain \" inside strings), return the complete corrected JSON"
            rejected.append({"file":f.name,"reasons":[_reason],
              "correction_report":"=== DRAGONFLY CORRECTION REPORT - for the Muse that wrote the paper ===\n1. "+_reason+"\n=== END OF CORRECTION REPORT ==="}); continue
        try:
            errors=validate(a)
        except Exception as ex:
            errors=[f"pre-test crashed on this JSON ({type(ex).__name__}: {str(ex)[:200]}); check field types: slug/title/abstract/discipline/author/orcid/language/article_type as text, keywords/figures/tables/equations as lists, sections/references as lists of objects, declarations as object"]
        if isinstance(a,dict):
            _exp=CFG.get("discipline")
            if _exp and a.get("discipline")!=_exp:
                errors.append(f"wrong discipline for this repository: {_exp} only (got {a.get('discipline')})")
            elif not _exp and not test:
                errors.append("central repository does not publish papers: route the JSON to its discipline repository")
            _done=reg["articles"].get(a.get("slug")) if not test else None
            # Controlled republish (Paulo 2026-12-21): same slug + same code
            # only, through every gate, overwriting in place, never a
            # duplicate article and never a new code.
            _republish=a.get("republish") is True
            if _republish:
                if test: errors.append("republish=true rejected in --test mode: republish needs the real registry; submit without --test")
                elif not _done: errors.append(f"republish=true but slug {a.get('slug')!r} is not in this discipline registry; remove republish for a new paper or fix the slug to the published one")
                elif str(a.get("code") or "").removeprefix("Dragonfly-")!=_done.get("code"): errors.append(f"republish code mismatch for slug {a.get('slug')!r}: JSON code={a.get('code')!r}, registry code={_done.get('code')!r}; set code exactly to the registry code")
                elif a.get("discipline")!=_done.get("discipline"): errors.append(f"republish discipline mismatch for slug {a.get('slug')!r}: JSON discipline={a.get('discipline')!r}, registry discipline={_done.get('discipline')!r}; route to the {_done.get('discipline')} repository")
            if _done and not _republish and _done.get("title")==a.get("title") and not errors:
                # Crash after registry save, before inbox cleanup (or a
                # resubmission of the same paper): already published with
                # its Dragonfly code; drop the redundant inbox copy instead of
                # rejecting it in every future batch.
                f.unlink(missing_ok=True)
                rejected.append({"file":f.name,"reasons":[f"already published as Dragonfly-{_done.get('code')}; redundant inbox copy removed"]}); continue
            errors+=similarity_errors(a,known,exclude_slug=a.get("slug") if _republish and _done else None)
            for _fi,fig in enumerate(a.get("figures",[]) if isinstance(a.get("figures",[]),list) else [],1):
                if isinstance(fig,dict) and fig.get("file") and not (R/"article-inbox"/fig["file"]).exists() \
                   and not (base/"articles"/a.get("slug","")/fig["file"]).exists():
                    errors.append(f"figure {_fi} file {fig['file']!r} missing: upload that exact file into article-inbox/ next to the JSON, or remove the file field")
        if errors: rejected.append({"file":f.name,"reasons":errors,"correction_report":correction_report(a,errors)}); continue
        n=reg["next"]+(len(approved) if test else 0); cd=CFG.get("discipline_code","a")
        _republish=a.get("republish") is True and not test
        ids={"code":reg["articles"][a["slug"]]["code"] if _republish else mint_code({x.get("code") for x in reg["articles"].values()}|{x.get("code") for x in approved})}
        out_dir=base/"articles"/a["slug"]
        pre_existing=out_dir.exists() and a["slug"] in reg["articles"]
        _backup=None
        if pre_existing:  # republish safety: restore previous paper on any failure
            _backup=base/"articles"/(".republish-backup-"+a["slug"])
            if _backup.exists(): shutil.rmtree(_backup)
            shutil.copytree(out_dir,_backup)
        try:
            out_dir.mkdir(parents=True,exist_ok=True)
            for fig in a.get("figures",[]) if isinstance(a.get("figures",[]),list) else []:
                if isinstance(fig,dict) and fig.get("file") and (R/"article-inbox"/fig["file"]).exists():
                    shutil.copy(R/"article-inbox"/fig["file"],out_dir/fig["file"])
            generate(a,ids,base=base)
            errors=verify(a,ids,base)
        except Exception as ex:
            errors=[f"generation/LaTeX compilation failed ({type(ex).__name__}): {str(ex)[:500]}; fix the JSON content named above (common causes: unescaped & % $ # _ in text, broken equation LaTeX, missing figure file) and resubmit the complete JSON"]
        if errors:
            if _backup and _backup.exists():
                if out_dir.exists(): shutil.rmtree(out_dir)
                _backup.replace(out_dir)  # previous published paper restored intact
            elif not pre_existing and out_dir.exists():
                shutil.rmtree(out_dir)  # rejected paper leaves nothing published
            rejected.append({"file":f.name,"reasons":errors,"correction_report":correction_report(a,errors)}); continue
        if _backup and _backup.exists(): shutil.rmtree(_backup)
        entry={"slug":a["slug"],"title":a["title"],"discipline":a["discipline"],"bncc":a.get("bncc",""),
               "article_type":a.get("article_type",""),"author":a["author"],"orcid":a["orcid"],
               "published_at":published_iso(a),"published_long":published_long(a),
               "abstract":a.get("abstract",""),"keywords":a.get("keywords",[]),
               "abstract_fingerprint":fingerprint(a),**ids}
        _appr={k:v for k,v in entry.items() if k!="abstract_fingerprint"}
        if _republish: _appr["republished"]=True
        approved.append(_appr)
        if not _republish: _index(known,entry)  # anti-repetition also inside this batch
        if not test:
            reg["articles"][a["slug"]]=entry
            if not _republish: reg["next"]=n+1  # republish consumes no new code/number
            approved_files.append(f)
    if not test:
        # Machine-only files: compact JSON (slim at 10k/1M scale).
        _write_json(reg_path,reg,separators=(",",":"))
        _write_json(R/"articles.json",
            [{k:v for k,v in x.items() if k!="abstract_fingerprint"} for x in reg["articles"].values()],
            separators=(",",":"))
        # Slim, but only AFTER the registry is safely saved (v38 re-audit):
        # deleting the inbox JSON mid-batch meant a crash lost the paper,
        # orphaned its folder and reused its code. Now a crash before this
        # point leaves the JSON in the inbox and the rerun is idempotent.
        for f in approved_files: f.unlink(missing_ok=True)
        # Total automation: one approved JSON updates the whole site by
        # itself (home, articles list, sitemap, feed, OAI, statistics page).
        _show=subprocess.run([sys.executable,str(PATTERN/"program/generate_showcase.py")],cwd=R,capture_output=True,text=True,check=False,env={**os.environ,"DRAGONFLY_ROOT":str(R)})
        _show_err="" if _show.returncode==0 else (_show.stderr or _show.stdout or "showcase failed")[-500:]
        # Code gate (Paulo 2026-12-21): register + verify every approved
        # paper's Dragonfly code -> URL offline, before commit. A paper
        # whose code is not registered/resolving never ships (the
        # Dragonfly-uUU2K3lZFqxI failure). Live resolution is re-tested
        # after push by the workflow (verify_code.py --live).
        _code_err=""
        if approved and not _show_err:
            _base="https://andradepsa.github.io/fly"  # o codigo registra sempre a pagina central do artigo, nunca a da disciplina (GitHub)
            _entries=[{"slug":x["slug"],"code":x["code"],"title":x.get("title",""),
                       "discipline":x.get("discipline",""),"url":f"{_base}/articles/{x['slug']}/"} for x in approved]
            _,_errs=_register_codes(R,_entries)
            _errs=_errs or _check_codes(R,_entries)
            _code_err="; ".join(_errs)
    else: _show_err=""; _code_err=""
    report={"approved":approved,"rejected":rejected,"deferred":deferred,"test":test,"max_per_batch":MAX_PER_BATCH,"batch_inbox_bytes":total_bytes,"github_safety":"one commit/push per batch; >=10 min between pushes; max 6 pushes/hour/repository","showcase_error":_show_err,"code_error":_code_err,"code_check":[f"Dragonfly-{x['code']}" for x in approved] if not test else []}
    (base/"latest-report.json").parent.mkdir(parents=True,exist_ok=True)
    _write_json(base/"latest-report.json",report,indent=2)
    
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if _code_err:
        raise SystemExit(f"Dragonfly code registration/verification failed, nothing committed: {_code_err}")
    if _show_err:
        # Fail closed (triple check v42): a showcase failure used to live
        # only in latest-report.json with exit 0, so Actions stayed green
        # and committed a stale listing. Nonzero stops the commit step;
        # the inbox JSON is still in the repo, so a rerun loses nothing
        # and no code is consumed in the pushed history.
        raise SystemExit(f"showcase generation failed, nothing committed: {_show_err}")
    if not test:
        # Automatic cleanup (Paulo 2026-12-22): after latest-report.json with the exact error is saved, delete only JSON confirmed rejected in this report; approved, deferred and unprocessed papers stay.
        _approved_names={f.name for f in approved_files}
        _deleted_rejected=0
        for _item in rejected:
            _name=_item.get("file","")
            if _name.endswith(".json") and _name not in _approved_names:
                _path=R/"article-inbox"/_name
                if _path.exists(): _path.unlink(); _deleted_rejected+=1
        print(f"Rejected inbox JSON deleted automatically: {_deleted_rejected}")
if __name__=="__main__": main()

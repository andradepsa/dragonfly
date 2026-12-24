#!/usr/bin/env python3
"""Melhorias da fila Dragonfly (2026-12-24, andradepsageral2@gmail.com).
Sem alterar padrao do paper nem o programa de publicacao. So leitura e
limpeza da fila local da IA. Uso:
  queue_guard.py similar "Titulo" [--discipline Game]
  queue_guard.py dedupe fila.json [--write]
  queue_guard.py rejected
  queue_guard.py sync-check codigo1 codigo2 ...
  queue_guard.py cleanup fila.json [--write]
"""
import argparse, difflib, json, re, sys, unicodedata, urllib.request
RAW="https://raw.githubusercontent.com/andradepsa/"
DISC=["mathematics","portuguese","english","chemistry","physics","history","geography","biology","philosophy","sociology","literature","general-knowledge","computer-science","game"]
def norm(t):
    t=unicodedata.normalize("NFKD",str(t or "")).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]"," ",t).split()
def similar(a,b):
    wa,wb=set(norm(a)),set(norm(b))
    if not wa or not wb: return 0.0
    jac=len(wa&wb)/len(wa|wb)
    return max(jac,difflib.SequenceMatcher(None," ".join(norm(a))," ".join(norm(b))).ratio())
def fetch(url):
    with urllib.request.urlopen(url,timeout=30) as r: return json.load(r)
def titles(fetch_fn=fetch):
    idx=fetch_fn(RAW+"dragonfly/main/articles-index.json"); out=[]
    for sh in idx.get("shards",[]):
        try: data=fetch_fn(RAW+"dragonfly/main/"+sh)
        except Exception: continue
        items=data if isinstance(data,list) else data.get("articles",[])
        out += [(i.get("title",""),i.get("slug","")) for i in items if isinstance(i,dict)]
    return out
def check_similar(title,known=None,limit=0.80):
    hits=[{"title":t,"slug":s,"score":round(similar(title,t),3)} for t,s in (known if known is not None else titles())]
    hits=[h for h in hits if h["score"]>=limit]
    return {"title":title,"similar":sorted(hits,key=lambda h:-h["score"])[:5],"blocked":bool(hits)}
def dedupe(items):
    seen,kept,removed=set(),[],[]
    for it in items:
        key=(it.get("slug") or " ".join(norm(it.get("title"))))
        if key in seen: removed.append(it.get("slug") or it.get("title"))
        else: seen.add(key); kept.append(it)
    return kept,{"kept":len(kept),"removed_duplicates":removed,
                 "confirmation":[{"slug":i.get("slug"),"status":i.get("status","queued")} for i in kept]}
def rejected(fetch_fn=fetch):
    out={}
    for d in DISC:
        try: rep=fetch_fn(RAW+f"dragonfly-{d}/main/latest-report.json")
        except Exception as e: out[d]={"error":str(e)[:80]}; continue
        rej=rep.get("rejected") or []
        out[d]={"rejected":len(rej),"approved":len(rep.get("approved") or []),
                "items":[{"file":r.get("file") or r.get("slug"),"reason":str((r.get("reasons") or [r.get("reason") or ""])[0])[:160]} if isinstance(r,dict) else {"file":str(r)} for r in rej]}
    return out
def sync_check(codes,maps=None):
    if maps is None:
        maps={}
        for n in ("resolve-map.json","resolver-map.json"):
            try: maps.update(fetch(RAW+"dragonfly/main/"+n))
            except Exception: pass
    res=[]
    for c in codes:
        bare=c.replace("Dragonfly-",""); hit=maps.get(bare) or maps.get(c)
        res.append({"code":"Dragonfly-"+bare,"synced":bool(hit),"url":(hit or {}).get("url") if isinstance(hit,dict) else hit})
    return {"all_synced":all(r["synced"] for r in res),"items":res,
            "note":"so fechar o lote com all_synced true"}
def cleanup(items):
    released=[i for i in items if i.get("status")=="released"]
    published=[i for i in items if i.get("status")=="published"]
    kept=[i for i in items if i.get("status") not in ("released","published")]
    return kept,{"released":len(released),"published":len(published),
                 "removed_from_local_queue":len(released)+len(published),"kept_pending":len(kept)}
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("similar"); a.add_argument("title")
    for n in ("dedupe","cleanup"):
        x=s.add_parser(n); x.add_argument("file"); x.add_argument("--write",action="store_true")
    s.add_parser("rejected")
    y=s.add_parser("sync-check"); y.add_argument("codes",nargs="+")
    args=p.parse_args()
    if args.cmd=="similar": out=check_similar(args.title)
    elif args.cmd=="rejected": out=rejected()
    elif args.cmd=="sync-check": out=sync_check(args.codes)
    else:
        items=json.load(open(args.file)); items=items if isinstance(items,list) else items.get("queue",[])
        kept,out=(dedupe(items) if args.cmd=="dedupe" else cleanup(items))
        out["written"]=False
        if args.write:
            json.dump(kept,open(args.file,"w"),ensure_ascii=False,indent=1); out["written"]=True
    print(json.dumps(out,ensure_ascii=False,indent=1)); return 0
if __name__=="__main__": sys.exit(main())

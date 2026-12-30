#!/usr/bin/env python3
"""Virada generica 1GB para todas pastas/projetos (Paulo 2026-12-30).
Central+14 disciplinas: volume_flip.py/volumes.json (nao duplicar).
Resolvedor: sync-data proprio. Demais: este programa.
Regra: >=95% cria/prepara proxima pasta -2,-3...; >=1GB vira active no
registro volumes-all.json; antiga continua chamada, nada apaga/move.
Sem token: so mede (dry-run). --apply exige DRAGONFLY_VOLUME_TOKEN/GH_TOKEN.
"""
import base64,json,os,pathlib,sys,urllib.request,urllib.error
ROOT=pathlib.Path(__file__).resolve().parent.parent
REG=ROOT/"volumes-all.json"; LIMIT=1_000_000_000; PREPARE=950_000_000; OWNER="andradepsa"
def next_name(name):
    tail=name.rsplit("-",1)[-1]
    if tail.isdigit() and len(tail)<=2: return name.rsplit("-",1)[0]+f"-{int(tail)+1}"
    return name+"-2"
def decide(entry,size):
    if size>=LIMIT: return "virar"
    if size>=PREPARE: return "preparar"
    return "ok"
def flip_registry(reg,sizes):
    flips=[];prepare=[]
    for proj,folders in reg["projects"].items():
        for e in folders:
            if e.get("delegado"): continue
            size=sizes.get(e["active"])
            if size is None: continue
            a=decide(e,size)
            if a=="preparar": prepare.append(e["next"])
            if a=="virar":
                old=e["active"]; e["active"]=e["next"]
                if e["active"] not in e["volumes"]: e["volumes"].append(e["active"])
                e["next"]=next_name(e["active"]); flips.append((old,e["active"])); prepare.append(e["next"])
    return flips,sorted(set(prepare))
def api(method,path,body=None):
    tok=os.environ.get("DRAGONFLY_VOLUME_TOKEN") or os.environ.get("GH_TOKEN") or ""
    req=urllib.request.Request("https://api.github.com"+path,method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"authorization":f"Bearer {tok}","accept":"application/vnd.github+json","user-agent":"volume-flip-all"})
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return r.status,json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e: return e.code,{}
def sizes():
    out={};page=1
    while page<=3:
        st,data=api("GET",f"/users/{OWNER}/repos?per_page=100&page={page}")
        if st!=200: raise SystemExit(f"GitHub API {st}")
        for x in data: out[x["name"]]=x["size"]*1024
        if len(data)<100: break
        page+=1
    return out
def ensure_repo(name):
    st,_=api("GET",f"/repos/{OWNER}/{name}")
    if st==200: return "existe"
    st,_=api("POST","/user/repos",{"name":name,"private":False,"auto_init":True,
        "description":"Volume seguinte (virada 1GB) - antiga continua chamada"})
    return f"criada {st}" if st in (200,201) else f"ERRO criar {st}"
def test():
    reg={"projects":{"X":[{"active":"a","next":"a-2","volumes":["a"]},
                           {"active":"b","next":"b-2","volumes":["b"]},
                           {"active":"c","next":"c-2","volumes":["c"],"delegado":"volume_flip.py"}]}}
    flips,prep=flip_registry(reg,{"a":LIMIT,"b":PREPARE,"c":LIMIT*2})
    assert flips==[("a","a-2")] and prep==["a-3","b-2"],(flips,prep)
    assert reg["projects"]["X"][0]["volumes"]==["a","a-2"]
    print("TESTE SECO OK virada/prepara/delegado sem duplicar")
def main():
    if "--test" in sys.argv: test(); return
    reg=json.loads(REG.read_text()); sz=sizes()
    for proj,folders in reg["projects"].items():
        for e in folders:
            s=sz.get(e["active"]); print(proj,e["active"],s,decide(e,s) if s is not None else "desconhecido",e.get("delegado",""))
    flips,prep=flip_registry(reg,sz)
    print("viradas",flips,"preparar",prep)
    if "--apply" in sys.argv:
        if not (os.environ.get("DRAGONFLY_VOLUME_TOKEN") or os.environ.get("GH_TOKEN")):
            raise SystemExit("sem token: nada criado/virado")
        for name in prep: print(name,ensure_repo(name))
        REG.write_text(json.dumps(reg,ensure_ascii=False,indent=2)+"\n")
        st,cur=api("GET",f"/repos/{OWNER}/dragonfly/contents/volumes-all.json")
        if st==200:
            body={"message":"volume 1GB todas pastas: virada registrada","content":base64.b64encode(REG.read_bytes()).decode(),"sha":cur["sha"]}
            print("registro API",api("PUT",f"/repos/{OWNER}/dragonfly/contents/volumes-all.json",body)[0])
if __name__=="__main__": main()

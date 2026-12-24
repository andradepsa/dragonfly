#!/usr/bin/env python3
"""Dragonfly direto no GitHub (2026-12-24, andradepsageral2@gmail.com).
Cadastro de codigo e envio de paper sem depender de d-fly.pages.dev.
Leitura: arquivos prontos no GitHub (raw). Escrita: gh ja logado na maquina
da IA (nenhuma chave no codigo nem na pagina). Padrao: teste seco, nada grava.
Uso:
  github_direct.py resolve Dragonfly-XXXXXXXXXXXX
  github_direct.py register https://exemplo.org/paper [--write]
  github_direct.py submit artigo.json [--write]
"""
import argparse, base64, hashlib, json, re, secrets, subprocess, sys, urllib.request
RAW="https://raw.githubusercontent.com/andradepsa/dragonfly/main/"
DISC={"Mathematics":"mathematics","Portuguese":"portuguese","English":"english","Chemistry":"chemistry","Physics":"physics","History":"history","Geography":"geography","Biology":"biology","Philosophy":"philosophy","Sociology":"sociology","Literature":"literature","General Knowledge":"general-knowledge","Computer Science":"computer-science","Game":"game"}
ALPH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
def fetch_json(name):
    with urllib.request.urlopen(RAW+name,timeout=30) as r: return json.load(r)
def load_maps(fetch=fetch_json):
    m={}
    for name in ("resolve-map.json","resolver-map.json","data/registered-urls.json"):
        try: data=fetch(name)
        except Exception: continue
        for k,v in data.items():
            code=k.replace("Dragonfly-","")
            if isinstance(v,str): v={"code":code,"url":v,"title":v}
            if code not in m: m[code]=v
    return m
def bare(c): return re.sub(r"^dragonfly-","",str(c).strip(),flags=re.I)
def resolve(code,maps=None):
    c=bare(code)
    if not re.fullmatch(r"[A-Za-z0-9]{10}([A-Za-z0-9]{2})?",c): raise ValueError("codigo invalido")
    hit=(maps if maps is not None else load_maps()).get(c)
    return {"code":"Dragonfly-"+c,"found":bool(hit),"url":(hit or {}).get("url"),"title":(hit or {}).get("title")}
def normalize_url(u):
    u=str(u).strip()
    if not re.fullmatch(r"https://[^\s/@]+(\.[^\s/@]+)+(/[^\s]*)?",u): raise ValueError("so URL https publica, sem credencial")
    return u.split("#")[0]
def mint(maps):
    while True:
        c="".join(secrets.choice(ALPH) for _ in range(12))
        if c not in maps: return c
def register(url,maps=None,write=False,writer=None):
    url=normalize_url(url); maps=load_maps() if maps is None else maps
    for code,hit in maps.items():
        if isinstance(hit,dict) and hit.get("url")==url:
            return {"code":"Dragonfly-"+code,"url":url,"existing":True,"written":False}
    code=mint(maps)
    out={"code":"Dragonfly-"+code,"url":url,"existing":False,"written":False,
         "resolver":"https://andradepsa.github.io/fly/resolver.html"}
    if write:
        (writer or gh_write_registry)(code,url); out["written"]=True
    else:
        out["dry_run"]=True; out["note"]="teste seco: nada gravado; use --write para gravar no GitHub"
    return out
def gh(*args,inp=None):
    r=subprocess.run(["gh",*args],input=inp,capture_output=True,text=True,timeout=120)
    if r.returncode: raise RuntimeError("gh falhou: "+(r.stderr or r.stdout)[:300])
    return r.stdout
def gh_write_registry(code,url):
    # Grava em data/registered-urls.json no repo central, via API do GitHub.
    path="data/registered-urls.json"; sha=None; cur={}
    try:
        j=json.loads(gh("api",f"repos/andradepsa/dragonfly/contents/{path}"))
        sha=j["sha"]; cur=json.loads(base64.b64decode(j["content"]))
    except Exception: pass
    if code in cur and cur[code].get("url")!=url: raise RuntimeError("colisao de codigo, nao gravado")
    cur[code]={"code":code,"url":url,"title":url,"discipline":"Registered URL"}
    body={"message":f"register Dragonfly-{code} direto no GitHub (andradepsageral2@gmail.com)",
          "content":base64.b64encode((json.dumps(cur,ensure_ascii=False,indent=1)+"\n").encode()).decode()}
    if sha: body["sha"]=sha
    gh("api","-X","PUT",f"repos/andradepsa/dragonfly/contents/{path}","--input","-",inp=json.dumps(body))
def validate_article(a):
    e=[]
    if a.get("discipline") not in DISC: e.append("discipline invalida")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*",a.get("slug") or ""): e.append("slug invalido")
    if not a.get("title"): e.append("title obrigatorio")
    if len(a.get("sections") or [])!=5: e.append("sections: exatamente 5")
    if e: raise ValueError("; ".join(e))
    return f"andradepsa/dragonfly-{DISC[a['discipline']]}/article-inbox/{a['slug']}.json"
def submit(article,write=False,writer=None):
    dest=validate_article(article)
    out={"destination":dest,"written":False}
    if not write:
        out["dry_run"]=True; out["note"]="teste seco: nada gravado; use --write para gravar no GitHub"; return out
    (writer or gh_write_article)(article,dest); out["written"]=True; return out
def gh_write_article(a,dest):
    repo,path=dest.split("/",1)[0]+"/"+dest.split("/")[1],"/".join(dest.split("/")[2:])
    # dest = andradepsa/<repo>/article-inbox/<slug>.json
    parts=dest.split("/"); repo=parts[0]+"/"+parts[1]; path="/".join(parts[2:])
    try:
        gh("api",f"repos/{repo}/contents/{path}"); raise RuntimeError("ja existe na fila, nao duplicado")
    except RuntimeError as ex:
        if "ja existe" in str(ex): raise
    body={"message":f"article-inbox: {a['slug']} direto no GitHub (andradepsageral2@gmail.com)",
          "content":base64.b64encode((json.dumps(a,ensure_ascii=False,indent=2)+"\n").encode()).decode()}
    gh("api","-X","PUT",f"repos/{repo}/contents/{path}","--input","-",inp=json.dumps(body))
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True)
    s.add_parser("resolve").add_argument("code")
    r=s.add_parser("register"); r.add_argument("url"); r.add_argument("--write",action="store_true")
    u=s.add_parser("submit"); u.add_argument("file"); u.add_argument("--write",action="store_true")
    a=p.parse_args()
    try:
        if a.cmd=="resolve": out=resolve(a.code)
        elif a.cmd=="register": out=register(a.url,write=a.write)
        else: out=submit(json.load(open(a.file)),write=a.write)
    except Exception as ex:
        print(json.dumps({"ok":False,"error":str(ex)},ensure_ascii=False)); return 1
    print(json.dumps({"ok":True,**out},ensure_ascii=False)); return 0
if __name__=="__main__": sys.exit(main())

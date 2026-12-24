import sys; import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from github_direct import resolve,register,submit,validate_article
maps={"SzPM65PEGhQE":{"code":"SzPM65PEGhQE","url":"https://exemplo.org/paper","title":"Paper"}}
assert resolve("Dragonfly-SzPM65PEGhQE",maps)["found"]
assert not resolve("Dragonfly-AAAAAAAAAAAA",maps)["found"]
r=register("https://exemplo.org/paper",maps); assert r["existing"] and r["code"].endswith("SzPM65PEGhQE")
r=register("https://exemplo.org/novo",maps); assert not r["existing"] and r["dry_run"] and len(r["code"])==22
wrote=[]
r=register("https://exemplo.org/novo2",maps,write=True,writer=lambda c,u: wrote.append((c,u)))
assert r["written"] and wrote
try: register("http://exemplo.org/x",maps); assert False
except ValueError: pass
art={"discipline":"Game","slug":"teste-direto-github","title":"Teste","sections":[{}]*5}
s=submit(art); assert s["dry_run"] and "dragonfly-game/article-inbox" in s["destination"]
wrote2=[]; s=submit(art,write=True,writer=lambda a,d: wrote2.append(d)); assert s["written"] and wrote2
try: submit({"discipline":"X","slug":"a","title":"t","sections":[]}); assert False
except ValueError: pass
print("TESTES LOCAIS: 9/9 OK")

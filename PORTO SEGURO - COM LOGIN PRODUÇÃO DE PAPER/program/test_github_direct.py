import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from github_direct import (resolve, register, submit, validate_article,
                           get_token, redact, auth_check, token_write_article)

maps = {"SzPM65PEGhQE": {"code": "SzPM65PEGhQE",
                         "url": "https://exemplo.org/paper", "title": "Paper"}}
assert resolve("Dragonfly-SzPM65PEGhQE", maps)["found"]
assert not resolve("Dragonfly-AAAAAAAAAAAA", maps)["found"]
r = register("https://exemplo.org/paper", maps)
assert r["existing"] and r["code"].endswith("SzPM65PEGhQE")
r = register("https://exemplo.org/novo", maps)
assert not r["existing"] and r["dry_run"] and len(r["code"]) == 22
wrote = []
r = register("https://exemplo.org/novo2", maps, write=True,
             writer=lambda c, u: wrote.append((c, u)))
assert r["written"] and wrote
try:
    register("http://exemplo.org/x", maps); assert False
except ValueError:
    pass
art = {"discipline": "Game", "slug": "teste-direto-github",
       "title": "Teste", "sections": [{}] * 5}
s = submit(art)
assert s["dry_run"] and "dragonfly-game/article-inbox" in s["destination"]
wrote2 = []
s = submit(art, write=True, writer=lambda a, d: wrote2.append(d))
assert s["written"] and wrote2
try:
    submit({"discipline": "X", "slug": "a", "title": "t", "sections": []})
    assert False
except ValueError:
    pass

# Token escondido: origem cofre, valor nunca sai em texto
fake = "ghp_" + "A" * 36
tok, origem = get_token(env={"DRAGONFLY_GITHUB_TOKEN": fake})
assert tok == fake and "cofre" in origem
assert fake not in redact("erro com " + fake, fake)
assert fake not in redact("erro " + fake)
tok2, _ = get_token(env={}, runner=lambda: type("R", (), {
    "returncode": 0, "stdout": fake + "\n"})())
assert tok2 == fake
tok3, _ = get_token(env={}, runner=lambda: type("R", (), {
    "returncode": 1, "stdout": ""})())
assert tok3 is None

# auth-check com API falsa: mostra login, nunca token
class Resp:
    status = 200
    def __init__(self, data): self.data = data
    def read(self): return json.dumps(self.data).encode()
    def __enter__(self): return self
    def __exit__(self, *a): return False

seen = {}
def fake_open(req, timeout=0):
    seen["auth"] = req.headers.get("Authorization", "")
    return Resp({"login": "andradepsa"})
out = auth_check(token=fake, origin="teste", opener=fake_open)
assert out["login"] == "andradepsa" and out["token_mostrado"] is False
assert seen["auth"] == "Bearer " + fake
assert fake not in json.dumps(out)

# Envio com token: GET 404 depois PUT, sem gh, sem login
import urllib.error
calls = []
def fake_open2(req, timeout=0):
    calls.append(req.method)
    if req.method == "GET":
        raise urllib.error.HTTPError(req.full_url, 404, "nf", {},
                                     io.BytesIO(b'{"message":"Not Found"}'))
    return Resp({"content": {"sha": "abc"}, "commit": {"sha": "def"}})
res = token_write_article(art, validate_article(art), token=fake,
                          opener=fake_open2)
assert calls == ["GET", "GET", "PUT"] and res["commit"] == "def"
print("TESTES LOCAIS: 15/15 OK")

#!/usr/bin/env python3
"""Teste/auditoria da fila instalada, fora de producao (2026-12-24)."""
import gzip, http.client, io, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fila_instalada as F

def paper(i, disc):
    txt = " ".join(["research evidence method result analysis"] * 220)
    return {"slug": f"teste-fila-valido-{i:05d}", "discipline": disc,
      "title": "A Valid Test Paper About Research Methods And Evidence",
      "article_type": "review", "language": "en",
      "author": F.AUTHOR, "orcid": F.ORCID,
      "published_at": "2026-12-24T21:49:00Z",
      "abstract": " ".join(["objective method result conclusion evidence"] * 32),
      "keywords": ["research", "evidence", "method"],
      "sections": [{"title": t, "text": txt} for t in F.SECTION_TITLES],
      "declarations": {k: "none" for k in ("ethics","funding","conflict_of_interest",
        "data_availability","author_contributions","license")},
      "references": [{"authors":"A, B.","year":2024,"title":"Real Title",
        "source":"Journal","doi":"10.1000/test"}] * 5}

class Resp(io.BytesIO):
    status = 200
    def __enter__(self): return self
    def __exit__(self, *a): pass

with tempfile.TemporaryDirectory() as td:
    home = f"{td}/dados"
    items = [paper(i, F.DISCIPLINES[i % 14]) for i in range(140)]
    assert not F.validate_article(items[0])
    # Method vale como Approach (padrao real research/case-study/game-design),
    # sem renomear o paper guardado. Correcao 2026-12-24.
    mp = paper(999, "game"); mp["article_type"] = "game-design"
    mp["sections"][2]["title"] = "Method"
    assert not F.validate_article(mp), F.validate_article(mp)
    rp = paper(998, "mathematics"); rp["article_type"] = "research"
    rp["sections"][2]["title"] = "Method"
    rp["sections"][3]["title"] = "Results and Discussion"
    assert not F.validate_article(rp), F.validate_article(rp)
    rel = F.to_relay_format(mp)
    assert [x["title"] for x in rel["sections"]] == [x["title"] for x in mp["sections"]]
    bad_t = paper(997, "english"); bad_t["sections"][2]["title"] = "Whatever"
    assert F.validate_article(bad_t)
    r = F.enqueue(home, items); assert r["added"] == 140 and not r["invalid"], r
    r = F.enqueue(home, items[:10]); assert r["duplicates"] == 10, r
    bad = dict(items[0]); bad["slug"] = "teste-invalido-0001"; bad["abstract"] = "curto"
    r = F.enqueue(home, [bad]); assert r["added"] == 0 and r["invalid"], r
    r = F.send_window(home, write=False, now=1000.0)
    assert r["would_release"] == 40 and r["relay_calls"] == 0, r
    calls = []
    def opener(req, timeout=0):
        raw = gzip.decompress(req.data) if req.headers.get("Content-encoding") == "gzip" else req.data
        calls.append(json.loads(raw))
        arts = calls[-1]["articles"]
        assert arts[0]["author"]["name"] == F.AUTHOR
        assert arts[0]["sections"][3]["title"] == "Development and Discussion"
        assert "body" in arts[0]["sections"][0]
        return Resp(json.dumps({"ok": True, "delivered":
            [{"slug": a["slug"]} for a in arts], "failed": []}).encode())
    r = F.send_window(home, write=True, opener=opener, now=1000.0)
    assert r["released"] == 40 and len(calls) == 1, r
    assert F.status(home)["sent"] == 40
    r = F.send_window(home, write=True, opener=opener, now=1060.0)
    assert r["released"] == 0 and r["wait_seconds"] == 240.0, r
    assert F.MAX_WAITING_INSTALLED == 20000 and F.LIMIT_PER_WINDOW == 40
    # IncompleteRead na resposta: tenta de novo o mesmo lote e entrega.
    tries = []
    def flaky(req, timeout=0):
        tries.append(1)
        if len(tries) == 1:
            raise http.client.IncompleteRead(b"parcial")
        raw = gzip.decompress(req.data) if req.headers.get("Content-encoding") == "gzip" else req.data
        arts = json.loads(raw)["articles"]
        return Resp(json.dumps({"ok": True, "delivered":
            [{"slug": a["slug"]} for a in arts], "failed": []}).encode())
    code, out = F.relay_post(home, items[:2], opener=flaky, sleep=lambda x: None)
    assert code == 200 and len(tries) == 2 and len(out["delivered"]) == 2, (code, out)
print("OK fila: valido entra, invalido barrado local, seco 40, lote 1 chamada formato relay, trava 240s, teto 20000")

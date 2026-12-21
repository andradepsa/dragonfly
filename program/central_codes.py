#!/usr/bin/env python3
"""Sentinela dos codigos das atividades da Central de Estudos.

Pega a URL de cada atividade no sitemap, gera o codigo deterministico
(mesma URL = mesmo codigo, sem trocar codigo existente), cadastra nos
mapas que o resolvedor ja le (resolver-map.json + resolve-map.json) sem
apagar nenhum registro existente. Idempotente: rodar de novo nao muda nada.
So atividades: slug trilha-* (nao trilhas*) ou *-no-enem.
Uso: python3 program/central_codes.py [--limit N] [--check]
"""
import hashlib, json, re, sys, urllib.request
from pathlib import Path

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
BASE = "https://www.matematico10.com.br/projetos/B/"
SITEMAP = "https://www.matematico10.com.br/sitemap.xml"
ROOT = Path(__file__).resolve().parent.parent

def codigo(url):
    n = int.from_bytes(hashlib.sha256(url.encode()).digest()[:8], "big"); s = ""
    for _ in range(12):
        s = A[n % 62] + s; n //= 62
    return "Dragonfly-" + s

def eh_atividade(slug):
    return (slug.startswith("trilha-") or slug.endswith("-no-enem")) and "/" not in slug

def atividades():
    req = urllib.request.Request(SITEMAP, headers={"User-Agent": "Mozilla/5.0"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    urls = sorted(set(re.findall(r"<loc>(" + re.escape(BASE) + r"[^<]+)</loc>", xml)))
    return [u for u in urls if eh_atividade(u[len(BASE):].strip("/"))]

def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
    check = "--check" in sys.argv
    urls = atividades()
    if limit: urls = urls[:limit]
    rmap = json.loads((ROOT / "resolver-map.json").read_text())
    amap = json.loads((ROOT / "resolve-map.json").read_text())
    antes = (len(rmap), len(amap)); novos = ja = 0; colisoes = []
    for u in urls:
        cod = codigo(u); k = cod[10:]
        if k in rmap and rmap[k] != u:
            colisoes.append((cod, rmap[k], u)); continue
        if k in rmap: ja += 1; continue
        rmap[k] = u
        amap[k] = {"code": k, "title": u.rstrip("/").split("/")[-1].replace("-", " "),
                   "discipline": "Central de Estudos", "url": u}
        novos += 1
    assert not colisoes, colisoes[:3]
    print(f"atividades={len(urls)} novos={novos} ja_registrados={ja} colisoes=0 "
          f"mapas {antes[0]}/{antes[1]} -> {len(rmap)}/{len(amap)}")
    if check:
        print("check: nada gravado"); return
    (ROOT / "resolver-map.json").write_text(json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
    (ROOT / "resolve-map.json").write_text(json.dumps(amap, ensure_ascii=False, separators=(",", ":")))

if __name__ == "__main__":
    main()

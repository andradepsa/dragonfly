#!/usr/bin/env python3
"""Sentinela dos codigos: Central de Estudos + papers Dragonfly.

Um programa so, rodando a cada 5 minutos (Paulo 2026-12-21):
1) Atividades da Central: pega a URL de cada atividade no sitemap, gera o
   codigo deterministico (mesma URL = mesmo codigo) e cadastra nos mapas
   que o resolvedor ja le (resolver-map.json + resolve-map.json).
2) Papers: le o JSON de cada paper em data/<slug>.json (a pagina unica do
   Pages e montada desse JSON), confere o identificador que esta no JSON:
   se falta cadastro, cadastra apontando para a pagina central do paper;
   se o codigo estiver cadastrado para outro endereco, aponta o erro e
   NAO mexe no cadastro (registro e precioso, nunca apagar nem mover).
Sem apagar nenhum registro existente. Idempotente: rodar de novo nao muda
nada. So atividades: slug trilha-* (nao trilhas*) ou *-no-enem.
Uso: python3 program/central_codes.py [--limit N] [--check]
"""
import hashlib, json, re, sys, urllib.request
from pathlib import Path

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
BASE = "https://www.matematico10.com.br/projetos/B/"
SITEMAP = "https://www.matematico10.com.br/sitemap.xml"
CENTRAL = "https://andradepsa.github.io/fly/articles/"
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

def papers():
    """(codigo, url_central, titulo, disciplina) de cada JSON em data/."""
    out = []
    for f in sorted((ROOT / "data").glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        cod = str(d.get("code") or d.get("identifier") or "")
        slug = str(d.get("slug") or f.stem)
        if not re.fullmatch(r"Dragonfly-[A-Za-z0-9]{12}", cod):
            out.append((cod, CENTRAL + slug + "/", d.get("title") or slug,
                        d.get("discipline") or ""))
            continue
        out.append((cod, CENTRAL + slug + "/", d.get("title") or slug,
                    d.get("discipline") or ""))
    return out

def cadastrar(rmap, amap, cod, url, titulo, disciplina, erros):
    """Cadastra se falta; se ja esta certo, nao mexe; se esta errado, erro."""
    k = cod[10:] if cod.startswith("Dragonfly-") else cod
    if not re.fullmatch(r"[A-Za-z0-9]{12}", k):
        erros.append(f"identificador malformado no JSON: {cod!r} ({url})")
        return "erro"
    if k in rmap and rmap[k] != url:
        erros.append(f"{cod} cadastrado para {rmap[k]}, mas o certo e {url}")
        return "erro"
    if k in rmap and k in amap:
        return "ja"
    rmap[k] = url
    amap.setdefault(k, {"code": k, "title": titulo,
                        "discipline": disciplina, "url": url})
    return "novo"

def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
    check = "--check" in sys.argv
    urls = atividades()
    if limit: urls = urls[:limit]
    rmap = json.loads((ROOT / "resolver-map.json").read_text())
    amap = json.loads((ROOT / "resolve-map.json").read_text())
    antes = (len(rmap), len(amap)); erros = []
    novos = ja = 0
    for u in urls:
        r = cadastrar(rmap, amap, codigo(u), u,
                      u.rstrip("/").split("/")[-1].replace("-", " "),
                      "Central de Estudos", erros)
        novos += r == "novo"; ja += r == "ja"
    p_novos = p_ja = 0; lista = papers()
    for cod, url, titulo, disciplina in lista:
        r = cadastrar(rmap, amap, cod, url, titulo, disciplina, erros)
        p_novos += r == "novo"; p_ja += r == "ja"
    print(f"atividades={len(urls)} novos={novos} ja_registrados={ja} "
          f"papers={len(lista)} papers_novos={p_novos} papers_ja={p_ja} "
          f"erros={len(erros)} mapas {antes[0]}/{antes[1]} -> {len(rmap)}/{len(amap)}")
    for e in erros[:20]:
        print("ERRO:", e)
    if check:
        print("check: nada gravado"); return 1 if erros else 0
    (ROOT / "resolver-map.json").write_text(json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
    (ROOT / "resolve-map.json").write_text(json.dumps(amap, ensure_ascii=False, separators=(",", ":")))
    # Erro de identificador fica gritado no log, mas nao bloqueia o cadastro
    # dos corretos nem o commit dos mapas.
    return 0

if __name__ == "__main__":
    sys.exit(main())

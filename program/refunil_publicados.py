#!/usr/bin/env python3
"""Refunil de papers ja publicados (Paulo, 2026-12-26 10:33).

Programa a parte: nao para producao, nao mexe home fly, padrao nem
PORTO SEGURO. Reenvia aos poucos papers ja no site pelo funil novo
TOP 17 (validate: qualidade, referencias, tema fraco) mais tema
parecido apenas contra papers publicados ANTES dele (o mais novo
repetido e que barra, nao o original).

Uso: python3 program/refunil_publicados.py <repo-disciplina> [lote] [--aplicar]
Sem --aplicar: so relatorio (lote seco). Com --aplicar: barrado sai
do site da disciplina (pagina vira aviso de remocao, PDF/LaTeX/JSON
apagados, sai de articles.json e do registry da disciplina) num
commit so; aprovado fica intacto. Codigo nao quebra: resolve-map
central continua apontando para a pagina, que vira aviso.
"""
import json, sys, urllib.request, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pre_test_article import validate, fingerprint, normalize_fingerprint
from common import norm, sim

def similarity_errors(a, anteriores):
    # mesma regra do publish_batch (TOP 17 tema): titulo >=40% ou
    # resumo >=0.50 contra publicado antes; serie repetida idem.
    erros = []
    STOP = set("the a an and or of to in for on with as by is are from at".split())
    toks = set(norm(a.get("title", ""))) - STOP
    fp = normalize_fingerprint(fingerprint(a))
    prefixo = norm(a.get("title", ""))[:2]
    serie = 0
    for info in anteriores:
        t2 = set(norm(info.get("title", ""))) - STOP
        if toks and t2:
            ov = len(toks & t2) / max(1, min(len(toks), len(t2)))
            ov2 = len(toks & t2) / max(1, len(toks | t2))
            if ov >= 0.4 or ov2 >= 0.4:
                erros.append(f"theme already published or too similar to earlier '{info.get('slug')}' (overlap {ov:.0%}/{ov2:.0%})")
        fp2 = normalize_fingerprint(info.get("abstract_fingerprint", []))
        if fp and fp2 and sim(fp, fp2) >= 0.5:
            erros.append(f"abstract too similar to earlier '{info.get('slug')}'")
        if len(prefixo) == 2 and norm(info.get("title", ""))[:2] == prefixo:
            serie += 1
    if serie >= 2:
        erros.append(f"repeated series theme: title starts with {' '.join(prefixo)!r} like {serie} earlier published")
    return erros

def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)

def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "dragonfly-history"
    lote = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 10
    raw = f"https://raw.githubusercontent.com/andradepsa/{repo}/main"
    arts = fetch(f"{raw}/articles.json")
    reg = fetch(f"{raw}/identifier-registry.json")["articles"]
    arts.sort(key=lambda x: str(x.get("published_at", "")))
    # lote pequeno: os mais antigos ainda nao refunilados
    estado_p = pathlib.Path(__file__).parent / "refunil-estado.json"
    estado = json.loads(estado_p.read_text()) if estado_p.exists() else {}
    vistos = set(estado.get(repo, []))
    fila = [a for a in arts if a["slug"] not in vistos][:lote]
    resultado = []
    for a in fila:
        slug = a["slug"]
        try:
            full = fetch(f"{raw}/articles/{slug}/article.json")
        except Exception as ex:
            resultado.append({"slug": slug, "veredito": "erro", "erros": [f"article.json nao leu: {ex}"]})
            continue
        erros = validate(full)
        anteriores = [v for v in reg.values()
                      if str(v.get("published_at", "")) < str(a.get("published_at", ""))
                      and v.get("slug") != slug]
        erros += similarity_errors(full, anteriores)
        resultado.append({"slug": slug, "code": a.get("code"),
                          "veredito": "barrado" if erros else "aprovado",
                          "erros": erros[:4]})
    print(json.dumps({"repo": repo, "lote": len(resultado),
                      "aprovados": sum(r["veredito"] == "aprovado" for r in resultado),
                      "barrados": sum(r["veredito"] == "barrado" for r in resultado),
                      "resultado": resultado}, ensure_ascii=False, indent=1))
    if "--aplicar" in sys.argv:
        estado.setdefault(repo, []).extend(r["slug"] for r in resultado)
        estado_p.write_text(json.dumps(estado, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()

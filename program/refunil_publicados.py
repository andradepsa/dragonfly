#!/usr/bin/env python3
"""Refunil de papers ja publicados (Paulo, 2026-12-26 10:33).

Programa a parte: nao para producao, nao mexe home fly, padrao nem
PORTO SEGURO. Reenvia aos poucos papers ja no site pelo funil novo
TOP 17 (validate: qualidade, referencias, tema fraco) mais tema
parecido apenas contra papers publicados ANTES dele (o mais novo
repetido e que barra, nao o original).

Uso: python3 program/refunil_publicados.py <repo-disciplina> [lote]
     [--aplicar --repo-dir <checkout-local-da-disciplina>]
Sem --aplicar: so relatorio (lote seco). Com --aplicar --repo-dir:
barrado sai do checkout da disciplina (pagina vira aviso de remocao,
PDF/LaTeX/JSON apagados, sai de articles.json e do registry da
disciplina); aprovado fica intacto; estado gravado sem duplicar slug
(sem loop). Quem chama sobe o checkout num commit so. Codigo nao
quebra: resolve-map central continua apontando para a pagina, que
vira aviso. --aplicar sem --repo-dir falha sem gravar estado.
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

AVISO = ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
         "<title>Removed after review — Dragonfly Journal</title></head>"
         "<body><h1>Removed after review</h1><p>This article was removed "
         "after re-validation under the current quality funnel (TOP 17). "
         "Its identifier Dragonfly-{code} continues to resolve to this "
         "notice.</p><p><a href=\"../../\">Journal home</a></p>"
         "</body></html>\n")

def aplicar_local(repo_dir, resultado):
    """Apaga barrados do checkout e tira dos indices. Retorna slugs removidos."""
    base = pathlib.Path(repo_dir)
    barrados = [r for r in resultado if r["veredito"] == "barrado"]
    removidos = []
    for r in barrados:
        pasta = base / "articles" / r["slug"]
        for nome in ("article.json", "article.pdf", "article.tex"):
            alvo = pasta / nome
            if alvo.exists():
                alvo.unlink()
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / "index.html").write_text(
            AVISO.format(code=r.get("code") or ""), encoding="utf-8")
        removidos.append(r["slug"])
    if removidos:
        fora = set(removidos)
        arts_p = base / "articles.json"
        if arts_p.exists():
            arts = json.loads(arts_p.read_text(encoding="utf-8"))
            arts = [a for a in arts if a.get("slug") not in fora]
            arts_p.write_text(json.dumps(arts, ensure_ascii=False, indent=1),
                              encoding="utf-8")
        reg_p = base / "identifier-registry.json"
        if reg_p.exists():
            reg = json.loads(reg_p.read_text(encoding="utf-8"))
            reg["articles"] = {k: v for k, v in reg.get("articles", {}).items()
                               if v.get("slug") not in fora}
            reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1),
                             encoding="utf-8")
    return removidos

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
        if "--repo-dir" not in sys.argv:
            print("ERRO: --aplicar exige --repo-dir <checkout>; nada aplicado, "
                  "estado nao gravado", file=sys.stderr)
            sys.exit(2)
        repo_dir = sys.argv[sys.argv.index("--repo-dir") + 1]
        removidos = aplicar_local(repo_dir, resultado)
        vistos = estado.setdefault(repo, [])
        for r in resultado:
            if r["veredito"] != "erro" and r["slug"] not in vistos:
                vistos.append(r["slug"])
        estado_p.write_text(json.dumps(estado, ensure_ascii=False, indent=1))
        print(json.dumps({"aplicado": True, "removidos": removidos},
                         ensure_ascii=False))

if __name__ == "__main__":
    main()

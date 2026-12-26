#!/usr/bin/env python3
"""Refunil de papers ja publicados (Paulo, 2026-12-26 10:33).

Programa unico das tres contas: nao para producao, nao mexe home fly,
padrao nem PORTO SEGURO. Reenvia aos poucos papers ja no site pelo
funil novo TOP 17 (validate: qualidade, referencias, tema fraco) mais
tema parecido apenas contra papers publicados ANTES dele (o mais novo
repetido e que barra, nao o original).

Uso:
  python3 program/refunil_publicados.py <repo-disciplina> [lote]
  python3 program/refunil_publicados.py <repo-disciplina> [lote] \\
      --aplicar --local <checkout-do-repo-disciplina>

Sem --aplicar: so relatorio (lote seco), nada muda.
Com --aplicar --local (rota do GitHub Actions no repo da disciplina):
barrados do lote saem em lote num commit so do workflow chamador -
article.json/article.pdf/article.tex apagados, index.html vira aviso
de remocao com o codigo, slug sai de articles.json e do
identifier-registry.json; aprovado fica intacto e NUNCA entra na
lista de remocao (conferido antes de apagar). Codigo nao quebra:
resolve-map central continua apontando para a pagina, que vira aviso.
Anti-loop: refunil-estado.json no repo da disciplina guarda aprovados
e removidos ja conferidos; slug ja visto nunca volta para a fila.
--aplicar sem --local nao apaga nada: so grava a lista de remocao
(refunil-remocao-<repo>.json) para conferencia.
"""
import json, sys, os, urllib.request, pathlib, html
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

def aviso_html(r):
    code = html.escape(str(r.get("code") or ""))
    slug = html.escape(r["slug"])
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<title>Removed article - Dragonfly-{code}</title>"
            "<meta name=\"robots\" content=\"noindex\"></head><body>"
            "<h1>Article removed - refunil TOP18</h1>"
            f"<h2>Historico tentativa {r.get('tentativa',1)}/3: {slug} Dragonfly-{code}</h2>"
            "<h3>Estado: removido apos revalidacao TOP17/TOP18</h3>"
            f"<p>The article <code>{slug}</code> (Dragonfly-{code}) was removed "
            "after re-screening under the current Dragonfly quality funnel "
            "(TOP 17). This identifier page is kept so existing citations "
            "resolve to this notice instead of a broken link.</p>"
            f"<p>Reason: {html.escape('; '.join(r.get('erros', []))[:300])}</p>"
            "</body></html>\n")

def aplicar_local(root, repo, resultado, estado, novos=()):
    aprovados = {r["slug"] for r in resultado if r["veredito"] == "aprovado"}
    barrados = [r for r in resultado if r["veredito"] == "barrado"]
    # Trava dura: aprovado nunca entra na lista de remocao.
    assert not (aprovados & {r["slug"] for r in barrados}), "aprovado na lista de remocao"
    reg_p = root / "identifier-registry.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8"))
    antes = len(reg.get("articles", {}))
    removidos = []
    for r in barrados:
        r["tentativa"] = estado.get("historico", {}).get(r["slug"], {}).get("tentativas", 0) + 1
        d = root / "articles" / r["slug"]
        for nome in ("article.json", "article.pdf", "article.tex"):
            (d / nome).unlink(missing_ok=True)
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(aviso_html(r), encoding="utf-8")
        reg.get("articles", {}).pop(r["slug"], None)
        removidos.append(r["slug"])
    # Mesmo formato compacto do publish_batch (arquivo de maquina).
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, separators=(",", ":")),
                     encoding="utf-8")
    (root / "articles.json").write_text(json.dumps(
        [{k: v for k, v in x.items() if k != "abstract_fingerprint"}
         for x in reg.get("articles", {}).values()],
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    estado.setdefault(repo, [])
    for r in resultado:
        if r["veredito"] in ("aprovado", "barrado") and r["slug"] not in estado[repo]:
            estado[repo].append(r["slug"])
    for s in novos:
        if s not in estado[repo]:
            estado[repo].append(s)
    # Historico completo por paper: tentativas, motivo e estado.
    import datetime
    hist = estado.setdefault("historico", {})
    agora = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for r in resultado:
        h = hist.setdefault(r["slug"], {"tentativas": 0, "motivos": [], "estado": ""})
        h["tentativas"] += 1
        h["motivos"].append({"quando": agora, "veredito": r["veredito"],
                              "motivo": "; ".join(r.get("erros", [])) or r.get("motivo","")})
        h["estado"] = "removido" if r["slug"] in removidos else r["veredito"]
    for s in novos:
        h = hist.setdefault(s, {"tentativas": 0, "motivos": [], "estado": ""})
        h["estado"] = "novo_fora_refunil"
        h["motivos"].append({"quando": agora, "veredito": "novo",
                              "motivo": "publicado apos correcao, fora do refunil"})
    # Historico tambem no proprio paper (pasta do artigo).
    for slug, h in hist.items():
        d = root / "articles" / slug
        if d.exists():
            (d / "refunil-historico.json").write_text(
                json.dumps({"slug": slug, **h}, ensure_ascii=False, indent=1),
                encoding="utf-8")
    estado.setdefault("removidos", [])
    for s in removidos:
        if s not in estado["removidos"]:
            estado["removidos"].append(s)
    (root / "refunil-estado.json").write_text(
        json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"registry_antes": antes, "registry_depois": len(reg.get("articles", {})),
            "removidos": removidos}

def main():
    # Interface do workflow central: --limite N --sem-loop, rodando na
    # raiz do checkout da disciplina (lista/estado NESTE repo, nunca
    # em _central/program, senao a lista se perde e vira loop).
    sem_loop = "--sem-loop" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if sem_loop:
        repo = os.environ.get("GITHUB_REPOSITORY", "andradepsa/dragonfly-history").split("/")[-1]
        lote = int(sys.argv[sys.argv.index("--limite") + 1]) if "--limite" in sys.argv else 1000
        local = pathlib.Path.cwd().resolve()
        if "--aplicar" not in sys.argv:
            sys.argv.append("--aplicar")
    else:
        repo = args[0] if args else "dragonfly-history"
        lote = int(args[1]) if len(args) > 1 and args[1].isdigit() else 10
        local = None
        if "--local" in sys.argv:
            local = pathlib.Path(sys.argv[sys.argv.index("--local") + 1]).resolve()
    if local:
        # Caminho real do indice na raiz da disciplina; se articles.json
        # faltar, usa identifier-registry.json / articles-index (shards).
        reg_p = local / "identifier-registry.json"
        reg = (json.loads(reg_p.read_text(encoding="utf-8"))["articles"]
               if reg_p.exists() else {})
        if (local / "articles.json").exists():
            arts = json.loads((local / "articles.json").read_text(encoding="utf-8"))
        elif reg:
            arts = list(reg.values())
        else:
            idx = json.loads((local / "articles-index.json").read_text(encoding="utf-8"))
            arts = []
            for shard in idx.get("shards", []):
                arts += json.loads((local / shard).read_text(encoding="utf-8"))
            reg = {a["slug"]: a for a in arts}
        estado_p = local / "refunil-estado.json"
    else:
        raw = f"https://raw.githubusercontent.com/andradepsa/{repo}/main"
        arts = fetch(f"{raw}/articles.json")
        reg = fetch(f"{raw}/identifier-registry.json")["articles"]
        estado_p = pathlib.Path(__file__).parent / "refunil-estado.json"
    arts.sort(key=lambda x: str(x.get("published_at", "")))
    # lote pequeno: os mais antigos ainda nao refunilados (anti-loop)
    estado = json.loads(estado_p.read_text()) if estado_p.exists() else {}
    vistos = set(estado.get(repo, [])) | set(estado.get("removidos", []))
    # TOP 18: maximo 3 rodadas por paper.
    vistos |= {s for s, h in estado.get("historico", {}).items()
               if h.get("tentativas", 0) >= 3}
    # Novo ja aprovado pelo funil TOP 17 nao entra no reenvio: paper
    # publicado a partir do corte nasce conferido, fora do refunil.
    CORTE = "2026-12-26T00:00:00Z"
    novos = [a["slug"] for a in arts
             if str(a.get("published_at", "")) >= CORTE and a["slug"] not in vistos]
    fila = [a for a in arts if a["slug"] not in vistos
            and str(a.get("published_at", "")) < CORTE][:lote]
    resultado = []
    for a in fila:
        slug = a["slug"]
        try:
            if local:
                full = json.loads((local / "articles" / slug / "article.json")
                                  .read_text(encoding="utf-8"))
            else:
                full = fetch(f"{raw}/articles/{slug}/article.json")
        except Exception as ex:
            resultado.append({"slug": slug, "veredito": "erro",
                              "erros": [f"article.json nao leu: {ex}"]})
            continue
        erros = validate(full)
        anteriores = [v for v in reg.values()
                      if str(v.get("published_at", "")) < str(a.get("published_at", ""))
                      and v.get("slug") != slug]
        erros += similarity_errors(full, anteriores)
        resultado.append({"slug": slug, "code": a.get("code"),
                          "veredito": "barrado" if erros else "aprovado",
                          "erros": erros[:4]})
    relatorio = {"repo": repo, "lote": len(resultado),
                 "aprovados": sum(r["veredito"] == "aprovado" for r in resultado),
                 "barrados": sum(r["veredito"] == "barrado" for r in resultado),
                 "erros_leitura": sum(r["veredito"] == "erro" for r in resultado),
                 "novos_fora_refunil": len(novos),
                 "resultado": resultado}
    if local and not sem_loop:
        (local / "refunil-lote.txt").write_text(str(len(resultado)), encoding="utf-8")
    if not resultado:
        # Nada novo conferido: nao reescreve registry/relatorio nem
        # gera commit vazio nas rodadas seguintes (anti-loop fechado).
        print(json.dumps(relatorio, ensure_ascii=False, indent=1))
        return
    if "--aplicar" in sys.argv and local:
        relatorio["aplicado"] = aplicar_local(local, repo, resultado, estado, novos)
        (local / "refunil-relatorio.json").write_text(
            json.dumps(relatorio, ensure_ascii=False, indent=1), encoding="utf-8")
    elif "--aplicar" in sys.argv:
        # Sem checkout local nao ha exclusao: so a lista conferida.
        lista = [r for r in resultado if r["veredito"] == "barrado"]
        assert not ({r["slug"] for r in resultado if r["veredito"] == "aprovado"}
                    & {r["slug"] for r in lista})
        pathlib.Path(f"refunil-remocao-{repo}.json").write_text(
            json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
        relatorio["aplicado"] = {"removidos": [],
                                 "aviso": "sem --local: nada apagado, lista gravada"}
    print(json.dumps(relatorio, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()

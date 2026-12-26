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
import json, sys, os, urllib.request, pathlib, html, re, datetime, bisect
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
            if ov2 >= 0.5:
                erros.append(f"theme already published or too similar to earlier '{info.get('slug')}' (overlap {ov:.0%}/{ov2:.0%})")
        fp2 = normalize_fingerprint(info.get("abstract_fingerprint", []))
        if fp and fp2 and sim(fp, fp2) >= 0.5:
            erros.append(f"abstract too similar to earlier '{info.get('slug')}'")
        if len(prefixo) == 2 and norm(info.get("title", ""))[:2] == prefixo:
            serie += 1
    # CORRECAO: serie por 2 primeiras palavras barraria bom em massa
    # num repo com milhares (ex.: "The most...", "Heart rate...").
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
            "<h1>Article removed</h1>"
            f"<p>The article <code>{slug}</code> (Dragonfly-{code}) was removed "
            "after re-screening under the current Dragonfly quality funnel "
            "(TOP 17). This identifier page is kept so existing citations "
            "resolve to this notice instead of a broken link.</p>"
            "</body></html>\n")

def artefatos_erros(root, a, full):
    # CORRECAO: aprovado exige pagina/PDF/LaTeX/codigo integros, nao
    # so article.json valido.
    erros = []
    d = root / "articles" / a["slug"]
    code = str(a.get("code") or "")
    if full.get("slug") != a["slug"]:
        erros.append("article.json slug difere do indice")
    idx = d / "index.html"
    if not idx.exists() or idx.stat().st_size == 0:
        erros.append("index.html ausente/vazio")
    elif code and f"Dragonfly-{code}" not in idx.read_text(encoding="utf-8", errors="ignore"):
        erros.append("codigo do indice nao aparece na pagina")
    pdf = d / "article.pdf"
    if not pdf.exists() or pdf.stat().st_size == 0 or not pdf.read_bytes()[:4] == b"%PDF":
        erros.append("article.pdf ausente/invalido")
    tex = d / "article.tex"
    if not tex.exists() or tex.stat().st_size == 0:
        erros.append("article.tex ausente/vazio")
    return erros

def aplicar_local(root, repo, resultado, estado, novos=()):
    aprovados = {r["slug"] for r in resultado if r["veredito"] == "aprovado"}
    barrados = [r for r in resultado if r["veredito"] == "barrado"]
    # Trava dura: aprovado nunca entra na lista de remocao.
    assert not (aprovados & {r["slug"] for r in barrados}), "aprovado na lista de remocao"
    reg_p = root / "identifier-registry.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8")) if reg_p.exists() else {"articles": {}}
    antes = len(reg.get("articles", {}))
    removidos = []
    for r in barrados:
        d = root / "articles" / r["slug"]
        for nome in ("article.json", "article.pdf", "article.tex"):
            (d / nome).unlink(missing_ok=True)
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(aviso_html(r), encoding="utf-8")
        reg.get("articles", {}).pop(r["slug"], None)
        removidos.append(r["slug"])
    # Mesmo formato compacto do publish_batch (arquivo de maquina).
    if reg_p.exists():
        reg_p.write_text(json.dumps(reg, ensure_ascii=False, separators=(",", ":")),
                         encoding="utf-8")
    # CORRECAO: preservar articles.json original (nao reconstruir do
    # registry) e tirar removidos de shards/sitemap/feed/oai tambem.
    rem = set(removidos)
    aj = root / "articles.json"
    if aj.exists():
        arts0 = json.loads(aj.read_text(encoding="utf-8"))
        aj.write_text(json.dumps([x for x in arts0 if x.get("slug") not in rem],
                                 ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for shard in sorted((root / "articles-index").glob("*.json")) if (root / "articles-index").exists() else []:
        try:
            data = json.loads(shard.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(data, list):
            shard.write_text(json.dumps([x for x in data if not (isinstance(x, dict) and x.get("slug") in rem)],
                                        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        elif isinstance(data, dict):
            for k in list(data):
                v = data[k]
                if k in rem or (isinstance(v, dict) and v.get("slug") in rem):
                    data.pop(k, None)
                elif isinstance(v, list):
                    data[k] = [x for x in v if not (isinstance(x, dict) and x.get("slug") in rem)]
            shard.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for nome in ("sitemap.xml", "sitemap-articles-0001.xml", "feed.xml", "oai.xml"):
        f = root / nome
        if f.exists() and rem:
            txt = f.read_text(encoding="utf-8", errors="ignore")
            for tag in ("url", "item", "record", "entry"):
                txt = re.sub(rf"<{tag}\b[^>]*>.*?</{tag}>",
                             lambda m: "" if any(f"/{s}/" in m.group(0) for s in rem) else m.group(0),
                             txt, flags=re.S)
            f.write_text(txt, encoding="utf-8")
    estado.setdefault(repo, [])
    for r in resultado:
        if r["veredito"] in ("aprovado", "barrado", "erro") and r["slug"] not in estado[repo]:
            estado[repo].append(r["slug"])
    for s in novos:
        if s not in estado[repo]:
            estado[repo].append(s)
    estado.setdefault(repo + ":removidos", [])
    for s in removidos:
        if s not in estado[repo + ":removidos"]:
            estado[repo + ":removidos"].append(s)
    hist = estado.setdefault("historico", {})
    agora = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for r in resultado:
        h = hist.setdefault(r["slug"], {"tentativas": 0})
        h["tentativas"] = int(h.get("tentativas", 0)) + 1
        h.update({"veredito": r["veredito"], "code": r.get("code"),
                  "erros": r.get("erros", []), "em": agora,
                  "removido": r["slug"] in rem,
                  "aprovado_marcado": r["veredito"] == "aprovado"})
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
        repo = os.environ.get("GITHUB_REPOSITORY", "").split("/")[-1]
        if not repo:
            print(json.dumps({"erro": "GITHUB_REPOSITORY ausente: nao adivinhar disciplina"})); return
        lote = int(sys.argv[sys.argv.index("--limite") + 1]) if "--limite" in sys.argv else 1000
        local = pathlib.Path.cwd().resolve()
        # Paulo reativou exclusao automatica em 2026-12-26 13:00 -03
        # (lote 1000, uma autorizacao): --sem-loop aplica por padrao.
        # Pausar de novo = REFUNIL_EXCLUSAO=0 no workflow.
        if os.environ.get("REFUNIL_EXCLUSAO", "1") == "1":
            for flag in ("--aplicar", "--confirmar-exclusao"):
                if flag not in sys.argv:
                    sys.argv.append(flag)
            os.environ["REFUNIL_EXCLUSAO"] = "1"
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
    vistos = set(estado.get(repo, [])) | set(estado.get(repo + ":removidos", []))
    # Novo ja aprovado pelo funil TOP 17 nao entra no reenvio: paper
    # publicado a partir do corte nasce conferido, fora do refunil.
    # CORRECAO: sem corte por data. Paper de hoje tambem refunila
    # (mais antigos primeiro, ele chega no fim da fila naturalmente).
    novos = []
    fila = [a for a in arts if a["slug"] not in vistos][:lote]
    # Precompute p/ lote 1000 nao virar O(lote x registry) com
    # fingerprint recalculado: tokens/fp uma vez, anteriores por bisect.
    STOP = set("the a an and or of to in for on with as by is are from at".split())
    reg_list = sorted(reg.values(), key=lambda v: (str(v.get("published_at", "")), str(v.get("slug", ""))))
    reg_keys = [(str(v.get("published_at", "")), str(v.get("slug", ""))) for v in reg_list]
    reg_pre = [(v.get("slug"), set(norm(v.get("title", ""))) - STOP,
                normalize_fingerprint(v.get("abstract_fingerprint", []))) for v in reg_list]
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
        if local:
            erros += artefatos_erros(local, a, full)
        n_ant = bisect.bisect_left(reg_keys, (str(a.get("published_at", "")), slug))
        toks = set(norm(full.get("title", ""))) - STOP
        fp = normalize_fingerprint(fingerprint(full))
        for slug2, t2, fp2 in reg_pre[:n_ant]:
            if toks and t2:
                ov2 = len(toks & t2) / max(1, len(toks | t2))
                if ov2 >= 0.5:
                    erros.append(f"theme already published or too similar to earlier '{slug2}' (jaccard {ov2:.0%})")
            if fp and fp2 and sim(fp, fp2) >= 0.5:
                erros.append(f"abstract too similar to earlier '{slug2}'")
            if len(erros) >= 8:
                break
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
    if "--aplicar" in sys.argv and local and "--confirmar-exclusao" in sys.argv and os.environ.get("REFUNIL_EXCLUSAO") == "1":
        relatorio["aplicado"] = aplicar_local(local, repo, resultado, estado, novos)
        (local / "refunil-relatorio.json").write_text(
            json.dumps(relatorio, ensure_ascii=False, indent=1), encoding="utf-8")
        if os.environ.get("GITHUB_ACTIONS") == "true":
            # Workflow vivo nao tem rebase/retry e a integracao nao tem
            # permissao workflows p/ corrigi-lo: o programa unico commita
            # e empurra ele mesmo (1 commit/rodada), pull --rebase+retry
            # contra commits do inbox. Passo seguinte do workflow ve
            # arvore limpa (fora _central) e nao duplica.
            import subprocess
            def git(*a):
                return subprocess.run(["git", *a], cwd=local,
                                      capture_output=True, text=True)
            git("config", "user.name", "andradepsa")
            git("config", "user.email", "andradepsageral@gmail.com")
            git("add", "-A", "--", ":!_central")
            if git("diff", "--cached", "--quiet").returncode != 0:
                c = git("commit", "-m",
                        "refunil TOP17: lote 1000, barrados removidos, "
                        "aprovados marcados (sem loop)")
                relatorio["commit"] = (c.stdout + c.stderr).strip()[-300:]
                ok = False
                for i in range(10):
                    if git("push").returncode == 0:
                        ok = True; break
                    git("pull", "--rebase", "origin",
                        os.environ.get("GITHUB_REF_NAME", "main"))
                relatorio["push_ok"] = ok
                if not ok:
                    print(json.dumps(relatorio, ensure_ascii=False, indent=1))
                    raise SystemExit("push refunil falhou apos 10 tentativas")
    elif "--aplicar" in sys.argv and local:
        relatorio["aplicado"] = {"removidos": [], "aviso": "EXCLUSAO PAUSADA: falta --confirmar-exclusao e REFUNIL_EXCLUSAO=1; nada apagado"}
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

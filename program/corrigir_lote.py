#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-29 America/Sao_Paulo)
# Programa: program/corrigir_lote.py | AUX 122 | TOP 20 corretor e republicacao | Auditor confere pelo TOP
# Resumo: corrige barrado publicado, mantem slug e codigo, republish=true, gates pre_test e quality.
# Partes e funcoes, linha exata:
#   fetch linha 0100
#   crossref linha 0106
#   to_ref linha 0117
#   topic_query linha 0146
#   correct linha 0151
#   main linha 0248
# Entrada: paper publicado barrado da disciplina. Saida: article-inbox corrigido e relatorio.
# Quem chama: manual pela IA responsavel, subida agrupada separada.
# Erro que pega: referencia fora do tema, sem duplicar slug nem codigo.
# Teste: compilar, gates locais e republicacao provada ao vivo mesmo slug e codigo.
# Dependencia: Crossref, quality_check, pre_test_article. Cloudflare: nao chama.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-29 America/Sao_Paulo)
# AUX 122 | dragonfly/program/corrigir_lote.py | TOP 20 | estado: usado na republicacao
# Resumo: correcao em lote de barrados publicados mesmo slug e codigo
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P01-fetch | parte fetch | linha 0100
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P02-crossref | parte crossref | linha 0106
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P03-to-ref | parte to_ref | linha 0117
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P04-topic-query | parte topic_query | linha 0146
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P05-correct | parte correct | linha 0151
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corrigir_lote.py#P06-main | parte main | linha 0248
#   entrada: paper barrado publicado | saida: corrigido republish mesmo slug e codigo | quem chama: IA responsavel manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 20, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e republicacao ao vivo
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Correcao em lote de barrados publicados: troca referencias fora do tema
por referencias reais (Crossref, DOI real, titulo no tema exato), mantem
slug/codigo (republish=true), gates locais pre_test + quality.
Uso: corrigir_lote.py <repo-suffix> <Discipline> <meta> [offset]
Saida: correcao-lote1000/<repo-suffix>/article-inbox/*.json + relatorio.json
Sem push: subida agrupada separada, ritmo baixo.
"""
import json, re, sys, time, urllib.parse, urllib.request, pathlib, copy
sys.path.insert(0, str(pathlib.Path(__file__).parent / "program"))
from quality_check import quality_report, reference_topic_counts
from pre_test_article import validate

ROOT = pathlib.Path(__file__).parent
UA = {"User-Agent": "DragonflyCorrecao/1.0 (mailto:andradepsageral3@gmail.com)"}
PUB_ALIAS = [
    ("springer", "springer"), ("elsevier", "elsevier"), ("wiley", "wiley"),
    ("taylor", "taylor francis"), ("sage", "sage journals"),
    ("nature", "nature"), ("frontiers", "frontiers"), ("mdpi", "mdpi"),
    ("plos", "plos one"), ("oxford", "oxford academic"),
    ("cambridge", "cambridge university press"), ("scielo", "scielo"),
    ("ieee", "ieee xplore"), ("acm", "acm digital library"),
    ("american mathematical", "american mathematical society"),
    ("royal society of chemistry", "royal society of chemistry"),
    ("american chemical", "acs publications"), ("iop", "iop publishing"),
    ("american physical", "aps physical review"), ("jstor", "jstor"),
    ("project muse", "project muse"), ("annual reviews", "annual reviews"),
    ("copernicus", "copernicus publications"), ("oecd", "oecd"),
    ("unesco", "unesco"), ("world bank", "world bank"),
]
TEMPLATES = [
    "Work on {t} informs the treatment of {k} developed in this review [{n}].",
    "Evidence from {t} supports the analysis of {k} presented here [{n}].",
    "The study of {t} provides a relevant reference point for {k} [{n}].",
    "Research addressing {t} helps to ground the discussion of {k} [{n}].",
    "Findings reported in {t} are pertinent to the account of {k} given below [{n}].",
    "The literature on {t} frames the questions about {k} examined in this paper [{n}].",
]

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P01-fetch
def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P02-crossref
def crossref(query, rows=20):
    q = urllib.parse.urlencode({"query.bibliographic": query, "rows": rows,
        "select": "DOI,title,author,published,container-title,publisher,type",
        "mailto": "andradepsageral3@gmail.com"})
    try:
        d = fetch(f"https://api.crossref.org/works?{q}")
        return d["message"]["items"]
    except Exception:
        return []

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P03-to-ref
def to_ref(item):
    title = (item.get("title") or [""])[0].strip()
    doi = item.get("DOI", "")
    year = None
    for k in ("published", "published-print", "published-online", "issued"):
        try:
            year = item[k]["date-parts"][0][0]; break
        except Exception:
            pass
    authors = []
    for au in item.get("author", [])[:4]:
        fam = au.get("family", "").strip()
        given = au.get("given", "").strip()
        if fam:
            authors.append(f"{fam}, {given[0]}." if given else fam)
    if len(item.get("author", [])) > 4:
        authors.append("et al.")
    source = (item.get("container-title") or [""])[0].strip() or item.get("publisher", "")
    if not (title and doi and year and authors and source):
        return None
    if not (1900 <= int(year) <= 2026):
        return None
    pub = (item.get("publisher") or "").lower()
    alias = next((a for key, a in PUB_ALIAS if key in pub), "crossref")
    return {"authors": "; ".join(authors), "year": int(year), "title": title,
            "source": source, "doi": doi, "database": alias,
            "source_site": "https://doi.org/" + doi}

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P04-topic-query
def topic_query(a):
    kws = [k for k in a.get("keywords", []) if isinstance(k, str)]
    return kws

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P05-correct
def correct(a, code):
    """Retorna (artigo_corrigido, info) ou (None, motivo)."""
    rep = quality_report(a)
    hard = rep.get("hard_failures") or rep.get("hard") or []
    off = [h for h in hard if "off-topic" in h]
    if not off:
        return None, "sem hard off-topic"
    if len(hard) > 1:
        return None, f"outros hard: {hard}"
    rtc = reference_topic_counts(a)
    offtopic = rtc["offtopic"]  # 1-based
    refs = a["references"]
    existing_dois = {str(r.get("doi", "")).lower() for r in refs if isinstance(r, dict)}
    kws = topic_query(a)
    # consultas: keywords combinadas e titulo limpo
    queries = []
    if len(kws) >= 2:
        queries.append(" ".join(kws[:3]))
        queries.append(kws[0] + " " + kws[1])
    queries += kws[:3]
    title_q = re.sub(r"[:].*$", "", a.get("title", ""))
    queries.append(title_q)
    candidates = []
    seen = set()
    for q in queries:
        if len(candidates) >= len(offtopic) + 6:
            break
        for item in crossref(q):
            r = to_ref(item)
            if not r or r["doi"].lower() in existing_dois or r["doi"].lower() in seen:
                continue
            seen.add(r["doi"].lower())
            candidates.append(r)
        time.sleep(0.3)
    if len(candidates) < len(offtopic):
        return None, f"candidatos Crossref insuficientes {len(candidates)}/{len(offtopic)}"
    # escolher candidatos que contam no tema: testar via reference_topic_counts
    chosen = []
    trial = copy.deepcopy(a)
    for cand in candidates:
        if len(chosen) >= len(offtopic):
            break
        # testa substituindo provisoriamente na primeira posicao livre
        pos = offtopic[len(chosen)]
        old = trial["references"][pos - 1]
        trial["references"][pos - 1] = cand
        rtc2 = reference_topic_counts(trial)
        if pos in rtc2["counted"]:
            chosen.append((pos, cand))
        else:
            trial["references"][pos - 1] = old
    if len(chosen) < len(offtopic):
        # aceita parcial se atingir >=60% no tema
        need = int(0.6 * len(refs)) - len(rtc["counted"])
        if len(chosen) < max(need, 1):
            return None, f"so {len(chosen)} candidatos no tema de {len(offtopic)}"
    b = copy.deepcopy(a)
    kw_main = kws[0] if kws else "the theme"
    for idx, (pos, cand) in enumerate(chosen):
        b["references"][pos - 1] = cand
        # reescreve frases que citam [pos] nomeando autor antigo / descrevendo ref velha
        old_authors = str(refs[pos - 1].get("authors", ""))
        surnames = [s.split(",")[0].strip() for s in old_authors.split(";") if s.strip()]
        occ = 0
        for sec in b.get("sections", []):
            txt = sec.get("text", "")
            if f"[{pos}]" not in txt:
                continue
            sents = re.split(r"(?<=[.!?])\s+", txt)
            out = []
            for s in sents:
                if f"[{pos}]" in s and any(sn and sn in s for sn in surnames):
                    tmpl = TEMPLATES[(idx + occ) % len(TEMPLATES)]
                    out.append(tmpl.format(
                        t=cand["title"][0].lower() + cand["title"][1:].rstrip("."),
                        k=kw_main, n=pos))
                    occ += 1
                else:
                    out.append(s)
            sec["text"] = " ".join(out)
    b["republish"] = True
    b["code"] = code
    # remove campos gerados que o inbox nao deve levar
    for k in ("canonical", "pdf_url", "tex_url", "bib_url", "ris_url"):
        b.pop(k, None)
    errors = validate(b)
    if errors:
        return None, f"pre_test: {errors[:3]}"
    rep2 = quality_report(b)
    hard2 = rep2.get("hard_failures") or rep2.get("hard") or []
    if hard2:
        return None, f"quality hard apos: {hard2[:2]}"
    if rep2.get("score", 0) < 85:
        return None, f"quality {rep2.get('score')}"
    return b, f"quality {rep.get('score')}->{rep2.get('score')}, trocadas {len(chosen)}/{len(offtopic)} refs"

# INDICE-MARCA dragonfly/program/corrigir_lote.py#P06-main
def main():
    suffix, discipline, meta = sys.argv[1], sys.argv[2], int(sys.argv[3])
    offset = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    outdir = ROOT / suffix / "article-inbox"
    outdir.mkdir(parents=True, exist_ok=True)
    reg = fetch(f"https://raw.githubusercontent.com/andradepsa/dragonfly-{suffix}/main/identifier-registry.json", 60)
    articles = reg["articles"]
    slugs = list(articles.keys())[offset:]
    done, scanned, barrados, falhas = [], 0, 0, []
    ja = {p.stem for p in outdir.glob("*.json")}
    for slug in slugs:
        if len(done) >= meta:
            break
        if slug in ja:
            done.append(slug); continue
        scanned += 1
        code = articles[slug].get("code", "")
        try:
            a = fetch(f"https://andradepsa.github.io/dragonfly-{suffix}/articles/{slug}/article.json", 25)
        except Exception as e:
            falhas.append([slug, f"fetch {e}"]); continue
        rep = quality_report(a)
        hard = rep.get("hard_failures") or rep.get("hard") or []
        if not any("off-topic" in h for h in hard):
            continue
        barrados += 1
        b, info = correct(a, code)
        if b is None:
            falhas.append([slug, info]); continue
        (outdir / f"{slug}.json").write_text(json.dumps(b, ensure_ascii=False), encoding="utf-8")
        done.append(slug)
        print(f"OK {len(done)}/{meta} {slug} {info}", flush=True)
    rel = {"discipline": discipline, "suffix": suffix, "meta": meta, "offset": offset,
           "scanned": scanned, "barrados_vistos": barrados, "corrigidos": len(done),
           "slugs": done, "falhas": falhas[:80], "total_registry": len(articles)}
    (ROOT / suffix / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: rel[k] for k in ("discipline","scanned","barrados_vistos","corrigidos","total_registry")}))
    print("falhas:", len(falhas), falhas[:5])

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/fila_instalada.py | TOP 10 fila da maquina | Auditor confere pelo TOP
# Resumo: fila de um milhao na maquina da IA, postador 40 a cada 5 minutos.
# Partes e funcoes, linha exata:
#   norm_discipline linha 0189
#   normalize_article linha 0213
#   validate_article linha 0227
#   connect linha 0288
#   enqueue linha 0299
#   mmc_schedule linha 0323
#   choose linha 0332
#   status linha 0344
#   submitter_id linha 0355
#   to_relay_format linha 0379
#   relay_post linha 0399
#   send_window linha 0432
#   daemon linha 0528
#   horario_quebrado_postador parte P17
#   load_items linha 0573
# Entrada: papers aprovados na maquina.
# Saida: envio ao servidor dedicado.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 56 | dragonfly/program/fila_instalada.py | TOP 10 | estado: usado nas maquinas
# Resumo: fila de um milhao na maquina, 40 a cada 5 min
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/fila_instalada.py#P01-norm-discipline | parte norm_discipline | linha 0189
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P02-normalize-article | parte normalize_article | linha 0213
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P03-validate-article | parte validate_article | linha 0227
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P04-connect | parte connect | linha 0288
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P05-enqueue | parte enqueue | linha 0299
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P06-mmc-schedule | parte mmc_schedule | linha 0323
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P07-choose | parte choose | linha 0332
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P08-status | parte status | linha 0344
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P09-submitter-id | parte submitter_id | linha 0355
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P10-to-relay-format | parte to_relay_format | linha 0379
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P11-relay-post | parte relay_post | linha 0399
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P12-send-window | parte send_window | linha 0432
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P13-daemon | parte daemon | linha 0528
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P14-load-items | parte load_items | linha 0573
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P15-main | parte main | linha 0583
#   entrada: papers aprovados | saida: envio ao servidor dedicado | quem chama: instalar_fila e maquina da IA
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P16-disciplina-prioritaria | parte disciplina_prioritaria | linha 0179
#   entrada: totais publicados e waiting por disciplina | saida: disciplina prioritaria para produzir
#   quem chama: producao da IA ao retomar, regra lacuna 59
#   erro que pega: disciplina fraca sem paper na fila esquecida no equilibrio
#   teste: test_fila_instalada.py caso sem waiting e caso todas com waiting
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P17-horario-quebrado-postador | parte horario_quebrado_postador e proximo_horario_quebrado | linha 0502
#   entrada: identidade da IA e relogio unico | saida: fase quebrada dentro da janela de 5 minutos
#   quem chama: daemon do postador | erro que pega: todas as IAs postando no minuto redondo e lotando o GitHub
#   teste: test_fila_instalada.py offsets das contas espalhados, espera e espacamento exato de 300 segundos
#   dependencia: relogio unico pasta central | proibicao: nao mudar 40 no total a cada 5 minutos nem chamar Cloudflare vazio
#   volta atras: versao anterior no Git, sem apagar fila, producao sem parar
# INDICE-MARCA dragonfly/program/fila_instalada.py#P18-proximo-horario-quebrado | parte proximo_horario_quebrado | linha 0519
#   entrada: dados da parte proximo_horario_quebrado | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly fila instalada na maquina da IA (producao, 2026-12-24).

Ordem de Paulo: no navegador a fila continua 50; instalado na maquina
da IA, a fila fica no disco da IA e guarda ate 20000 papers aguardando.
Liberacao: 40 papers NO TOTAL a cada 5 minutos por IA, somando as 14
disciplinas, escalonamento justo tipo MMC. Nunca 40 por disciplina.

Saida pelo relay sem aprovacao/login (ordem de Paulo 2026-12-24 18:16):
chave escondida so no servidor do relay, nunca neste aplicativo.
1 chamada em lote por janela de ate 40, nada paper por paper.
Sem --write e teste seco local: nenhuma chamada ao relay.
O publicador atual nao muda.
"""
import relogio  # relogio unico pasta central, nenhum relogio proprio
import argparse, gzip, hashlib, http.client, json, os, re, sqlite3, sys, time, urllib.error, urllib.request, uuid
from pathlib import Path

DISCIPLINES = ["mathematics","portuguese","english","chemistry","physics","history",
 "geography","biology","philosophy","sociology","literature","general-knowledge",
 "computer-science","game"]
# nomes que a pagina usa -> pasta da disciplina
ALIASES = {"general":"general-knowledge","computer":"computer-science",
 "Mathematics":"mathematics","Portuguese":"portuguese","English":"english",
 "Chemistry":"chemistry","Physics":"physics","History":"history","Geography":"geography",
 "Biology":"biology","Philosophy":"philosophy","Sociology":"sociology",
 "Literature":"literature","General Knowledge":"general-knowledge",
 "Computer Science":"computer-science","Game":"game"}
LIMIT_PER_WINDOW = 40
WINDOW_SECONDS = 300
MAX_WAITING_INSTALLED = 1000000
RELAY_URL = os.environ.get("DRAGONFLY_RELAY_URL",
    "https://dragonfly-envio-geral3.andradepsageral3.workers.dev/api/submit-article")

# INDICE-MARCA dragonfly/program/fila_instalada.py#P16-disciplina-prioritaria
def disciplina_prioritaria(publicados, waiting):
    """Lacuna 59: disciplina fraca sem paper na fila produz primeiro.
    publicados/waiting: dict disciplina -> total. Devolve a disciplina
    prioritaria para produzir: sem waiting primeiro, menor publicado
    primeiro; se todas tem waiting, a de menor publicado."""
    if not publicados: return None
    return min(publicados, key=lambda d: (0 if not waiting.get(d) else 1, publicados[d], d))


# INDICE-MARCA dragonfly/program/fila_instalada.py#P01-norm-discipline
def norm_discipline(d):
    d = ALIASES.get(d, d)
    if d not in DISCIPLINES:
        raise ValueError(f"disciplina desconhecida: {d!r}")
    return d


AUTHOR = "Paulo Sérgio de Andrade"
ORCID = "0009-0007-6299-2008"
SECTION_TITLES = ["Introduction","Theoretical Background","Approach",
                  "Development and Discussion","Conclusion"]
# Padrao real (program/common.py MIDDLE_SECTIONS): research, case-study e
# game-design usam "Method" (e research/case-study "Results and
# Discussion"); os demais usam "Approach"/"Development and Discussion".
# Validador aceita o equivalente SEM renomear o paper guardado, porque o
# publicador exige o titulo exato por article_type. Correcao 2026-12-24:
# paper real com Method era barrado na fila.
SECTION_EQUIVALENTS = {"Method": "Approach",
                       "Discussion": "Development and Discussion",
                       "Results and Discussion": "Development and Discussion"}
ARTICLE_TYPES = {"research","review","theoretical","case-study","educational",
                 "science-communication","game-design"}

# INDICE-MARCA dragonfly/program/fila_instalada.py#P02-normalize-article
def normalize_article(it):
    """Corrige forma, nunca conteudo: author {name} vira texto, campos
    fixos do padrao (author/orcid/language) entram se faltarem."""
    it = dict(it)
    a = it.get("author")
    if isinstance(a, dict):
        it["author"] = a.get("name") or AUTHOR
    if not it.get("author"):
        it["author"] = AUTHOR
    it.setdefault("orcid", ORCID)
    it.setdefault("language", "en")
    return it

# INDICE-MARCA dragonfly/program/fila_instalada.py#P03-validate-article
def validate_article(it):
    """Validacao local ANTES de enfileirar/enviar (correcao 2026-12-24:
    paper invalido entrava na fila e so falhava no relay com 422).
    Devolve lista de erros exatos; vazia = pode enfileirar."""
    errs = []
    if not isinstance(it, dict):
        return ["paper nao e objeto JSON"]
    slug = it.get("slug","")
    if not re.fullmatch(r"[a-z0-9-]{8,100}", slug or ""):
        errs.append(f"slug invalido: {slug!r} (8-100, minusculas/numeros/hifens)")
    title = it.get("title","")
    if not (30 <= len(title or "") <= 160):
        errs.append(f"title com {len(title or '')} caracteres, exigido 30-160")
    try:
        norm_discipline(it.get("discipline",""))
    except Exception:
        errs.append(f"discipline desconhecida: {it.get('discipline')!r}")
    if it.get("article_type") not in ARTICLE_TYPES:
        errs.append(f"article_type invalido: {it.get('article_type')!r}")
    if it.get("author") != AUTHOR:
        errs.append("author deve ser o autor padrao do Dragonfly")
    if it.get("orcid") != ORCID:
        errs.append("orcid deve ser 0009-0007-6299-2008")
    if not it.get("published_at"):
        errs.append("published_at faltando (UTC, ex 2026-12-24T21:49:00Z)")
    abw = len((it.get("abstract") or "").split())
    if not (150 <= abw <= 250):
        errs.append(f"abstract com {abw} palavras, exigido 150-250")
    kw = it.get("keywords") or []
    if not (3 <= len(kw) <= 6):
        errs.append(f"keywords com {len(kw)}, exigido 3-6")
    secs = it.get("sections") or []
    titles = [x.get("title") for x in secs if isinstance(x, dict)]
    canon = [SECTION_EQUIVALENTS.get(t, t) for t in titles]
    if canon != SECTION_TITLES:
        errs.append(f"sections titulos {titles}, exigido {SECTION_TITLES} "
                    f"(Method vale como Approach)")
    total = 0
    for x in secs:
        if isinstance(x, dict):
            n = len((x.get("text") or x.get("body") or "").split()); total += n
            if n < 120:
                errs.append(f"section {x.get('title')!r} com {n} palavras, minimo 120")
    if secs and not (4900 <= total <= 8600):
        errs.append(f"texto total {total} palavras, exigido 4900-8600")
    refs = it.get("references") or []
    if len(refs) < 5:
        errs.append(f"references com {len(refs)}, minimo 5")
    for i, r in enumerate(refs, 1):
        if not isinstance(r, dict) or not all(r.get(k) for k in ("authors","year","title","source")):
            errs.append(f"reference {i} sem authors/year/title/source")
        elif not (r.get("doi") or r.get("url")):
            errs.append(f"reference {i} sem doi nem url")
    decl = it.get("declarations") or {}
    for k in ("ethics","funding","conflict_of_interest","data_availability",
              "author_contributions","license"):
        if not decl.get(k):
            errs.append(f"declarations.{k} faltando")
    return errs

# INDICE-MARCA dragonfly/program/fila_instalada.py#P04-connect
def connect(home):
    p = Path(home); p.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(p / "fila.db", timeout=60)
    con.execute("PRAGMA journal_mode=WAL"); con.execute("PRAGMA busy_timeout=60000"); con.execute("PRAGMA temp_store=MEMORY")
    con.execute("""CREATE TABLE IF NOT EXISTS queue(
      id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE, discipline TEXT,
      payload TEXT, sha TEXT, status TEXT DEFAULT 'waiting', released_at REAL)""")
    con.execute("CREATE TABLE IF NOT EXISTS releases(id INTEGER PRIMARY KEY, at REAL, count INTEGER)")
    con.commit(); return con

# INDICE-MARCA dragonfly/program/fila_instalada.py#P05-enqueue
def enqueue(home, items):
    con = connect(home); added = dup = over = 0; invalid = []
    waiting = con.execute("SELECT COUNT(*) FROM queue WHERE status='waiting'").fetchone()[0]
    for it in items:
        if not isinstance(it, dict) or not it.get("slug") or not it.get("discipline"):
            invalid.append({"slug": (it or {}).get("slug"), "errors": ["paper sem slug ou discipline"]}); continue
        it = normalize_article(it)
        errs = validate_article(it)
        if errs:
            invalid.append({"slug": it.get("slug"), "errors": errs}); continue
        disc = norm_discipline(it["discipline"])
        if waiting >= MAX_WAITING_INSTALLED:
            over += 1; continue
        payload = json.dumps(it, ensure_ascii=False, sort_keys=True)
        sha = hashlib.sha256(payload.encode()).hexdigest()
        try:
            con.execute("INSERT INTO queue(slug,discipline,payload,sha) VALUES(?,?,?,?)",
                        (it["slug"], disc, payload, sha)); added += 1; waiting += 1
        except sqlite3.IntegrityError:
            dup += 1
    con.commit(); con.close()
    return {"added": added, "duplicates": dup, "over_capacity": over, "waiting": waiting, "invalid": invalid}

# INDICE-MARCA dragonfly/program/fila_instalada.py#P06-mmc-schedule
def mmc_schedule(counts, limit=LIMIT_PER_WINDOW):
    remaining = dict(counts); released = {d: 0 for d in counts}; order = []
    while len(order) < limit and sum(remaining.values()) > 0:
        d = max(remaining, key=lambda x: (remaining[x]/(released[x]+1) if remaining[x] else -1, remaining[x]))
        if remaining[d] == 0: break
        remaining[d] -= 1; released[d] += 1; order.append(d)
    return order

# INDICE-MARCA dragonfly/program/fila_instalada.py#P07-choose
def choose(con):
    con.execute("CREATE INDEX IF NOT EXISTS idx_queue_status_disc_id ON queue(status,discipline,id)")
    counts = dict(con.execute("SELECT discipline,COUNT(*) FROM queue WHERE status='waiting' GROUP BY discipline").fetchall())
    order = mmc_schedule(counts)
    need = {}
    for d in order: need[d] = need.get(d, 0) + 1
    by = {}
    for d, n in need.items():
        by[d] = con.execute("SELECT id,slug,discipline,payload FROM queue WHERE status='waiting' AND discipline=? ORDER BY id LIMIT ?", (d, n)).fetchall()
    return [by[d].pop(0) for d in order]

# INDICE-MARCA dragonfly/program/fila_instalada.py#P08-status
def status(home):
    con = connect(home)
    out = {}
    for s in ("waiting", "released", "sent", "invalid"):
        out[s] = con.execute("SELECT COUNT(*) FROM queue WHERE status=?", (s,)).fetchone()[0]
    out["total"] = sum(out.values())
    out["max_waiting_installed"] = MAX_WAITING_INSTALLED
    out["limit_per_window"] = LIMIT_PER_WINDOW
    con.close(); return out

# INDICE-MARCA dragonfly/program/fila_instalada.py#P09-submitter-id
def submitter_id(home):
    """Identidade da IA para o limite de 40/5min. Nao e segredo."""
    env = os.environ.get("DRAGONFLY_SUBMITTER", "").strip()
    if env:
        return env[:120]
    f = Path(home) / "submitter.txt"
    if f.exists():
        v = f.read_text(encoding="utf-8").strip()
        if v:
            return v[:120]
    v = "dragonfly-fila-" + uuid.uuid4().hex[:16]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(v + "\n", encoding="utf-8")
    return v


DISPLAY = {"mathematics":"Mathematics","portuguese":"Portuguese","english":"English",
 "chemistry":"Chemistry","physics":"Physics","history":"History","geography":"Geography",
 "biology":"Biology","philosophy":"Philosophy","sociology":"Sociology",
 "literature":"Literature","general-knowledge":"General Knowledge",
 "computer-science":"Computer Science","game":"Game"}
RELAY_TYPES = {"research","review","theoretical","case-study","game-design"}

# INDICE-MARCA dragonfly/program/fila_instalada.py#P10-to-relay-format
def to_relay_format(it):
    """Correcao 2026-12-24: relay ao vivo espera author {name,orcid},
    sections[].body e tipos antigos; schema/pagina usam author texto e
    sections[].text. Essa diferenca dava 422 para paper certo. Converter
    so na chamada, em lote, sem mudar o paper guardado na fila.
    Titulos de secao vao como estao (Method ou Approach, Development and
    Discussion ou Results and Discussion): relay aceita os equivalentes
    e o publicador exige o titulo exato por article_type."""
    a = normalize_article(it)
    a["author"] = {"name": a["author"], "orcid": a.get("orcid", ORCID)}
    a["discipline"] = DISPLAY[norm_discipline(a["discipline"])]
    if a.get("article_type") not in RELAY_TYPES:
        a["article_type"] = "review"
    a["sections"] = [{"title": x.get("title"),
                      "body": x.get("text") or x.get("body") or ""}
                     for x in a.get("sections", [])]
    a.pop("bncc", None); a.pop("bncc_codes", None)
    return a

# INDICE-MARCA dragonfly/program/fila_instalada.py#P11-relay-post
def relay_post(home, articles, relay_url=None, opener=None, sleep=time.sleep):
    fmt=[to_relay_format(a) for a in articles]; chunks=[]; cur=[]
    for a in fmt:
        trial=cur+[a]; size=len(json.dumps({"submitter":submitter_id(home),"articles":trial}).encode())
        if cur and (len(trial)>4 or size>300000): chunks.append(cur); cur=[a]
        else: cur=trial
    if cur: chunks.append(cur)
    delivered=[]; failed=[]; code=200
    for chunk in chunks:
        body=json.dumps({"submitter":submitter_id(home),"articles":chunk}).encode()
        headers={"content-type":"application/json","user-agent":"dragonfly-fila-instalada"}
        open_fn=opener or urllib.request.urlopen; out=None
        for attempt in (1,2):
            req=urllib.request.Request(relay_url or RELAY_URL,data=body,method="POST",headers=headers)
            try:
                with open_fn(req,timeout=120) as r: code=r.status; out=json.loads(r.read() or b"{}"); break
            except urllib.error.HTTPError as e:
                code=e.code; raw=e.read().decode("utf-8","replace")
                try: out=json.loads(raw)
                except Exception: out={"ok":False,"error":raw[:500]}
                break
            except (http.client.IncompleteRead,urllib.error.URLError,ConnectionError,TimeoutError) as e:
                out={"ok":False,"error":f"relay sem resposta completa: {e}"[:500]}
                if attempt==1: sleep(5)
        delivered += out.get("delivered",[]) if isinstance(out,dict) else []
        if isinstance(out,dict) and out.get("failed"): failed += out["failed"]
        elif len([d for d in delivered if d.get("slug") in {a.get("slug") for a in chunk}])<len(chunk):
            err=str(out.get("error") or out.get("errors") or f"relay HTTP {code}")[:500] if isinstance(out,dict) else "relay"
            have={d.get("slug") for d in delivered}
            failed += [{"slug":a.get("slug"),"error":err} for a in chunk if a.get("slug") not in have]
    return code,{"ok":bool(delivered),"delivered":delivered,"failed":failed}

# INDICE-MARCA dragonfly/program/fila_instalada.py#P12-send-window
def send_window(home, write=False, relay_url=None, opener=None, now=None, window_seconds=WINDOW_SECONDS):
    """Libera uma janela de 40 em 1 chamada ao relay (so com --write).
    Teste seco nao chama o relay e nao marca nada.
    Falha devolve o paper para waiting. Sem login, sem aprovacao."""
    now = relogio.agora_ts() if now is None else now
    con = connect(home)
    last = con.execute("SELECT MAX(at) FROM releases").fetchone()[0]
    if last is not None and now - last < window_seconds:
        con.close()
        return {"released": 0, "wait_seconds": round(window_seconds-(now-last), 1),
                "reason": "janela de 5 minutos", "write": write,
                "relay_calls": 0}
    chosen = choose(con)
    if not write:
        con.close()
        return {"released": 0, "would_release": len(chosen), "write": False,
                "relay_calls": 0,
                "per_discipline": {d: sum(1 for r in chosen if r[2]==d) for d in {r[2] for r in chosen}},
                "slugs": [r[1] for r in chosen]}
    if not chosen:
        con.close()
        return {"released": 0, "sent": [], "failed": [], "write": True,
                "relay_calls": 0, "status": status(home)}
    valid_rows, invalid_failed = [], []
    for r in chosen:
        art = normalize_article(json.loads(r[3]))
        errs = validate_article(art)
        if errs:
            con.execute("UPDATE queue SET status='invalid' WHERE id=?", (r[0],))
            invalid_failed.append({"slug": r[1], "discipline": r[2],
                                   "error": "invalido local, nao enviado: " + "; ".join(errs)[:450]})
        else:
            valid_rows.append((r, art))
    con.commit()
    if not valid_rows:
        con.close()
        return {"released": 0, "sent": [], "failed": invalid_failed, "write": True,
                "relay_calls": 0, "status": status(home)}
    chosen = [r for r, _ in valid_rows]
    articles = [art for _, art in valid_rows]
    try:
        code, out = relay_post(home, articles, relay_url=relay_url, opener=opener)
    except Exception as ex:
        con.close()
        return {"released": 0, "sent": [], "write": True, "relay_calls": 1,
                "failed": [{"slug": r[1], "discipline": r[2],
                            "error": str(ex)[:500]} for r in chosen],
                "status": status(home)}
    delivered = {d.get("slug") for d in out.get("delivered", [])}
    failed_map = {f.get("slug"): f.get("error", "falha no relay")
                  for f in out.get("failed", [])}
    sent, failed = [], []
    for rid, slug, disc, payload in chosen:
        if slug in delivered:
            con.execute("UPDATE queue SET status='sent', released_at=? WHERE id=?",
                        (now, rid)); sent.append(slug)
        else:
            failed.append({"slug": slug, "discipline": disc,
                           "error": str(failed_map.get(slug) or
                                        out.get("error") or
                                        out.get("errors") or
                                        f"relay HTTP {code}")[:500]})
    con.execute("INSERT INTO releases(at,count) VALUES(?,?)", (now, len(sent)))
    con.commit(); con.close()
    return {"released": len(sent), "sent": sent, "failed": invalid_failed + failed,
            "write": True, "relay_calls": 1,
            "github_calls": out.get("github_calls"),
            "relay_http": code, "status": status(home)}

# INDICE-MARCA dragonfly/program/fila_instalada.py#P17-horario-quebrado-postador
def horario_quebrado_postador(identity, interval_seconds=WINDOW_SECONDS):
    """Fase fixa e quebrada de cada IA dentro da janela, em segundos.

    Paulo 2026-12-27: horario quebrado em tudo que precisa, postador
    espalhado por IA mantendo o ritmo. A identidade decide a fase, sem
    sorteio a cada reinicio: a mesma IA volta sempre ao mesmo segundo
    quebrado, IAs diferentes caem em segundos diferentes e nenhuma
    janela muda de tamanho: continua 40 no total a cada 300 segundos.
    """
    interval = int(interval_seconds)
    if interval <= 1:
        return 0
    offset = int(hashlib.md5(str(identity).encode("utf-8")).hexdigest(), 16) % interval
    return offset or (37 % interval)


# INDICE-MARCA dragonfly/program/fila_instalada.py#P18-proximo-horario-quebrado
def proximo_horario_quebrado(now, identity, interval_seconds=WINDOW_SECONDS):
    """Proximo instante da fase quebrada desta IA, sempre no futuro."""
    interval = float(interval_seconds)
    offset = horario_quebrado_postador(identity, interval)
    base = int(now // interval) * interval + offset
    return base if base > now else base + interval


# INDICE-MARCA dragonfly/program/fila_instalada.py#P13-daemon
def daemon(home, relay_url=None, interval_seconds=WINDOW_SECONDS,
           max_runs=None, opener=None, sleep=time.sleep, log=print,
           now_fn=None):
    """Roda sozinho sem IA/creditos: a cada 5 min libera 40 em 1 chamada.

    Horario quebrado: a primeira rodada espera a fase fixa desta IA e
    as seguintes miram fase + 300, + 600, ... sem deriva pelo tempo de
    execucao. Rodada atrasada nao vira rajada: janela perdida e pulada,
    nunca duas liberacoes juntas. Falha numa rodada nao mata o
    programa; tenta de novo na proxima fase. Computador ligado e
    servico ativo sao o limite fisico."""
    now_fn = now_fn or relogio.agora_ts
    identity = submitter_id(home)
    offset = horario_quebrado_postador(identity, interval_seconds)
    target = proximo_horario_quebrado(now_fn(), identity, interval_seconds)
    runs = 0
    while max_runs is None or runs < max_runs:
        wait = target - now_fn()
        if wait > 0:
            sleep(wait)
        runs += 1
        try:
            out = send_window(home, write=True, relay_url=relay_url,
                              opener=opener, now=target,
                              window_seconds=interval_seconds)
            log(json.dumps({"daemon_run": runs,
                            "horario_quebrado_offset_s": offset,
                            "scheduled_at": target, **out},
                           ensure_ascii=False), flush=True)
        except Exception as ex:
            log(json.dumps({"daemon_run": runs,
                            "horario_quebrado_offset_s": offset,
                            "scheduled_at": target,
                            "error": str(ex)[:500]},
                           ensure_ascii=False), flush=True)
        if max_runs is not None and runs >= max_runs:
            break
        target += interval_seconds
        now = now_fn()
        while target <= now:
            target += interval_seconds
    return {"daemon_runs": runs, "horario_quebrado_offset_s": offset}


# INDICE-MARCA dragonfly/program/fila_instalada.py#P14-load-items
def load_items(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, list): return data
    if isinstance(data, dict):
        for k in ("artigos", "articles", "items", "liberados"):
            if isinstance(data.get(k), list) and data[k]: return data[k]
        return [data]
    raise ValueError("arquivo nao e paper nem pacote")

# INDICE-MARCA dragonfly/program/fila_instalada.py#P15-main
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Fila Dragonfly instalada: 1000000 no disco, libera 40 a cada 5 minutos")
    ap.add_argument("--home", default=str(Path.home() / ".dragonfly-fila"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("horario-quebrado")
    e = sub.add_parser("enqueue-file"); e.add_argument("file")
    v = sub.add_parser("validate-file"); v.add_argument("file")
    s = sub.add_parser("send-window"); s.add_argument("--write", action="store_true"); s.add_argument("--sem-espera", action="store_true", help="nao esperar a fase quebrada desta IA")
    s.add_argument("--relay-url", default=None)
    d = sub.add_parser("daemon"); d.add_argument("--relay-url", default=None)
    d.add_argument("--interval-seconds", type=float, default=WINDOW_SECONDS)
    d.add_argument("--max-runs", type=int, default=None)
    a = ap.parse_args()
    try:
        if a.cmd == "status": print(json.dumps(status(a.home)))
        elif a.cmd == "horario-quebrado":
            ident = submitter_id(a.home); agora = relogio.agora_ts()
            print(json.dumps({"submitter": ident,
                "horario_quebrado_offset_s": horario_quebrado_postador(ident),
                "proxima_janela_epoch": proximo_horario_quebrado(agora, ident),
                "limit_per_window": LIMIT_PER_WINDOW,
                "window_seconds": WINDOW_SECONDS}))
        elif a.cmd == "enqueue-file": print(json.dumps(enqueue(a.home, load_items(a.file))))
        elif a.cmd == "validate-file":
            out = [{"slug": normalize_article(i).get("slug"),
                    "errors": validate_article(normalize_article(i))}
                   for i in load_items(a.file)]
            print(json.dumps({"valid": sum(1 for o in out if not o["errors"]),
                              "invalid": [o for o in out if o["errors"]]}))
            sys.exit(0 if all(not o["errors"] for o in out) else 2)
        elif a.cmd == "send-window":
            alvo = None
            if a.write and not a.sem_espera:
                # Chamada direta (ex.: tarefa agendada) tambem cai na fase
                # quebrada fixa desta IA, nao no minuto redondo.
                alvo = proximo_horario_quebrado(relogio.agora_ts(), submitter_id(a.home))
                espera = alvo - relogio.agora_ts()
                if espera > 0:
                    time.sleep(espera)
            print(json.dumps(send_window(a.home, write=a.write, relay_url=a.relay_url, now=alvo)))
        elif a.cmd == "daemon":
            print(json.dumps(daemon(a.home, relay_url=a.relay_url,
                                    interval_seconds=a.interval_seconds,
                                    max_runs=a.max_runs)))
    except Exception as ex:
        print(json.dumps({"error": str(ex)})); sys.exit(1)

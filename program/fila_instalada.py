#!/usr/bin/env python3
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
MAX_WAITING_INSTALLED = 20000
RELAY_URL = os.environ.get("DRAGONFLY_RELAY_URL",
    "https://d-fly-teste-envio.netlify.app/api/submit-article")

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

def connect(home):
    p = Path(home); p.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(p / "fila.db")
    con.execute("""CREATE TABLE IF NOT EXISTS queue(
      id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE, discipline TEXT,
      payload TEXT, sha TEXT, status TEXT DEFAULT 'waiting', released_at REAL)""")
    con.execute("CREATE TABLE IF NOT EXISTS releases(id INTEGER PRIMARY KEY, at REAL, count INTEGER)")
    con.commit(); return con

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

def mmc_schedule(counts, limit=LIMIT_PER_WINDOW):
    remaining = dict(counts); released = {d: 0 for d in counts}; order = []
    while len(order) < limit and sum(remaining.values()) > 0:
        d = max(remaining, key=lambda x: (remaining[x]/(released[x]+1) if remaining[x] else -1, remaining[x]))
        if remaining[d] == 0: break
        remaining[d] -= 1; released[d] += 1; order.append(d)
    return order

def choose(con):
    rows = con.execute("SELECT id,slug,discipline,payload FROM queue WHERE status='waiting' ORDER BY id").fetchall()
    counts = {}
    for r in rows: counts[r[2]] = counts.get(r[2], 0) + 1
    by = {}
    for r in rows: by.setdefault(r[2], []).append(r)
    return [by[d].pop(0) for d in mmc_schedule(counts)]

def status(home):
    con = connect(home)
    out = {}
    for s in ("waiting", "released", "sent", "invalid"):
        out[s] = con.execute("SELECT COUNT(*) FROM queue WHERE status=?", (s,)).fetchone()[0]
    out["total"] = sum(out.values())
    out["max_waiting_installed"] = MAX_WAITING_INSTALLED
    out["limit_per_window"] = LIMIT_PER_WINDOW
    con.close(); return out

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

def relay_post(home, articles, relay_url=None, opener=None, sleep=time.sleep):
    """UMA chamada ao relay com o lote inteiro da janela (ate 40).

    Correcao 2026-12-24 21:00 America/Sao_Paulo, so sem login:
    lote grande vai compactado (gzip) para nao estourar os 2 MB do
    relay (erro 413); leitura incompleta da resposta (IncompleteRead)
    tenta de novo 1 vez o MESMO lote, o relay reconhece repeticao e
    nao duplica. Padrao do paper nao muda: compacta o transporte.
    """
    body = json.dumps({"submitter": submitter_id(home),
                       "articles": [to_relay_format(a) for a in articles]}).encode("utf-8")
    headers = {"content-type": "application/json",
               "user-agent": "dragonfly-fila-instalada"}
    if len(body) > 1500000:
        body = gzip.compress(body, compresslevel=9)
        headers["content-encoding"] = "gzip"
    open_fn = opener or urllib.request.urlopen
    last = None
    for attempt in (1, 2):
        req = urllib.request.Request(relay_url or RELAY_URL, data=body,
                                     method="POST", headers=headers)
        try:
            with open_fn(req, timeout=120) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            try:
                return e.code, json.loads(raw)
            except Exception:
                return e.code, {"ok": False, "error": raw[:500]}
        except (http.client.IncompleteRead, urllib.error.URLError,
                ConnectionError, TimeoutError) as e:
            last = e
            if attempt == 1:
                sleep(5)
    return 0, {"ok": False, "error": f"relay sem resposta completa: {last}"[:500]}

def send_window(home, write=False, relay_url=None, opener=None, now=None, window_seconds=WINDOW_SECONDS):
    """Libera uma janela de 40 em 1 chamada ao relay (so com --write).
    Teste seco nao chama o relay e nao marca nada.
    Falha devolve o paper para waiting. Sem login, sem aprovacao."""
    now = time.time() if now is None else now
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

def daemon(home, relay_url=None, interval_seconds=WINDOW_SECONDS,
           max_runs=None, opener=None, sleep=time.sleep, log=print):
    """Roda sozinho sem IA/creditos: a cada 5 min libera 40 em 1 chamada.
    Falha numa rodada nao mata o programa; tenta de novo na proxima.
    Computador ligado e servico ativo sao o limite fisico."""
    runs = 0
    while max_runs is None or runs < max_runs:
        runs += 1
        try:
            out = send_window(home, write=True, relay_url=relay_url,
                              opener=opener,
                              window_seconds=interval_seconds)
            log(json.dumps({"daemon_run": runs, **out}, ensure_ascii=False),
                flush=True)
        except Exception as ex:
            log(json.dumps({"daemon_run": runs, "error": str(ex)[:500]},
                           ensure_ascii=False), flush=True)
        if max_runs is not None and runs >= max_runs:
            break
        sleep(interval_seconds)
    return {"daemon_runs": runs}


def load_items(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, list): return data
    if isinstance(data, dict):
        for k in ("artigos", "articles", "items", "liberados"):
            if isinstance(data.get(k), list) and data[k]: return data[k]
        return [data]
    raise ValueError("arquivo nao e paper nem pacote")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Fila Dragonfly instalada: 20000 no disco, libera 40 a cada 5 minutos")
    ap.add_argument("--home", default=str(Path.home() / ".dragonfly-fila"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    e = sub.add_parser("enqueue-file"); e.add_argument("file")
    v = sub.add_parser("validate-file"); v.add_argument("file")
    s = sub.add_parser("send-window"); s.add_argument("--write", action="store_true")
    s.add_argument("--relay-url", default=None)
    d = sub.add_parser("daemon"); d.add_argument("--relay-url", default=None)
    d.add_argument("--interval-seconds", type=float, default=WINDOW_SECONDS)
    d.add_argument("--max-runs", type=int, default=None)
    a = ap.parse_args()
    try:
        if a.cmd == "status": print(json.dumps(status(a.home)))
        elif a.cmd == "enqueue-file": print(json.dumps(enqueue(a.home, load_items(a.file))))
        elif a.cmd == "validate-file":
            out = [{"slug": normalize_article(i).get("slug"),
                    "errors": validate_article(normalize_article(i))}
                   for i in load_items(a.file)]
            print(json.dumps({"valid": sum(1 for o in out if not o["errors"]),
                              "invalid": [o for o in out if o["errors"]]}))
            sys.exit(0 if all(not o["errors"] for o in out) else 2)
        elif a.cmd == "send-window":
            print(json.dumps(send_window(a.home, write=a.write, relay_url=a.relay_url)))
        elif a.cmd == "daemon":
            print(json.dumps(daemon(a.home, relay_url=a.relay_url,
                                    interval_seconds=a.interval_seconds,
                                    max_runs=a.max_runs)))
    except Exception as ex:
        print(json.dumps({"error": str(ex)})); sys.exit(1)

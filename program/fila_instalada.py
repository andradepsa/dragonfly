#!/usr/bin/env python3
"""Dragonfly fila instalada na maquina da IA (producao, 2026-12-24).

Ordem de Paulo: no navegador a fila continua 50; instalado na maquina
da IA, a fila fica no disco da IA e guarda ate 20000 papers aguardando.
Liberacao: 50 papers NO TOTAL a cada 5 minutos por IA, somando as 14
disciplinas, escalonamento justo tipo MMC. Nunca 50 por disciplina.

Saida pelo relay sem aprovacao/login (ordem de Paulo 2026-12-24 18:16):
chave escondida so no servidor do relay, nunca neste aplicativo.
1 chamada em lote por janela de ate 50, nada paper por paper.
Sem --write e teste seco local: nenhuma chamada ao relay.
O publicador atual nao muda.
"""
import argparse, hashlib, json, os, sqlite3, sys, time, urllib.error, urllib.request, uuid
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
LIMIT_PER_WINDOW = 50
WINDOW_SECONDS = 300
MAX_WAITING_INSTALLED = 20000
RELAY_URL = os.environ.get("DRAGONFLY_RELAY_URL",
    "https://d-fly-teste-envio.netlify.app/api/submit-article")

def norm_discipline(d):
    d = ALIASES.get(d, d)
    if d not in DISCIPLINES:
        raise ValueError(f"disciplina desconhecida: {d!r}")
    return d

def connect(home):
    p = Path(home); p.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(p / "fila.db")
    con.execute("""CREATE TABLE IF NOT EXISTS queue(
      id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE, discipline TEXT,
      payload TEXT, sha TEXT, status TEXT DEFAULT 'waiting', released_at REAL)""")
    con.execute("CREATE TABLE IF NOT EXISTS releases(id INTEGER PRIMARY KEY, at REAL, count INTEGER)")
    con.commit(); return con

def enqueue(home, items):
    con = connect(home); added = dup = over = 0
    waiting = con.execute("SELECT COUNT(*) FROM queue WHERE status='waiting'").fetchone()[0]
    for it in items:
        if not isinstance(it, dict) or not it.get("slug") or not it.get("discipline"):
            raise ValueError("paper sem slug ou discipline")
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
    return {"added": added, "duplicates": dup, "over_capacity": over, "waiting": waiting}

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
    for s in ("waiting", "released", "sent"):
        out[s] = con.execute("SELECT COUNT(*) FROM queue WHERE status=?", (s,)).fetchone()[0]
    out["total"] = sum(out.values())
    out["max_waiting_installed"] = MAX_WAITING_INSTALLED
    out["limit_per_window"] = LIMIT_PER_WINDOW
    con.close(); return out

def submitter_id(home):
    """Identidade da IA para o limite de 50/5min. Nao e segredo."""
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

def relay_post(home, articles, relay_url=None, opener=None):
    """UMA chamada ao relay com o lote inteiro da janela (ate 50)."""
    body = json.dumps({"submitter": submitter_id(home),
                       "articles": articles}).encode("utf-8")
    req = urllib.request.Request(
        relay_url or RELAY_URL, data=body, method="POST",
        headers={"content-type": "application/json",
                 "user-agent": "dragonfly-fila-instalada"})
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=120) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {"ok": False, "error": raw[:500]}

def send_window(home, write=False, relay_url=None, opener=None, now=None, window_seconds=WINDOW_SECONDS):
    """Libera uma janela de 50 em 1 chamada ao relay (so com --write).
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
    articles = [json.loads(r[3]) for r in chosen]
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
    if sent:
        con.execute("INSERT INTO releases(at,count) VALUES(?,?)", (now, len(sent)))
    con.commit(); con.close()
    return {"released": len(sent), "sent": sent, "failed": failed,
            "write": True, "relay_calls": 1,
            "github_calls": out.get("github_calls"),
            "relay_http": code, "status": status(home)}

def daemon(home, relay_url=None, interval_seconds=WINDOW_SECONDS,
           max_runs=None, opener=None, sleep=time.sleep, log=print):
    """Roda sozinho sem IA/creditos: a cada 5 min libera 50 em 1 chamada.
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
    ap = argparse.ArgumentParser(description="Fila Dragonfly instalada: 20000 no disco, libera 50 a cada 5 minutos")
    ap.add_argument("--home", default=str(Path.home() / ".dragonfly-fila"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    e = sub.add_parser("enqueue-file"); e.add_argument("file")
    s = sub.add_parser("send-window"); s.add_argument("--write", action="store_true")
    s.add_argument("--relay-url", default=None)
    d = sub.add_parser("daemon"); d.add_argument("--relay-url", default=None)
    d.add_argument("--interval-seconds", type=float, default=WINDOW_SECONDS)
    d.add_argument("--max-runs", type=int, default=None)
    a = ap.parse_args()
    try:
        if a.cmd == "status": print(json.dumps(status(a.home)))
        elif a.cmd == "enqueue-file": print(json.dumps(enqueue(a.home, load_items(a.file))))
        elif a.cmd == "send-window":
            print(json.dumps(send_window(a.home, write=a.write, relay_url=a.relay_url)))
        elif a.cmd == "daemon":
            print(json.dumps(daemon(a.home, relay_url=a.relay_url,
                                    interval_seconds=a.interval_seconds,
                                    max_runs=a.max_runs)))
    except Exception as ex:
        print(json.dumps({"error": str(ex)})); sys.exit(1)

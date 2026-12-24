#!/usr/bin/env python3
"""Dragonfly fila instalada na maquina da IA (producao, 2026-12-24).

Ordem de Paulo: no navegador a fila continua 50; instalado na maquina
da IA, a fila fica no disco da IA e guarda ate 20000 papers aguardando.
Liberacao: 50 papers NO TOTAL a cada 5 minutos por IA, somando as 14
disciplinas, escalonamento justo tipo MMC. Nunca 50 por disciplina.

Saida ligada ao envio atual: cada paper liberado e enviado pelo
program/github_direct.py submit <artigo.json> --write (article-inbox da
disciplina no GitHub, sem Cloudflare). Sem --write e teste seco: nada
e enviado e nada sai da fila. O publicador atual nao muda.
"""
import argparse, hashlib, json, sqlite3, subprocess, sys, tempfile, time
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

def send_window(home, write=False, github_direct=None, now=None):
    """Libera uma janela de 50 e envia pelo github_direct (so com --write).
    Teste seco nao marca nada. Falha de envio devolve o paper para waiting."""
    now = time.time() if now is None else now
    con = connect(home)
    last = con.execute("SELECT MAX(at) FROM releases").fetchone()[0]
    if last is not None and now - last < WINDOW_SECONDS:
        con.close()
        return {"released": 0, "wait_seconds": round(WINDOW_SECONDS-(now-last), 1),
                "reason": "janela de 5 minutos", "write": write}
    chosen = choose(con)
    if not write:
        con.close()
        return {"released": 0, "would_release": len(chosen), "write": False,
                "per_discipline": {d: sum(1 for r in chosen if r[2]==d) for d in {r[2] for r in chosen}},
                "slugs": [r[1] for r in chosen]}
    gd = github_direct or str(Path(__file__).parent / "github_direct.py")
    sent, failed = [], []
    for rid, slug, disc, payload in chosen:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            f.write(payload); tmp = f.name
        try:
            r = subprocess.run([sys.executable, gd, "submit", tmp, "--write"],
                               capture_output=True, text=True, timeout=300)
            if r.returncode == 0:
                con.execute("UPDATE queue SET status='sent', released_at=? WHERE id=?", (now, rid))
                sent.append(slug)
            else:
                failed.append({"slug": slug, "discipline": disc,
                               "error": (r.stderr or r.stdout)[-500:]})
        finally:
            Path(tmp).unlink(missing_ok=True)
    if sent:
        con.execute("INSERT INTO releases(at,count) VALUES(?,?)", (now, len(sent)))
    con.commit(); con.close()
    return {"released": len(sent), "sent": sent, "failed": failed, "write": True,
            "status": status(home)}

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
    s.add_argument("--github-direct", default=None)
    a = ap.parse_args()
    try:
        if a.cmd == "status": print(json.dumps(status(a.home)))
        elif a.cmd == "enqueue-file": print(json.dumps(enqueue(a.home, load_items(a.file))))
        elif a.cmd == "send-window":
            print(json.dumps(send_window(a.home, write=a.write, github_direct=a.github_direct)))
    except Exception as ex:
        print(json.dumps({"error": str(ex)})); sys.exit(1)

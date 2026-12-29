#!/usr/bin/env python3
"""Simulacao local do nucleo Worker-Cron (sem rede, sem Cloudflare, sem porta)."""
import sqlite3, time
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE buffer(slug TEXT, code TEXT, state TEXT DEFAULT 'waiting',
  lease_until INTEGER DEFAULT 0, PRIMARY KEY(slug, code));
CREATE TABLE window(id INTEGER PRIMARY KEY, sent INTEGER DEFAULT 0);
""")
def enqueue(slug, code):
    try:
        db.execute("INSERT INTO buffer(slug,code) VALUES(?,?)", (slug, code)); return True
    except sqlite3.IntegrityError:
        return False  # duplicado slug+codigo recusado
def tick(window_id, now, fail_first=False):
    """Um tick do Cron: no maximo 40 por janela, lease, idempotente."""
    db.execute("INSERT OR IGNORE INTO window(id) VALUES(?)", (window_id,))
    sent = db.execute("SELECT sent FROM window WHERE id=?", (window_id,)).fetchone()[0]
    quota = max(0, 40 - sent)
    rows = db.execute(
        "SELECT slug,code FROM buffer WHERE state='waiting' OR "
        "(state='claimed' AND lease_until<?) ORDER BY slug LIMIT ?", (now, quota)).fetchall()
    done = 0
    for i, (slug, code) in enumerate(rows):
        db.execute("UPDATE buffer SET state='claimed',lease_until=? WHERE slug=? AND code=?",
                   (now + 120, slug, code))
        if fail_first and i == 0:  # falha de rede: devolve, sem duplicar, sem contar
            db.execute("UPDATE buffer SET state='waiting',lease_until=0 WHERE slug=? AND code=?",
                       (slug, code)); continue
        db.execute("UPDATE buffer SET state='sent' WHERE slug=? AND code=?", (slug, code))
        done += 1
    db.execute("UPDATE window SET sent=sent+? WHERE id=?", (done, window_id))
    return done

for i in range(100): assert enqueue(f"paper-{i:03d}", f"C{i}")
assert not enqueue("paper-000", "C0"), "duplicado devia recusar"
assert tick(1, 1000) == 40
assert tick(1, 1010) == 0, "tick repetido mesma janela nao pode passar de 40"
# VM morta: ticks seguintes seguem postando do buffer, sem VM e sem tunel
assert tick(2, 1300, fail_first=True) == 39  # 1 falha devolvida
assert tick(3, 1600) == 21                   # 20 restantes + 1 devolvido
left = db.execute("SELECT COUNT(*) FROM buffer WHERE state!='sent'").fetchone()[0]
assert left == 0, left
# lease expirada de tick morto e reivindicavel
enqueue("paper-lease", "CL")
db.execute("UPDATE buffer SET state='claimed',lease_until=10 WHERE slug='paper-lease'")
assert tick(4, 2000) == 1
print("PROVA OK teto40=1 tick_repetido0=1 duplicado_recusado=1 falha_devolve=1 "
      "lease_expira=1 buffer_sem_vm=1 rede=0 porta=0")

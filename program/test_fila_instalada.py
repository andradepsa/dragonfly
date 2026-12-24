#!/usr/bin/env python3
"""Teste/auditoria da fila instalada, fora de producao."""
import json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fila_instalada as F

def paper(i, disc):
    return {"slug": f"teste-fila-{i:05d}", "discipline": disc, "title": "T"*40}

with tempfile.TemporaryDirectory() as td:
    home = f"{td}/dados"
    items = [paper(i, F.DISCIPLINES[i % 14]) for i in range(140)]
    r = F.enqueue(home, items); assert r["added"] == 140, r
    r = F.enqueue(home, items[:10]); assert r["duplicates"] == 10 and r["added"] == 0, r
    # teste seco nao envia nem marca
    r = F.send_window(home, write=False, now=1000.0)
    assert r["would_release"] == 50 and r["released"] == 0, r
    assert F.status(home)["waiting"] == 140
    # envio real contra github_direct falso
    fake = Path(td) / "fake_gd.py"
    fake.write_text("import sys; print('ok', sys.argv[1:])\n")
    r = F.send_window(home, write=True, github_direct=str(fake), now=1000.0)
    assert r["released"] == 50 and not r["failed"], r
    assert F.status(home) == {"waiting": 90, "released": 0, "sent": 50, "total": 140,
                              "max_waiting_installed": 20000, "limit_per_window": 50}
    # janela trava
    r = F.send_window(home, write=True, github_direct=str(fake), now=1060.0)
    assert r["released"] == 0 and r["wait_seconds"] == 240.0, r
    # falha devolve para waiting
    bad = Path(td) / "bad_gd.py"; bad.write_text("import sys; sys.exit(3)\n")
    r = F.send_window(home, write=True, github_direct=str(bad), now=1301.0)
    assert r["released"] == 0 and len(r["failed"]) == 50, r
    assert F.status(home)["waiting"] == 90
    # capacidade 20000
    assert F.MAX_WAITING_INSTALLED == 20000 and F.LIMIT_PER_WINDOW == 50
    # alias da pagina
    assert F.norm_discipline("Game") == "game"
    assert F.norm_discipline("general") == "general-knowledge"
print("OK fila instalada: 140 enfileirados, seco 50, envio 50, trava 240s, falha volta, teto 20000")

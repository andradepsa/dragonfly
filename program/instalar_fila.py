#!/usr/bin/env python3
"""Instalador da fila Dragonfly na maquina da IA (2026-12-24, ordem de Paulo).

Uso, de dentro do repo dragonfly:
  python3 program/instalar_fila.py
Instala em ~/.dragonfly-fila-app, cria o comando dragonfly-fila e a
pasta de dados no disco da IA. Fila instalada guarda ate 20000 papers;
libera 50 no total a cada 5 minutos e envia pelo github_direct atual.
Sem senha, sem servico, sem mexer no publicador.
"""
import argparse, shutil, stat
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--destino", default=str(Path.home() / ".dragonfly-fila-app"))
a = ap.parse_args()
dest = Path(a.destino); dest.mkdir(parents=True, exist_ok=True)
src = Path(__file__).parent
for name in ("fila_instalada.py", "github_direct.py"):
    f = src / name
    if f.exists(): shutil.copy(f, dest / name)
cmd = dest / "dragonfly-fila"
cmd.write_text('#!/bin/sh\nexec python3 "%s/fila_instalada.py" --home "%s/dados" "$@"\n' % (dest, dest))
cmd.chmod(cmd.stat().st_mode | stat.S_IEXEC)
(dest / "dados").mkdir(exist_ok=True)
print(f"Instalado em {dest}")
print(f"Comando: {cmd} status")
print("Enfileirar: dragonfly-fila enqueue-file pacote.json")
print("Enviar janela de 50: dragonfly-fila send-window --write")

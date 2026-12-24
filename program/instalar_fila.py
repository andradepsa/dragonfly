#!/usr/bin/env python3
"""Instalador da fila Dragonfly sem aprovacao/login (2026-12-24, Paulo).

Uso, de dentro do repo dragonfly:
  python3 program/instalar_fila.py

- Instala fila_instalada.py em ~/.dragonfly-fila-app
- Cria o comando dragonfly-fila e a pasta de dados no disco da IA
  (fila instalada guarda ate 20000; libera 50 no total a cada 5 min)
- NAO pede login, NAO pede aprovacao do GitHub, NAO usa gh.
- Envio pelo relay: chave escondida so no servidor do relay,
  nunca neste aplicativo. 1 chamada em lote por janela de ate 50.
"""
import argparse, shutil, stat, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--destino", default=str(Path.home() / ".dragonfly-fila-app"))
    ap.add_argument("--sem-aprovar", action="store_true",
                    help="aceito por compatibilidade; nunca aprova nada")
    a = ap.parse_args()
    dest = Path(a.destino)
    dest.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).parent
    shutil.copy(src / "fila_instalada.py", dest / "fila_instalada.py")
    cmd = dest / "dragonfly-fila"
    cmd.write_text('#!/bin/sh\nexec python3 "%s/fila_instalada.py" '
                   '--home "%s/dados" "$@"\n' % (dest, dest))
    cmd.chmod(cmd.stat().st_mode | stat.S_IEXEC)
    (dest / "dados").mkdir(exist_ok=True)
    r = subprocess.run([str(cmd), "status"], capture_output=True,
                       text=True, timeout=60)
    print(f"Instalado em {dest}")
    print("Sem login. Sem aprovacao do GitHub.")
    print("Status:", (r.stdout or r.stderr).strip()[:300])
    print(f"Comando: {cmd} status")
    print("Enfileirar: dragonfly-fila enqueue-file pacote.json")
    print("Enviar janela de 50 em 1 chamada ao relay: "
          "dragonfly-fila send-window --write")
    return 0 if r.returncode == 0 else 1

if __name__ == "__main__":
    sys.exit(main())

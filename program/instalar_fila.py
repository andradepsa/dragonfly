#!/usr/bin/env python3
"""Instalador da fila Dragonfly com token escondido (2026-12-24, Paulo).

Uso, de dentro do repo dragonfly:
  python3 program/instalar_fila.py

O que faz:
- Instala fila_instalada.py e github_direct.py em ~/.dragonfly-fila-app
- Cria o comando dragonfly-fila e a pasta de dados no disco da IA
  (fila instalada guarda ate 20000; libera 50 no total a cada 5 min)
- Token do GitHub: se a maquina ainda nao tem aprovacao, pede UMA vez
  (gh auth login, codigo de dispositivo, Paulo aprova uma vez).
  O token fica escondido no cofre/config do gh. Nunca e mostrado,
  nunca vai para codigo, pagina, banner, chat ou README.
- Depois da aprovacao unica, qualquer IA nesta maquina envia sem login.
- Confere com auth-check (mostra so o login, nunca o token).
Opcao --sem-aprovar: instala sem pedir aprovacao (para teste).
"""
import argparse, shutil, stat, subprocess, sys
from pathlib import Path


def tem_token(dest):
    r = subprocess.run([sys.executable, str(dest / "github_direct.py"),
                        "auth-check"], capture_output=True, text=True, timeout=60)
    return r.returncode == 0, (r.stdout or r.stderr).strip()[:300]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--destino", default=str(Path.home() / ".dragonfly-fila-app"))
    ap.add_argument("--sem-aprovar", action="store_true",
                    help="nao pedir a aprovacao unica agora (teste)")
    a = ap.parse_args()
    dest = Path(a.destino)
    dest.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).parent
    for name in ("fila_instalada.py", "github_direct.py"):
        f = src / name
        if f.exists():
            shutil.copy(f, dest / name)
    cmd = dest / "dragonfly-fila"
    cmd.write_text('#!/bin/sh\nexec python3 "%s/fila_instalada.py" '
                   '--home "%s/dados" "$@"\n' % (dest, dest))
    cmd.chmod(cmd.stat().st_mode | stat.S_IEXEC)
    (dest / "dados").mkdir(exist_ok=True)
    print(f"Instalado em {dest}")
    ok, info = tem_token(dest)
    if not ok and not a.sem_aprovar:
        print("Aprovacao unica do GitHub nesta maquina (so agora, "
              "depois nenhum envio pede login):")
        subprocess.run(["gh", "auth", "login", "--hostname", "github.com",
                        "--git-protocol", "https",
                        "--scopes", "repo,workflow"])
        ok, info = tem_token(dest)
    print("Token escondido conferido:", "SIM" if ok else "NAO")
    print(info)
    print(f"Comando: {cmd} status")
    print("Enfileirar: dragonfly-fila enqueue-file pacote.json")
    print("Enviar janela de 50 sem login: dragonfly-fila send-window --write")
    return 0 if ok or a.sem_aprovar else 1


if __name__ == "__main__":
    sys.exit(main())

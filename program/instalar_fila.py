#!/usr/bin/env python3
"""Instalador da fila Dragonfly sem aprovacao/login (2026-12-24, Paulo).

Uso, de dentro do repo dragonfly:
  python3 program/instalar_fila.py

- Instala fila_instalada.py em ~/.dragonfly-fila-app
- Cria o comando dragonfly-fila e a pasta de dados no disco da IA
  (fila instalada guarda ate 20000; libera 40 no total a cada 5 min)
- NAO pede login, NAO pede aprovacao do GitHub, NAO usa gh.
- Envio pelo relay: chave escondida so no servidor do relay,
  nunca neste aplicativo. 1 chamada em lote por janela de ate 40.
"""
import argparse, os, platform, shutil, stat, subprocess, sys, urllib.request
from pathlib import Path

def ligar_servico(dest, cmd):
    """Fila roda sozinha sem IA/creditos, computador ligado.
    Linux: servico do usuario com reinicio automatico.
    Windows: tarefa a cada 5 minutos. Falha: arquivo pronto e aviso."""
    sistema = platform.system()
    if sistema == "Windows":
        bat = dest / "dragonfly-fila-5min.bat"
        bat.write_text('@echo off\r\npython "%s\\fila_instalada.py" '
                       '--home "%s\\dados" send-window --write\r\n'
                       % (dest, dest))
        r = subprocess.run(["schtasks", "/Create", "/TN", "DragonflyFila",
                            "/TR", str(bat), "/SC", "MINUTE", "/MO", "5",
                            "/F"], capture_output=True, text=True)
        return ("tarefa Windows a cada 5 min: " +
                ("SIM" if r.returncode == 0 else "NAO, rode " + str(bat)))
    wrapper = dest / "dragonfly-fila-servico.sh"
    wrapper.write_text('#!/bin/sh\nwhile true; do\n  "%s" daemon\n'
                       '  sleep 5\ndone\n' % cmd)
    wrapper.chmod(wrapper.stat().st_mode | stat.S_IEXEC)
    unit_dir = Path.home() / ".config" / "systemd" / "user"
    unit_dir.mkdir(parents=True, exist_ok=True)
    unit = unit_dir / "dragonfly-fila.service"
    unit.write_text("[Unit]\nDescription=Dragonfly fila instalada "
                    "(40 a cada 5 min, sem IA)\nAfter=network-online.target\n"
                    "\n[Service]\nExecStart=%s\nRestart=always\n"
                    "RestartSec=5\n\n[Install]\nWantedBy=default.target\n"
                    % wrapper)
    if shutil.which("systemctl"):
        subprocess.run(["systemctl", "--user", "daemon-reload"],
                       capture_output=True, text=True)
        r = subprocess.run(["systemctl", "--user", "enable", "--now",
                            "dragonfly-fila.service"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return "servico Linux ligado, reinicia sozinho: SIM"
    # Sem systemd do usuario: segundo plano com reinicio pelo wrapper.
    log = open(dest / "daemon.log", "ab")
    proc = subprocess.Popen(["/bin/sh", str(wrapper)], stdout=log,
                            stderr=log, start_new_session=True)
    (dest / "daemon.pid").write_text(str(proc.pid) + "\n")
    return "segundo plano ligado, reinicia sozinho: SIM (pid %d)" % proc.pid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--destino", default=str(Path.home() / ".dragonfly-fila-app"))
    ap.add_argument("--sem-aprovar", action="store_true",
                    help="aceito por compatibilidade; nunca aprova nada")
    ap.add_argument("--sem-servico", action="store_true",
                    help="nao ligar servico em segundo plano (teste)")
    a = ap.parse_args()
    dest = Path(a.destino)
    dest.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).parent
    # Correcao 2026-12-24: copia velha na maquina pedia token/login.
    # Instalador baixa a versao atual publica (sem login) e so usa a
    # local se a rede falhar. Assim atualizar = rodar o instalador.
    atual = None
    try:
        with urllib.request.urlopen(
            "https://raw.githubusercontent.com/andradepsa/dragonfly/main/program/fila_instalada.py",
            timeout=30) as r:
            atual = r.read()
        if b"validate_article" not in atual:
            atual = None
    except Exception:
        atual = None
    if atual:
        (dest / "fila_instalada.py").write_bytes(atual)
        print("Versao atual baixada do GitHub publico, sem login.")
    else:
        shutil.copy(src / "fila_instalada.py", dest / "fila_instalada.py")
        print("Sem rede: instalada a copia local junto do instalador.")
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
    print("Enviar janela de 40 em 1 chamada ao relay: "
          "dragonfly-fila send-window --write")
    if a.sem_servico:
        print("Servico em segundo plano: nao ligado (teste)")
    else:
        print(ligar_servico(dest, cmd))
        print("Creditos da IA acabarem nao para a fila: programa roda "
              "sozinho a cada 5 minutos, computador ligado.")
    return 0 if r.returncode == 0 else 1

if __name__ == "__main__":
    sys.exit(main())

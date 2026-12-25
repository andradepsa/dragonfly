#!/usr/bin/env python3
"""Trava anti-rajada de dispatch (Paulo, 2026-12-25).

Antes de chamar sync-central/sync-data, olha as rodadas recentes do
workflow destino: se alguma esta esperando/rodando, ou se a mais nova
comecou ha menos de 5 minutos, NAO chama de novo. A proxima publicacao
(ou o schedule de 5 min do sync-data) chama quando a trava liberar.
Sem isso, cada disciplina que publicava disparava os dois syncs e a
rajada gastava o limite diario gratuito (100 mil/dia) da Cloudflare.

Uso: dispatch_gate.py REPO WORKFLOW [--min-interval 300] [--jitter-max 30]
Token em CENTRAL_SYNC_TOKEN. Sempre sai 0: paper ja publicado, aviso
falhando nao pode derrubar a rodada.
"""
import argparse
import datetime
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

ACTIVE = {"queued", "in_progress", "pending", "waiting", "requested"}


def parse_time(value):
    return datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))


def decide(runs, now, min_interval):
    """(chamar?, motivo). runs: lista da API, mais nova primeiro."""
    for run in runs:
        if run.get("status") in ACTIVE:
            return False, f"rodada {run.get('id')} {run.get('status')}"
    if runs:
        age = (now - parse_time(runs[0]["created_at"])).total_seconds()
        if age < min_interval:
            return False, f"rodada mais nova ha {int(age)}s (< {min_interval}s)"
    return True, "nenhuma rodada esperando/rodando/recente"


def api(method, url, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        return exc.code, {}
    except Exception as exc:  # rede fora: nao chama, proxima rodada tenta
        print(f"[trava] erro de rede {exc!r}")
        return 0, {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("workflow")
    ap.add_argument("--min-interval", type=int, default=300)
    ap.add_argument("--jitter-max", type=int, default=30)
    args = ap.parse_args()
    token = os.environ.get("CENTRAL_SYNC_TOKEN", "")
    if not token:
        print("[trava] NAO CHAMOU: CENTRAL_SYNC_TOKEN vazio")
        return 0
    # Espalha disciplinas que terminam juntas, para nao passarem todas
    # pela trava no mesmo segundo.
    if args.jitter_max > 0:
        time.sleep(random.uniform(0, args.jitter_max))
    base = f"https://api.github.com/repos/{args.repo}/actions/workflows/{args.workflow}"
    code, data = api("GET", f"{base}/runs?per_page=5", token)
    if code != 200:
        print(f"[trava] NAO CHAMOU {args.repo}/{args.workflow}: "
              f"leitura das rodadas http={code}, sem prova nao dispara")
        return 0
    now = datetime.datetime.now(datetime.timezone.utc)
    call, reason = decide(data.get("workflow_runs", []), now, args.min_interval)
    if not call:
        print(f"[trava] NAO CHAMOU {args.repo}/{args.workflow}: {reason}")
        return 0
    code, _ = api("POST", f"{base}/dispatches", token, {"ref": "main"})
    print(f"[trava] CHAMOU {args.repo}/{args.workflow}: {reason}; http={code}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

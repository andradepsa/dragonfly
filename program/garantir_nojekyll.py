#!/usr/bin/env python3
"""Garante .nojekyll no central, no fly e nas 14 disciplinas Dragonfly.

Sem .nojekyll o GitHub Pages roda Jekyll no repo gigante, atrasa ou
nao publica, e artigo ja no repo responde 404 (caso last-swap Game e
antikythera History, 2026-12-26).

Uso:
  python3 program/garantir_nojekyll.py            # confere e corrige faltantes
  python3 program/garantir_nojekyll.py --check    # so confere, sai 1 se faltar
  python3 program/garantir_nojekyll.py --self-test

Correcao usa a API de conteudo do GitHub com GITHUB_TOKEN (Actions ou
ambiente). Sem token, --check le repos publicos; corrigir exige token
com escrita nos repos. Um commit por repo corrigido, nada duplicado:
repo que ja tem .nojekyll nao e tocado.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = "andradepsa"
REPOS = [
    "dragonfly",  # central
    "fly",
    "dragonfly-mathematics",
    "dragonfly-portuguese",
    "dragonfly-english",
    "dragonfly-chemistry",
    "dragonfly-physics",
    "dragonfly-history",
    "dragonfly-geography",
    "dragonfly-biology",
    "dragonfly-philosophy",
    "dragonfly-sociology",
    "dragonfly-literature",
    "dragonfly-general-knowledge",
    "dragonfly-computer-science",
    "dragonfly-game",
]
PATH = ".nojekyll"
API = "https://api.github.com"


def request(method, url, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, {}


def has_nojekyll(repo, token, transport=request):
    status, _ = transport(
        "GET", f"{API}/repos/{OWNER}/{repo}/contents/{PATH}", token)
    return status == 200


def create_nojekyll(repo, token, transport=request):
    payload = {
        "message": "fix: add .nojekyll so GitHub Pages serves files directly",
        "content": base64.b64encode(b"\n").decode(),
        "branch": "main",
    }
    status, body = transport(
        "PUT", f"{API}/repos/{OWNER}/{repo}/contents/{PATH}", token, payload)
    commit = (body.get("commit") or {}).get("sha", "")
    return status in (200, 201), commit


def run(token, check_only=False, transport=request):
    ok, fixed, missing, failed = [], [], [], []
    for repo in REPOS:
        if has_nojekyll(repo, token, transport):
            ok.append(repo)
            print(f"OK      {repo}")
            continue
        if check_only:
            missing.append(repo)
            print(f"FALTA   {repo}")
            continue
        done, commit = create_nojekyll(repo, token, transport)
        if done:
            fixed.append(repo)
            print(f"CORRIGI {repo} commit {commit[:12]}")
        else:
            failed.append(repo)
            print(f"FALHOU  {repo} (token sem escrita?)")
    print(f"total {len(REPOS)} ok {len(ok)} corrigidos {len(fixed)} "
          f"faltando {len(missing)} falhou {len(failed)}")
    return 1 if (missing or failed) else 0


def self_test():
    state = {r: True for r in REPOS}
    state["fly"] = False
    state["dragonfly-game"] = False
    created = []

    def fake(method, url, token, payload=None):
        repo = url.split("/repos/")[1].split("/")[1]
        if method == "GET":
            return (200, {}) if state[repo] else (404, {})
        state[repo] = True
        created.append(repo)
        return 201, {"commit": {"sha": "abc123def456"}}

    assert run("x", transport=fake) == 0
    assert created == ["fly", "dragonfly-game"], created
    created.clear()
    assert run("x", transport=fake) == 0  # segunda rodada: nada a fazer
    assert created == []
    state["dragonfly"] = False
    assert run("x", check_only=True, transport=fake) == 1
    print("self-test verde: corrige faltante, nao duplica, check acusa")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    token = os.environ.get("GITHUB_TOKEN", "")
    if not args.check and not token:
        print("sem GITHUB_TOKEN: so confere (use --check ou defina o token)")
        return run("", check_only=True)
    return run(token, check_only=args.check)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/hd_tabelinha.py | TOP 22 estatisticas e HD | Auditor confere pelo TOP
# Resumo: tabelinha HD central e 14 disciplinas, limite 1 GB.
# Partes e funcoes, linha exata:
#   status linha 0121
#   row linha 0132
#   fetch_size_kb linha 0148
#   collect linha 0159
#   table linha 0170
#   self_test linha 0187
#   main linha 0200
# Entrada: tamanho dos repos pela API GitHub.
# Saida: tabela HD e pagina hd.
# Quem chama: manual ou pagina HD, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 65 | dragonfly/program/hd_tabelinha.py | TOP 9 e 22 | estado: usado
# Resumo: mede tamanho das pastas de 1 GB
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P01-status | parte status | linha 0121
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P02-row | parte row | linha 0132
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P03-fetch-size-kb | parte fetch_size_kb | linha 0148
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P04-collect | parte collect | linha 0159
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P05-table | parte table | linha 0170
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P06-self-test | parte self_test | linha 0187
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P07-main | parte main | linha 0200
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P08-main | parte main | linha 0225
#   entrada: API GitHub tamanho repo | saida: tabelinha HD | quem chama: manual e pagina HD
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 22, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Tabelinha HD Dragonfly: central + 14 disciplinas, limite 1 GB por repo.

Le o tamanho de cada repo publico pela API do GitHub (campo `size`, em KB)
e mostra quanto do limite de volume de 1.000.000.000 bytes ja foi usado.
Serve para saber a hora de criar o proximo volume antes de estourar.

Uso:
  python3 program/hd_tabelinha.py            # tabelinha markdown
  python3 program/hd_tabelinha.py --json     # JSON (para programa/workflow)
  python3 program/hd_tabelinha.py --check    # sai 1 se algum repo >= 100%
  python3 program/hd_tabelinha.py --self-test

Sem token le repos publicos (limite da API sem login). Com GITHUB_TOKEN
no ambiente (Actions), usa o token so para leitura. Nada e escrito.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = "andradepsa"
LIMIT_BYTES = 1_000_000_000  # 1 GB, limite de volume Dragonfly
REPOS = [
    ("Central (ativo)", "dragonfly-2"),
    ("Mathematics", "dragonfly-mathematics"),
    ("Portuguese", "dragonfly-portuguese"),
    ("English", "dragonfly-english"),
    ("Chemistry", "dragonfly-chemistry"),
    ("Physics", "dragonfly-physics"),
    ("History", "dragonfly-history"),
    ("Geography", "dragonfly-geography"),
    ("Biology", "dragonfly-biology-2"),
    ("Philosophy", "dragonfly-philosophy"),
    ("Sociology", "dragonfly-sociology"),
    ("Literature", "dragonfly-literature"),
    ("General Knowledge", "dragonfly-general-knowledge"),
    ("Computer Science", "dragonfly-computer-science"),
    ("Game", "dragonfly-game"),
    ("Resolvedor", "dragonfly-resolver"),
]
API = "https://api.github.com"


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P01-status
def status(pct):
    if pct >= 100:
        return "ESTOURADO - criar volume"
    if pct >= 95:
        return "CRIAR VOLUME"
    if pct >= 80:
        return "ATENCAO"
    return "OK"


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P02-row
def row(name, repo, size_kb):
    size_bytes = int(size_kb) * 1024
    pct = size_bytes / LIMIT_BYTES * 100
    return {
        "name": name,
        "repo": f"{OWNER}/{repo}",
        "size_kb": int(size_kb),
        "size_mb": round(size_bytes / 1_000_000, 1),
        "limit_gb": 1.0,
        "pct": round(pct, 2),
        "free_mb": round((LIMIT_BYTES - size_bytes) / 1_000_000, 1),
        "status": status(pct),
    }


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P03-fetch-size-kb
def fetch_size_kb(repo, token):
    req = urllib.request.Request(f"{API}/repos/{OWNER}/{repo}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())["size"]


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P04-collect
def collect(token, fetch=fetch_size_kb):
    rows, errors = [], []
    for name, repo in REPOS:
        try:
            rows.append(row(name, repo, fetch(repo, token)))
        except (urllib.error.URLError, KeyError, ValueError) as e:
            errors.append({"repo": f"{OWNER}/{repo}", "error": str(e)})
    return rows, errors


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P05-table
def table(rows):
    lines = [
        "| Repo | Tamanho | Limite | Usado | Livre | Estado |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['name']} (`{r['repo']}`) | {r['size_mb']:.1f} MB "
            f"| 1 GB | {r['pct']:.2f}% | {r['free_mb']:.1f} MB | {r['status']} |"
        )
    total_mb = sum(r["size_mb"] for r in rows)
    lines.append(f"| **Total central+14+resolvedor** | **{total_mb:.1f} MB** | **16 GB** "
                 f"| **{total_mb / 160:.2f}%** | | |")
    return "\n".join(lines)


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P06-self-test
def self_test():
    fake = {repo: 500_000 for _, repo in REPOS}  # ~51,2% cada
    fake["dragonfly-2"]=0
    fake["dragonfly-game"] = 1_000_000          # 102,4% estourado
    rows, errors = collect(None, fetch=lambda repo, token: fake[repo])
    assert not errors and len(rows) == 16, (rows, errors)
    assert rows[0]["pct"] == 0.0 and rows[1]["pct"] == 51.2 and rows[0]["status"] == "OK", rows[0]
    game=[r for r in rows if r["repo"].endswith("dragonfly-game")][0]
    assert game["pct"] == 102.4 and "ESTOURADO" in game["status"], game
    assert "Total central+14+resolvedor" in table(rows)
    print("self-test OK: 16 repos, % e estados conferidos")
    return 0


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P07-main
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="sai 1 se algum repo estiver >= 100%% do limite")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    rows, errors = collect(os.environ.get("GITHUB_TOKEN"))
    if args.json:
        print(json.dumps({"limit_bytes": LIMIT_BYTES, "repos": rows,
                          "errors": errors}, ensure_ascii=False, indent=2))
    else:
        print(table(rows))
        for e in errors:
            print(f"ERRO {e['repo']}: {e['error']}", file=sys.stderr)
    if errors:
        return 2
    if args.check and any(r["pct"] >= 100 for r in rows):
        return 1
    return 0


# INDICE-MARCA dragonfly/program/hd_tabelinha.py#P08-main
if __name__ == "__main__":
    sys.exit(main())

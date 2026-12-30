#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/forward_inbox.py | TOP 9 e 12 virada e publicador | Auditor confere pelo TOP
# Resumo: encaminha inbox para pasta ativa de 1 GB.
# Partes e funcoes, linha exata:
#   out linha 0095
#   fetch_volumes linha 0104
#   api linha 0120
#   forward_file linha 0136
#   decide linha 0160
#   main linha 0174
# Entrada: article-inbox.
# Saida: paper na pasta ativa.
# Quem chama: publish-articles.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 57 | dragonfly/program/forward_inbox.py | TOP 9 e 12 | estado: usado
# Resumo: encaminha inbox para pasta ativa 1 GB
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/forward_inbox.py#P01-out | parte out | linha 0095
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P02-fetch-volumes | parte fetch_volumes | linha 0104
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P03-api | parte api | linha 0120
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P04-forward-file | parte forward_file | linha 0136
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P05-decide | parte decide | linha 0160
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P06-main | parte main | linha 0174
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/forward_inbox.py#P07-main | parte main | linha 0212
#   entrada: inbox pasta cheia | saida: inbox pasta ativa | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9 e 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly volume forwarding (Paulo 2026-12-26 17:10 America/Sao_Paulo,
andradepsageral2@gmail.com).

Old deployed Workers still send every paper to the volume-1 repository
(dragonfly-<discipline>), because they never read volumes.json. This
program runs inside the central reusable publish workflow, BEFORE any
publishing: it reads the ACTIVE volume from the central volumes.json and,
when this repository is no longer the active one, forwards every
article-inbox/*.json to the active repository, confirms each file landed
there, and only then removes the local copy. Nothing is ever published
into a full volume, nothing is deleted before the destination confirms,
and a failure leaves the inbox untouched with the exact error.

When this repository IS the active volume, it changes nothing and the
normal publishing proceeds. Central (no discipline in config.json) is
never forwarded.
"""
import relogio  # relogio unico pasta central, nenhum relogio proprio
import base64, json, os, pathlib, sys, time, urllib.request, urllib.error

ROOT = pathlib.Path(os.environ.get("DRAGONFLY_ROOT", ".")).resolve()
OWNER = "andradepsa"
VOLUMES_URL = "https://raw.githubusercontent.com/andradepsa/dragonfly/main/volumes.json"


# INDICE-MARCA dragonfly/program/forward_inbox.py#P01-out
def out(forwarded):
    p = os.environ.get("GITHUB_OUTPUT")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write(f"forwarded={'true' if forwarded else 'false'}\n")
    print(f"forwarded={'true' if forwarded else 'false'}")


# INDICE-MARCA dragonfly/program/forward_inbox.py#P02-fetch-volumes
def fetch_volumes():
    last = None
    for i in range(3):
        try:
            req = urllib.request.Request(
                VOLUMES_URL + f"?t={int(relogio.agora_ts())}",
                headers={"user-agent": "dragonfly-volume-forwarding"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # exact error kept, inbox untouched
            last = e
            time.sleep(2 * (i + 1))
    raise SystemExit(f"ERRO virada: nao consegui ler volumes.json central: {last}; inbox intacta, nada publicado na pasta cheia")


# INDICE-MARCA dragonfly/program/forward_inbox.py#P03-api
def api(method, path, token, body=None):
    req = urllib.request.Request(
        "https://api.github.com" + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"authorization": f"Bearer {token}",
                 "accept": "application/vnd.github+json",
                 "content-type": "application/json",
                 "user-agent": "dragonfly-volume-forwarding"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")


# INDICE-MARCA dragonfly/program/forward_inbox.py#P04-forward-file
def forward_file(token, dest_repo, name, content_bytes):
    path = f"/repos/{OWNER}/{dest_repo}/contents/article-inbox/{name}"
    status, cur = api("GET", path, token)
    if status == 200:
        existing = base64.b64decode(cur.get("content", ""))
        if existing == content_bytes:
            print(f"ja estava no destino, sem duplicar: {dest_repo}/article-inbox/{name}")
            return
        raise SystemExit(f"ERRO virada: {dest_repo}/article-inbox/{name} ja existe com conteudo diferente; inbox local intacta")
    if status != 404:
        raise SystemExit(f"ERRO virada: consultar destino {dest_repo}/{name} deu HTTP {status}: {str(cur)[:300]}; inbox local intacta")
    status, resp = api("PUT", path, token, {
        "message": f"article-inbox: {name} encaminhado da pasta cheia para o volume ativo [virada 1GB]",
        "content": base64.b64encode(content_bytes).decode()})
    if status not in (200, 201):
        raise SystemExit(f"ERRO virada: gravar {dest_repo}/article-inbox/{name} deu HTTP {status}: {str(resp)[:300]}; inbox local intacta")
    # confirm landed before any local removal
    status, cur = api("GET", path, token)
    if status != 200 or base64.b64decode(cur.get("content", "")) != content_bytes:
        raise SystemExit(f"ERRO virada: confirmacao de {dest_repo}/article-inbox/{name} falhou HTTP {status}; inbox local intacta")
    print(f"encaminhado e confirmado: {name} -> {dest_repo}/article-inbox/{name}")


# INDICE-MARCA dragonfly/program/forward_inbox.py#P05-decide
def decide(current_repo, discipline, volumes):
    """Pure decision, unit-tested: returns active repo or None (publish here)."""
    if not discipline:
        return None
    entry = (volumes.get("disciplines") or {}).get(discipline)
    if not entry:
        raise SystemExit(f"ERRO virada: disciplina {discipline!r} fora do volumes.json central; inbox intacta")
    active = entry.get("active")
    if not active:
        raise SystemExit(f"ERRO virada: volumes.json sem active para {discipline}; inbox intacta")
    return None if active == current_repo else active


# INDICE-MARCA dragonfly/program/forward_inbox.py#P06-main
def main():
    cfg = {}
    cfg_path = ROOT / "config.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    discipline = cfg.get("discipline")
    current = (os.environ.get("GITHUB_REPOSITORY", "").split("/")[-1]
               or cfg.get("repository") or ROOT.name)
    if not discipline:
        print("central/sem disciplina: sem encaminhamento, fluxo normal")
        out(False)
        return 0
    volumes = fetch_volumes()
    active = decide(current, discipline, volumes)
    if active is None:
        print(f"{current} e o volume ativo de {discipline}: fluxo normal, nada muda")
        out(False)
        return 0
    inbox = sorted((ROOT / "article-inbox").glob("*.json"))
    print(f"VIRADA: {current} nao e mais o ativo de {discipline}; ativo={active}; inbox={len(inbox)} paper(s)")
    if not inbox:
        out(True)  # nothing to publish here, skip publishing in the full volume
        return 0
    token = (os.environ.get("DRAGONFLY_VOLUME_TOKEN")
             or os.environ.get("CENTRAL_SYNC_TOKEN")
             or os.environ.get("GH_TOKEN") or "")
    if not token:
        raise SystemExit("ERRO virada: sem token para encaminhar (CENTRAL_SYNC_TOKEN/DRAGONFLY_VOLUME_TOKEN); inbox intacta, nada publicado na pasta cheia")
    for f in inbox:
        forward_file(token, active, f.name, f.read_bytes())
    for f in inbox:  # only after every destination confirmation
        f.unlink()
    print(f"virada completa: {len(inbox)} paper(s) no volume ativo {active}, inbox local limpa")
    out(True)
    return 0


# INDICE-MARCA dragonfly/program/forward_inbox.py#P07-main
if __name__ == "__main__":
    raise SystemExit(main())

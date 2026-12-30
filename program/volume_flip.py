#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/volume_flip.py | TOP 9 volume 1 GB | Auditor confere pelo TOP
# Resumo: cria pasta nova e vira volume ao bater 1 GB.
# Partes e funcoes, linha exata:
#   entries linha 0158
#   vol_num linha 0165
#   flip linha 0171
#   token linha 0197
#   api linha 0204
#   get_file linha 0223
#   put_file linha 0231
#   plan_files linha 0253
#   ensure_repo linha 0298
#   update_projects linha 0347
#   real_sizes linha 0382
#   test linha 0394
#   main linha 0423
# Entrada: volumes.json e tamanho.
# Saida: pasta nova ativa.
# Quem chama: volume-check.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 88 | dragonfly/program/volume_flip.py | TOP 9 | estado: usado, virada real ainda nao ocorreu
# Resumo: cria pasta nova e vira volume a 1 GB
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/volume_flip.py#P01-entries | parte entries | linha 0158
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P02-vol-num | parte vol_num | linha 0165
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P03-flip | parte flip | linha 0171
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P04-token | parte token | linha 0197
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P05-api | parte api | linha 0204
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P06-get-file | parte get_file | linha 0223
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P07-put-file | parte put_file | linha 0231
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P08-plan-files | parte plan_files | linha 0253
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P09-ensure-repo | parte ensure_repo | linha 0298
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P10-update-projects | parte update_projects | linha 0347
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P11-real-sizes | parte real_sizes | linha 0382
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P12-test | parte test | linha 0394
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P13-main | parte main | linha 0423
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/volume_flip.py#P14-main | parte main | linha 0454
#   entrada: tamanho pasta ativa | saida: active novo e seguinte preparada | quem chama: volume-check.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 9, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly volume flip (Paulo 2026-12-24; correcao 2026-12-26 17:10
America/Sao_Paulo, andradepsageral2@gmail.com).

Reads volumes.json, measures the ACTIVE volume of the central and of
each of the 14 disciplines, and when the active volume reaches 1 GB it
flips `active` to the next volume. The old volume stays in `volumes`
(stays called, nothing moved or deleted). Below 1 GB nothing flips.

Correction 2026-12-26: flipping the name alone was not enough. Now, on a
flip, this program also CREATES and PREPARES the following volume
(-4, -5, ... open ended) before it is needed: repository, .nojekyll,
complete config.json, article-inbox, thin caller workflows copied from
volume 1, empty articles lists, identifier registry, index, README,
CENTRAL-SOURCE, volumes.json copy, Pages enabled, CENTRAL_SYNC_TOKEN
secret set from the token already in the environment (value never
printed), and projects.json/config.json updated so the central sync
sees the new volume. Idempotent: existing files/content are never
overwritten or deleted. `--prepare-existing` prepares the already
created -2/-3 volumes the same way, creating nothing new.
Site (MATEMATICO10) is NOT included. Production is never stopped.
Usage:
  volume_flip.py --check            measure real sizes, report only
  volume_flip.py --apply            measure, flip + create/prepare next
  volume_flip.py --prepare-existing prepare listed -2/-3, create nothing
  volume_flip.py --test             simulated sizes, proves flip chain
"""
import base64, copy, json, os, pathlib, subprocess, sys
import urllib.request, urllib.error

LIMIT = 1_000_000_000
PREPARE_AT = 950_000_000  # 95%: cria/prepara proximo sozinho, sem IA; 100%: vira ativo
OWNER = "andradepsa"
ROOT = pathlib.Path(__file__).resolve().parent.parent
CODES = {"Mathematics": "mat", "Portuguese": "por", "English": "eng",
         "Chemistry": "che", "Physics": "phy", "History": "his",
         "Geography": "geo", "Biology": "bio", "Philosophy": "phi",
         "Sociology": "soc", "Literature": "lit",
         "General Knowledge": "gen", "Computer Science": "com", "Game": "gam"}


# INDICE-MARCA dragonfly/program/volume_flip.py#P01-entries
def entries(vol):
    yield "central", vol["central"]
    for name in sorted(vol["disciplines"]):
        yield name, vol["disciplines"][name]


# INDICE-MARCA dragonfly/program/volume_flip.py#P02-vol-num
def vol_num(repo):
    tail = repo.rsplit("-", 1)[-1]
    return int(tail) if tail.isdigit() else 1


# INDICE-MARCA dragonfly/program/volume_flip.py#P03-flip
def flip(vol, sizes):
    """Pure logic. sizes: repo -> bytes. Returns (new_vol, flips, missing)."""
    vol = copy.deepcopy(vol); flips = []; missing = []; prepare = []
    for name, e in entries(vol):
        active = e["active"]; size = sizes.get(active)
        if size is None:
            print(f"{name}: active={active} tamanho=DESCONHECIDO sem virada"); continue
        print(f"{name}: active={active} bytes={size} limite={LIMIT}")
        if size >= LIMIT:
            nxt = e.get("next")
            if not nxt or nxt == active:
                print(f"{name}: ERRO >=1GB mas sem next valido"); missing.append((name, active)); continue
            e["active"] = nxt
            if nxt not in e["volumes"]: e["volumes"].append(nxt)
            base = nxt.rsplit("-", 1)[0] if nxt.rsplit("-", 1)[-1].isdigit() else nxt
            num = vol_num(nxt) + 1
            e["next"] = f"{base}-{num}"
            e["after_next"] = f"{base}-{num + 1}"
            flips.append((name, active, nxt, size))
            print(f"{name}: VIRADA {active} -> {nxt} (antiga continua em volumes={e['volumes']}); criar/preparar antes de precisar: {e['after_next']}")
        elif size >= PREPARE_AT:
            prepare.append((name, active, e.get("next"), size))
            print(f"{name}: 95%+ prepara proximo {e.get('next')} sem virar, active continua {active}")
        else:
            print(f"{name}: abaixo de 95%, sem virada, active continua {active}")
    return vol, flips, missing, prepare


# INDICE-MARCA dragonfly/program/volume_flip.py#P04-token
def token():
    return (os.environ.get("DRAGONFLY_VOLUME_TOKEN")
            or os.environ.get("GH_TOKEN")
            or os.environ.get("CENTRAL_SYNC_TOKEN") or "")


# INDICE-MARCA dragonfly/program/volume_flip.py#P05-api
def api(method, path, body=None, tok=None):
    req = urllib.request.Request(
        "https://api.github.com" + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"authorization": f"Bearer {tok or token()}",
                 "accept": "application/vnd.github+json",
                 "content-type": "application/json",
                 "user-agent": "dragonfly-volume-flip"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode() or "{}")
        except Exception:
            return e.code, {}


# INDICE-MARCA dragonfly/program/volume_flip.py#P06-get-file
def get_file(repo, path):
    status, resp = api("GET", f"/repos/{OWNER}/{repo}/contents/{path}")
    if status == 200 and resp.get("content") is not None:
        return base64.b64decode(resp["content"])
    return None


# INDICE-MARCA dragonfly/program/volume_flip.py#P07-put-file
def put_file(repo, path, content, overwrite=False):
    """Create only if missing (or overwrite=True for config identity)."""
    status, cur = api("GET", f"/repos/{OWNER}/{repo}/contents/{path}")
    if status == 200:
        if not overwrite:
            return "ja-existe"
        if base64.b64decode(cur.get("content", "")) == content:
            return "igual"
        body = {"message": f"volume 1GB: preparar {path} [virada 2026-12-26]",
                "content": base64.b64encode(content).decode(), "sha": cur["sha"]}
    elif status == 404:
        body = {"message": f"volume 1GB: preparar {path} [virada 2026-12-26]",
                "content": base64.b64encode(content).decode()}
    else:
        raise SystemExit(f"ERRO virada: consultar {repo}/{path} HTTP {status}: {str(cur)[:200]}")
    status, resp = api("PUT", f"/repos/{OWNER}/{repo}/contents/{path}", body)
    if status not in (200, 201):
        raise SystemExit(f"ERRO virada: gravar {repo}/{path} HTTP {status}: {str(resp)[:300]}")
    return "gravado"


# INDICE-MARCA dragonfly/program/volume_flip.py#P08-plan-files
def plan_files(name, repo, volumes):
    """Pure plan of minimum files for a prepared volume (unit-tested)."""
    num = vol_num(repo)
    if name == "central":
        cfg = {"project": "Dragonfly Central", "volume": num, "repository": repo,
               "previous_volume": "dragonfly" if num == 2 else f"dragonfly-{num-1}",
               "central_source": "andradepsa/dragonfly", "limit_bytes": LIMIT}
        title = f"Dragonfly Central volume {num}"
    else:
        cfg = {"project": f"Dragonfly {name}", "discipline": name,
               "disciplines": [name],
               "discipline_code": CODES[name] + (str(num) if num > 1 else ""),
               "volume": num, "repository": repo,
               "site_base": f"https://andradepsa.github.io/{repo}",
               "central_source": "andradepsa/dragonfly", "limit_bytes": LIMIT}
        title = f"Dragonfly {name} volume {num}"
    return {
        ".nojekyll": b"",
        "config.json": (json.dumps(cfg, ensure_ascii=False, indent=2) + "\n").encode(),
        "article-inbox/.gitkeep": b"",
        "articles.json": b"[]\n",
        "articles-index.json": b"[]\n",
        "identifier-registry.json": b'{\n  "next": 1,\n  "articles": {}\n}\n',
        "index.html": (f"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
                       f"<title>{title}</title></head><body><h1>{title}</h1>"
                       f"<p>Next volume, prepared automatically at the 1 GB flip. "
                       f"Old volumes stay called; nothing moved or deleted. "
                       f"Central: <a href=\"https://andradepsa.github.io/fly/\">Dragonfly</a>.</p>"
                       f"</body></html>\n").encode(),
        "README.md": (f"# {title}\n\nVolume {num}, prepared automatically by "
                      f"program/volume_flip.py (Paulo 2026-12-26). Old volume stays "
                      f"called and in use until it fills 1 GB; then this volume "
                      f"becomes active. Nothing moved or deleted. "
                      f"Central: https://github.com/andradepsa/dragonfly\n").encode(),
        "CENTRAL-SOURCE.md": (b"# Single central folder - edit only there\n\n"
                              b"The complete Dragonfly project lives in "
                              b"https://github.com/andradepsa/dragonfly . This volume is "
                              b"thin: only its own articles, inbox and registry belong "
                              b"here; the caller workflow invokes the central reusable "
                              b"workflow fresh on every run.\n"),
        "volumes.json": (json.dumps(volumes, ensure_ascii=False, indent=2) + "\n").encode(),
    }


# INDICE-MARCA dragonfly/program/volume_flip.py#P09-ensure-repo
def ensure_repo(name, repo, volumes, create=True):
    """Create (if allowed) and prepare one volume. Idempotent."""
    if not token():
        raise SystemExit("ERRO virada: sem token no ambiente para criar/preparar volume; nada alterado")
    status, resp = api("GET", f"/repos/{OWNER}/{repo}")
    created = False
    if status == 404:
        if not create:
            print(f"{repo}: nao existe e create=False, pulando")
            return False
        status, resp = api("POST", "/user/repos", {
            "name": repo, "private": False, "auto_init": False,
            "description": f"Dragonfly {name} volume {vol_num(repo)} (1 GB flip, old volumes stay called)"})
        if status not in (200, 201):
            raise SystemExit(f"ERRO virada: criar repo {repo} HTTP {status}: {str(resp)[:300]}")
        created = True
        print(f"{repo}: repositorio criado")
    elif status != 200:
        raise SystemExit(f"ERRO virada: consultar repo {repo} HTTP {status}: {str(resp)[:200]}")
    base_repo = volumes["central"]["volumes"][0] if name == "central" else None
    if name != "central":
        base_repo = volumes["disciplines"][name]["volumes"][0]
    results = {}
    for path, content in plan_files(name, repo, volumes).items():
        # config identity may be corrected; content files never overwritten
        results[path] = put_file(repo, path, content, overwrite=(path == "config.json"))
    if name != "central":
        for wf in ("publish-articles.yml", "refunil-publicados.yml"):
            content = get_file(base_repo, f".github/workflows/{wf}")
            if content is not None:
                results[f".github/workflows/{wf}"] = put_file(
                    repo, f".github/workflows/{wf}", content)
    # Pages on (ignore already-enabled), secret for central notify/forwarding
    status, resp = api("POST", f"/repos/{OWNER}/{repo}/pages",
                       {"source": {"branch": "main", "path": "/"}})
    pages = "ligado" if status in (200, 201) else f"HTTP {status} (ja ligado ou aguardando primeiro commit)"
    secret = "sem-gh"
    try:
        p = subprocess.run(["gh", "secret", "set", "CENTRAL_SYNC_TOKEN",
                            "--repo", f"{OWNER}/{repo}"],
                           input=token(), capture_output=True, text=True, timeout=60)
        secret = "gravado" if p.returncode == 0 else f"erro {p.returncode}: {p.stderr.strip()[:160]}"
    except Exception as e:
        secret = f"erro: {e}"
    print(f"{repo}: preparado created={created} files={results} pages={pages} secret={secret}")
    return True


# INDICE-MARCA dragonfly/program/volume_flip.py#P10-update-projects
def update_projects(vol):
    """projects.json + central config.json projects include every volume."""
    projects_path = ROOT / "projects.json"
    projects = json.loads(projects_path.read_text()) if projects_path.exists() else []
    have = {p.get("repository") for p in projects}
    added = []
    for name, e in entries(vol):
        if name == "central":
            continue
        for repo in e["volumes"]:
            if repo in have:
                continue
            num = vol_num(repo)
            projects.append({
                "discipline": name,
                "name": f"Dragonfly {name}" + (f" volume {num}" if num > 1 else ""),
                "volume": num, "code": CODES[name] + (str(num) if num > 1 else ""),
                "repository": repo,
                "url": f"https://andradepsa.github.io/{repo}/",
                "articles_json": f"https://andradepsa.github.io/{repo}/articles.json",
                "articles_index": f"https://andradepsa.github.io/{repo}/articles-index.json",
                "articles_url": f"https://andradepsa.github.io/{repo}/articles/"})
            added.append(repo)
    if added:
        projects_path.write_text(json.dumps(projects, ensure_ascii=False, separators=(",", ":")))
        cfg_path = ROOT / "config.json"
        if cfg_path.exists():
            cfg = json.loads(cfg_path.read_text())
            cfg["projects"] = projects
            cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
        print(f"projects.json/config.json: volumes novos registrados {added}")
    return added


# INDICE-MARCA dragonfly/program/volume_flip.py#P11-real-sizes
def real_sizes(vol):
    sizes = {}
    for name, e in entries(vol):
        repo = e["active"]
        out = subprocess.run(["gh", "api", f"repos/{OWNER}/{repo}", "--jq", ".size"],
                             capture_output=True, text=True)
        if out.returncode == 0 and out.stdout.strip().isdigit():
            sizes[repo] = int(out.stdout.strip()) * 1024
    return sizes


# INDICE-MARCA dragonfly/program/volume_flip.py#P12-test
def test():
    vol = json.loads((ROOT / "volumes.json").read_text())
    names = [n for n, _ in entries(vol)]
    assert len(names) == 15, names
    ok = 0
    for name, e in entries(vol):
        v2, flips, _, prep = flip(vol, {e["active"]: PREPARE_AT - 1})
        assert not prep, (name, prep)
        v2, flips, _, prep = flip(vol, {e["active"]: PREPARE_AT})
        assert not flips and prep and dict(entries(v2))[name]["active"] == e["active"], (name, prep)
        assert not flips and dict(entries(v2))[name]["active"] == e["active"], name
        cur, seen = vol, [e["active"]]
        start = vol_num(e["active"])
        for step in (1, 2, 3):
            expect_suffix = f"-{start + step}"
            active = dict(entries(cur))[name]["active"]
            cur, flips, missing, prep = flip(cur, {active: LIMIT})
            got = dict(entries(cur))[name]
            assert len(flips) == 1 and got["active"].endswith(expect_suffix), (name, flips, got)
            assert all(s in got["volumes"] for s in seen), (name, got)
            seen.append(got["active"])
            # simulated creation plan for the following volume, no real repo
            following = got["after_next"]
            files = plan_files(name, following, cur)
            assert ".nojekyll" in files and "config.json" in files, name
            cfg = json.loads(files["config.json"])
            assert cfg["repository"] == following and cfg["volume"] == vol_num(following), (name, cfg)
        print(f"TESTE OK {name}: cadeia {' -> '.join(seen)}, antigas chamadas, plano da seguinte pronto")
        ok += 1
    print(f"TESTE FINAL: {ok}/15 cadeias de 3 viradas provadas (central + 14), abaixo de 1 GB nenhuma vira, criacao simulada sem repo lixo")
    return 0


# INDICE-MARCA dragonfly/program/volume_flip.py#P13-main
def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    if mode == "--test":
        rc = test()
        subprocess.run([sys.executable, str(ROOT / "program" / "volume_flip_all.py"), "--test"], check=False)
        return rc
    vol = json.loads((ROOT / "volumes.json").read_text())
    if mode == "--prepare-existing":
        for name, e in entries(vol):
            for repo in e["volumes"][1:]:
                ensure_repo(name, repo, vol, create=False)
        update_projects(vol)
        print("RESUMO prepare-existing: volumes listados preparados, nenhum novo criado")
        return 0
    sizes = real_sizes(vol)
    new, flips, missing, prepare = flip(vol, sizes)
    print(f"RESUMO flips={flips} preparar95={prepare} sem_next={missing}")
    if mode == "--apply" and prepare and not flips:
        for name, active, nxt, size in prepare:
            ensure_repo(name, nxt, new, create=True)
        print("95%: proximo criado/preparado sozinho, sem virada")
    if mode == "--apply" and flips:
        for name, old, active, size in flips:
            e = dict(entries(new))[name]
            ensure_repo(name, active, new, create=True)
            ensure_repo(name, e["next"], new, create=True)
            ensure_repo(name, e["after_next"], new, create=True)
            for repo in (e["next"], e["after_next"]):
                if repo not in e["volumes"]:
                    e["volumes"].append(repo)
        update_projects(new)
        (ROOT / "volumes.json").write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n")
        print("volumes.json atualizado com novo active e volumes criados/preparados")
    # Paulo 2026-12-30: mesmo padrao TOP9 para todas pastas/projetos
    subprocess.run([sys.executable, str(ROOT / "program" / "volume_flip_all.py"),
                    "--apply" if mode == "--apply" else "--check"], check=False)
    return 0


# INDICE-MARCA dragonfly/program/volume_flip.py#P14-main
if __name__ == "__main__":
    raise SystemExit(main())

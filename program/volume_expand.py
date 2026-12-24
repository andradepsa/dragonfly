"""Expansao automatica Dragonfly: novo volume ao atingir 1 GB.

Regra (Paulo, 2026-12-24): a cada publicacao verificar o tamanho da
pasta ativa de cada disciplina e da central. Ao chegar a 1 GB, criar
pasta nova (repositorio novo) daquela disciplina/central, registrar no
projeto e passar a usa-la. A antiga continua chamada e usada (leitura/
publicacao ja feita); nada e movido nem apagado. Repete infinitamente
(volume 2, 3, 4, ...).

Limite exato: criar repositorio pela API exige token de usuario com
escopos repo+workflow no segredo DRAGONFLY_VOLUME_TOKEN da central.
O GITHUB_TOKEN do Actions nao cria repositorios nem segredos em outro
repositorio (ex.: CENTRAL_SYNC_TOKEN do volume novo). Sem o segredo,
este programa apenas mede, avisa (::warning::) e nao para a producao.
"""
import argparse, base64, copy, json, os, re, sys, urllib.error, urllib.request

LIMIT_DEFAULT = 1_000_000_000  # 1 GB decimal; GitHub informa size em KB
API = "https://api.github.com"


class GitHub:
    def __init__(self, token=""):
        self.token = token

    def request(self, method, path, payload=None, raw=False):
        data = json.dumps(payload).encode() if payload is not None else None
        req = urllib.request.Request(API + path, data=data, method=method)
        req.add_header("Accept", "application/vnd.github.raw+json" if raw
                       else "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        if self.token:
            req.add_header("Authorization", "Bearer " + self.token)
        try:
            with urllib.request.urlopen(req) as resp:
                body = resp.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read().decode("utf-8", "replace")
        if raw:
            return 200, body.decode("utf-8", "replace")
        return 200, (json.loads(body) if body else {})

    def repo_size_bytes(self, owner, repo):
        status, data = self.request("GET", f"/repos/{owner}/{repo}")
        if status != 200:
            raise RuntimeError(f"GET {owner}/{repo} -> {status}: {data}")
        return int(data.get("size", 0)) * 1024  # size vem em KB

    def create_repo(self, name, description):
        status, data = self.request("POST", "/user/repos", {
            "name": name, "private": False, "auto_init": False,
            "description": description})
        if status in (200, 201):
            return True
        if status == 422:  # ja existe: idempotente, nao recria nem apaga
            s2, _ = self.request("GET", f"/repos/{OWNER}/{name}")
            if s2 == 200:
                return False
        raise RuntimeError(f"POST /user/repos {name} -> {status}: {data}")

    def put_file(self, owner, repo, path, text, message):
        status, data = self.request(
            "PUT", f"/repos/{owner}/{repo}/contents/{path}", {
                "message": message, "branch": "main",
                "content": base64.b64encode(text.encode()).decode()})
        if status in (200, 201, 422):  # 422 = ja existe, preserva
            return status
        raise RuntimeError(f"PUT {repo}/{path} -> {status}: {data}")

    def get_raw(self, owner, repo, path):
        status, data = self.request(
            "GET", f"/repos/{owner}/{repo}/contents/{path}", raw=True)
        return data if status == 200 else None

    def enable_pages(self, owner, repo):
        self.request("POST", f"/repos/{owner}/{repo}/pages",
                     {"source": {"branch": "main", "path": "/"}})


OWNER = "andradepsa"


def base_name(repo, volume):
    if volume > 1:
        return re.sub(r"-\d+$", "", repo)
    return repo


def active_projects(config):
    """discipline -> projeto de maior volume (o ativo para escrita)."""
    active = {}
    for proj in config.get("projects", []):
        slug = proj["discipline"]
        if slug not in active or proj.get("volume", 1) > active[slug].get("volume", 1):
            active[slug] = proj
    return active


def seed_discipline(gh, owner, old_repo, new_repo, proj, volume):
    code = re.sub(r"\d+$", "", proj.get("code", "")) + str(volume)
    cfg_text = gh.get_raw(owner, old_repo, "config.json")
    try:
        cfg = json.loads(cfg_text) if cfg_text else {}
    except json.JSONDecodeError:
        cfg = {}
    cfg.update({"repository": new_repo, "volume": volume,
                "discipline_code": code,
                "site_base": f"https://{owner}.github.io/{new_repo}"})
    caller = gh.get_raw(owner, old_repo, ".github/workflows/publish-articles.yml")
    files = {
        "config.json": json.dumps(cfg, ensure_ascii=False, indent=2) + "\n",
        "articles.json": "[]\n",
        "article-inbox/.gitkeep": "",
        "README.md": (f"# Dragonfly - {proj.get('name', new_repo)} "
                      f"(volume {volume})\n\nVolume criado automaticamente "
                      f"ao atingir 1 GB em {old_repo}. O volume anterior "
                      "continua chamado e usado; nada foi movido ou "
                      "apagado. Novas publicacoes entram aqui "
                      "(article-inbox/).\n"),
    }
    if caller:
        files[".github/workflows/publish-articles.yml"] = caller
    for path, text in files.items():
        gh.put_file(owner, new_repo, path, text,
                    f"volume {volume}: estrutura inicial Dragonfly")
    gh.enable_pages(owner, new_repo)


def expand(config, gh, limit=LIMIT_DEFAULT, dry_run=False,
           simulate=None, log=print):
    """Retorna (config_novo, acoes). Nao apaga nem move nada."""
    simulate = simulate or {}
    config = copy.deepcopy(config)
    owner = config.get("owner", OWNER)
    actions = []

    def size_of(repo):
        if repo in simulate:
            return int(simulate[repo])
        return gh.repo_size_bytes(owner, repo)

    def over(repo):
        size = size_of(repo)
        log(f"{repo}: {size} bytes (limite {limit})")
        return size >= limit

    # --- disciplinas ---
    for slug, proj in sorted(active_projects(config).items()):
        repo = proj["repository"]
        if not over(repo):
            continue
        volume = int(proj.get("volume", 1)) + 1
        new_repo = f"{base_name(repo, proj.get('volume', 1))}-{volume}"
        if dry_run or not gh.token:
            reason = "dry-run" if dry_run else "sem DRAGONFLY_VOLUME_TOKEN"
            log(f"::warning::{repo} >= 1 GB; criaria {new_repo} ({reason})")
            actions.append({"kind": "discipline", "from": repo,
                            "to": new_repo, "created": False,
                            "reason": reason})
            continue
        gh.create_repo(new_repo, f"Dragonfly - {proj.get('name', slug)} "
                                 f"volume {volume}")
        seed_discipline(gh, owner, repo, new_repo, proj, volume)
        entry = copy.deepcopy(proj)
        entry.update({"volume": volume, "repository": new_repo,
                      "code": re.sub(r"\d+$", "", proj.get("code", "")) + str(volume),
                      "site_base": f"https://{owner}.github.io/{new_repo}",
                      "articles_json": f"https://raw.githubusercontent.com/"
                                       f"{owner}/{new_repo}/main/articles.json"})
        if not any(p["repository"] == new_repo for p in config["projects"]):
            config["projects"].append(entry)
        ppd = config.get("projects_per_discipline", 1)
        if isinstance(ppd, int):
            ppd = {s: ppd for s in active_projects(config)}
        ppd[slug] = volume
        config["projects_per_discipline"] = ppd
        actions.append({"kind": "discipline", "from": repo,
                        "to": new_repo, "created": True})
        log(f"CRIADO {new_repo} (volume {volume} de {slug}); {repo} mantido")

    # --- central (separada; nao e disciplina) ---
    central = config.setdefault("central_folder", {})
    volumes = central.setdefault("volumes", [central.get("repository", "dragonfly")])
    active_central = volumes[-1]
    if over(active_central):
        volume = len(volumes) + 1
        new_repo = f"{base_name(active_central, len(volumes))}-{volume}"
        if dry_run or not gh.token:
            reason = "dry-run" if dry_run else "sem DRAGONFLY_VOLUME_TOKEN"
            log(f"::warning::{active_central} >= 1 GB; criaria {new_repo} ({reason})")
            actions.append({"kind": "central", "from": active_central,
                            "to": new_repo, "created": False,
                            "reason": reason})
        else:
            gh.create_repo(new_repo, f"Dragonfly - central volume {volume}")
            gh.put_file(owner, new_repo, "README.md",
                        f"# Dragonfly central (volume {volume})\n\nCriada "
                        f"automaticamente ao atingir 1 GB em "
                        f"{active_central}. A central anterior continua "
                        "chamada e usada (lista, dados, mapa de codigos, "
                        "pagina, submissao e programas); nada foi movido "
                        "ou apagado.\n",
                        f"central volume {volume}: estrutura inicial")
            gh.put_file(owner, new_repo, "volumes.json",
                        json.dumps({"central_volumes": volumes + [new_repo]},
                                   indent=2) + "\n",
                        f"central volume {volume}: registro")
            volumes.append(new_repo)
            central["active_volume"] = new_repo
            actions.append({"kind": "central", "from": active_central,
                            "to": new_repo, "created": True})
            log(f"CRIADO {new_repo} (central volume {volume}); "
                f"{active_central} mantida")
    return config, actions


def state_from_config(config):
    disciplines = {}
    for proj in config.get("projects", []):
        d = disciplines.setdefault(proj["discipline"],
                                   {"volumes": [], "active": None})
        d["volumes"].append(proj["repository"])
    for slug, proj in active_projects(config).items():
        disciplines[slug]["active"] = proj["repository"]
    central = config.get("central_folder", {})
    vols = central.get("volumes", [central.get("repository", "dragonfly")])
    return {"limit_bytes": config.get("volume_limit_bytes", LIMIT_DEFAULT),
            "central": {"volumes": vols, "active": vols[-1]},
            "disciplines": disciplines}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--state", default="volumes.json")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--simulate", action="append", default=[],
                    help="repo=bytes (teste controlado)")
    args = ap.parse_args(argv)
    with open(args.config, encoding="utf-8") as fh:
        config = json.load(fh)
    simulate = {}
    for item in args.simulate:
        repo, _, size = item.partition("=")
        simulate[repo] = int(size)
    token = os.environ.get("DRAGONFLY_VOLUME_TOKEN", "")
    gh = GitHub(token)
    limit = int(config.get("volume_limit_bytes", LIMIT_DEFAULT))
    new_config, actions = expand(config, gh, limit, args.dry_run, simulate)
    created = [a for a in actions if a["created"]]
    if created and not args.dry_run:
        with open(args.config, "w", encoding="utf-8") as fh:
            json.dump(new_config, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    with open(args.state, "w", encoding="utf-8") as fh:
        json.dump(state_from_config(new_config), fh,
                  ensure_ascii=False, indent=2)
        fh.write("\n")
    print(json.dumps({"actions": actions}, ensure_ascii=False))
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"expanded={'true' if created else 'false'}\n")
    return 0  # nunca para a producao


if __name__ == "__main__":
    sys.exit(main())

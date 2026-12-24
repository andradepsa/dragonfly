#!/usr/bin/env python3
"""Dragonfly direto no GitHub, sem login manual a cada envio (2026-12-24).

Ordem de Paulo: token do GitHub para nao pedir login e qualquer IA usar
o programa da fila instalada. Metodo seguro, aprovado uma vez por maquina:

1. Na instalacao, aprova UMA vez (gh auth login, codigo de dispositivo).
   O token fica escondido no cofre/config do gh daquela maquina.
2. Depois disso, este programa pega o token escondido so na memoria,
   manda para a API do GitHub e NUNCA mostra, grava em arquivo, pagina,
   chat, README ou log. Qualquer IA naquela maquina envia sem login.
3. Token NUNCA vai dentro do codigo, da pagina ou do banner: codigo
   publico com token dentro e token vazado, qualquer um copia e usa.
4. Alternativa aceita: variavel DRAGONFLY_GITHUB_TOKEN ou GH_TOKEN ja
   guardada no cofre da maquina (nunca escrita em arquivo do projeto).

Uso:
  github_direct.py auth-check
  github_direct.py resolve Dragonfly-XXXXXXXXXXXX
  github_direct.py register https://exemplo.org/paper [--write]
  github_direct.py submit artigo.json [--write]
Padrao: teste seco, nada grava.
"""
import argparse, base64, json, os, re, secrets, subprocess, sys
import urllib.error, urllib.request

RAW = "https://raw.githubusercontent.com/andradepsa/dragonfly/main/"
API = "https://api.github.com/"
DISC = {"Mathematics": "mathematics", "Portuguese": "portuguese", "English": "english",
        "Chemistry": "chemistry", "Physics": "physics", "History": "history",
        "Geography": "geography", "Biology": "biology", "Philosophy": "philosophy",
        "Sociology": "sociology", "Literature": "literature",
        "General Knowledge": "general-knowledge", "Computer Science": "computer-science",
        "Game": "game"}
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
TOKEN_ENV = ("DRAGONFLY_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN")


def redact(text, token=None):
    """Tira qualquer token de mensagem de erro antes de mostrar."""
    s = str(text or "")
    if token:
        s = s.replace(token, "[token escondido]")
    s = re.sub(r"(gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})",
               "[token escondido]", s)
    return s


def get_token(env=None, runner=None):
    """Token escondido: cofre da maquina (env) ou gh ja aprovado uma vez.
    Retorna (token, origem). Nunca imprime o valor."""
    env = os.environ if env is None else env
    for name in TOKEN_ENV:
        v = (env.get(name) or "").strip()
        if v:
            return v, "cofre da maquina (" + name + ")"
    runner = runner or (lambda: subprocess.run(
        ["gh", "auth", "token", "--hostname", "github.com"],
        capture_output=True, text=True, timeout=30))
    try:
        r = runner()
    except Exception:
        return None, None
    v = (getattr(r, "stdout", "") or "").strip()
    if getattr(r, "returncode", 1) == 0 and v:
        return v, "gh aprovado uma vez nesta maquina"
    return None, None


def require_token():
    token, origin = get_token()
    if not token:
        raise RuntimeError(
            "sem token nesta maquina. Aprove uma unica vez na instalacao: "
            "python3 program/instalar_fila.py (ele chama o gh auth login). "
            "Depois disso nenhum envio pede login.")
    return token, origin


def api(method, path, token, body=None, opener=None):
    req = urllib.request.Request(
        API + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + token,
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "Content-Type": "application/json",
                 "User-Agent": "dragonfly-fila-instalada"})
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=60) as r:
            raw = r.read()
            return r.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(redact(f"GitHub HTTP {e.code}: {detail}", token)) from None


def auth_check(token=None, origin=None, opener=None):
    if token is None:
        token, origin = require_token()
    status, user = api("GET", "user", token, opener=opener)
    return {"ok": True, "login": user.get("login"), "origem_token": origin,
            "token_mostrado": False, "login_manual_no_envio": False}


def fetch_json(name):
    with urllib.request.urlopen(RAW + name, timeout=30) as r:
        return json.load(r)


def load_maps(fetch=fetch_json):
    m = {}
    for name in ("resolve-map.json", "resolver-map.json", "data/registered-urls.json"):
        try:
            data = fetch(name)
        except Exception:
            continue
        for k, v in data.items():
            code = k.replace("Dragonfly-", "")
            if isinstance(v, str):
                v = {"code": code, "url": v, "title": v}
            if code not in m:
                m[code] = v
    return m


def bare(c):
    return re.sub(r"^dragonfly-", "", str(c).strip(), flags=re.I)


def resolve(code, maps=None):
    c = bare(code)
    if not re.fullmatch(r"[A-Za-z0-9]{10}([A-Za-z0-9]{2})?", c):
        raise ValueError("codigo invalido")
    hit = (maps if maps is not None else load_maps()).get(c)
    return {"code": "Dragonfly-" + c, "found": bool(hit),
            "url": (hit or {}).get("url"), "title": (hit or {}).get("title")}


def normalize_url(u):
    u = str(u).strip()
    if not re.fullmatch(r"https://[^\s/@]+(\.[^\s/@]+)+(/[^\s]*)?", u):
        raise ValueError("so URL https publica, sem credencial")
    return u.split("#")[0]


def mint(maps):
    while True:
        c = "".join(secrets.choice(ALPH) for _ in range(12))
        if c not in maps:
            return c


def register(url, maps=None, write=False, writer=None):
    url = normalize_url(url)
    maps = load_maps() if maps is None else maps
    for code, hit in maps.items():
        if isinstance(hit, dict) and hit.get("url") == url:
            return {"code": "Dragonfly-" + code, "url": url,
                    "existing": True, "written": False}
    code = mint(maps)
    out = {"code": "Dragonfly-" + code, "url": url, "existing": False,
           "written": False,
           "resolver": "https://andradepsa.github.io/fly/resolver.html"}
    if write:
        (writer or token_write_registry)(code, url)
        out["written"] = True
    else:
        out["dry_run"] = True
        out["note"] = "teste seco: nada gravado; use --write para gravar no GitHub"
    return out


def put_file(repo, path, content_text, message, token, opener=None):
    sha = None
    try:
        _, cur = api("GET", f"repos/{repo}/contents/{path}", token, opener=opener)
        sha = cur.get("sha")
    except RuntimeError as ex:
        if "HTTP 404" not in str(ex):
            raise
    body = {"message": message,
            "content": base64.b64encode(content_text.encode()).decode()}
    if sha:
        body["sha"] = sha
    _, out = api("PUT", f"repos/{repo}/contents/{path}", token, body, opener=opener)
    return {"sha": (out.get("content") or {}).get("sha"),
            "commit": (out.get("commit") or {}).get("sha")}


def token_write_registry(code, url, token=None, opener=None):
    token = token or require_token()[0]
    path = "data/registered-urls.json"
    cur = {}
    try:
        _, j = api("GET", f"repos/andradepsa/dragonfly/contents/{path}",
                   token, opener=opener)
        cur = json.loads(base64.b64decode(j["content"]))
    except RuntimeError as ex:
        if "HTTP 404" not in str(ex):
            raise
    if code in cur and cur[code].get("url") != url:
        raise RuntimeError("colisao de codigo, nao gravado")
    cur[code] = {"code": code, "url": url, "title": url,
                 "discipline": "Registered URL"}
    return put_file("andradepsa/dragonfly", path,
                    json.dumps(cur, ensure_ascii=False, indent=1) + "\n",
                    f"register Dragonfly-{code} direto no GitHub "
                    "(andradepsageral2@gmail.com)", token, opener=opener)


def validate_article(a):
    e = []
    if a.get("discipline") not in DISC:
        e.append("discipline invalida")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.get("slug") or ""):
        e.append("slug invalido")
    if not a.get("title"):
        e.append("title obrigatorio")
    if len(a.get("sections") or []) != 5:
        e.append("sections: exatamente 5")
    if e:
        raise ValueError("; ".join(e))
    return f"andradepsa/dragonfly-{DISC[a['discipline']]}/article-inbox/{a['slug']}.json"


def submit(article, write=False, writer=None):
    dest = validate_article(article)
    out = {"destination": dest, "written": False}
    if not write:
        out["dry_run"] = True
        out["note"] = "teste seco: nada gravado; use --write para gravar no GitHub"
        return out
    (writer or token_write_article)(article, dest)
    out["written"] = True
    return out


def token_write_article(a, dest, token=None, opener=None):
    """Envia com token escondido. Sem login manual, sem gh no caminho.
    Nao duplica: se ja existe na fila, para com erro claro."""
    token = token or require_token()[0]
    parts = dest.split("/")
    repo, path = parts[0] + "/" + parts[1], "/".join(parts[2:])
    try:
        api("GET", f"repos/{repo}/contents/{path}", token, opener=opener)
        raise RuntimeError("ja existe na fila, nao duplicado")
    except RuntimeError as ex:
        if "ja existe" in str(ex) or "HTTP 404" not in str(ex):
            raise
    return put_file(repo, path,
                    json.dumps(a, ensure_ascii=False, indent=2) + "\n",
                    f"article-inbox: {a['slug']} direto no GitHub "
                    "(andradepsageral2@gmail.com)", token, opener=opener)


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("auth-check")
    s.add_parser("resolve").add_argument("code")
    r = s.add_parser("register"); r.add_argument("url")
    r.add_argument("--write", action="store_true")
    u = s.add_parser("submit"); u.add_argument("file")
    u.add_argument("--write", action="store_true")
    a = p.parse_args()
    try:
        if a.cmd == "auth-check":
            out = auth_check()
        elif a.cmd == "resolve":
            out = resolve(a.code)
        elif a.cmd == "register":
            out = register(a.url, write=a.write)
        else:
            out = submit(json.load(open(a.file, encoding="utf-8")), write=a.write)
    except Exception as ex:
        token, _ = get_token()
        print(json.dumps({"ok": False, "error": redact(ex, token)},
                         ensure_ascii=False))
        return 1
    print(json.dumps({"ok": True, **out}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

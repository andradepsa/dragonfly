"""Separate central-site verifier for Dragonfly (standalone, v2).

NOT part of production: nothing in production calls this file, and
deleting/disabling it or its workflow cannot affect publishing or the
other AIs. It runs alone (schedule/manual, check-central.yml), finds
published discipline papers by itself, and checks each one where the
error actually lives: the JSON that forms the page
(discipline page on GitHub Pages: articles/<slug>/article.json)
plus the whole discipline page. The standard template/model is never touched.

History: program/check_central_state.json records every paper checked
(status, errors, checked_at, fingerprint). Papers already passed and
unchanged are skipped; failed/never-checked/changed/stale (>7 days)
are checked first. --recent 0 forces a full audit of every paper.
Exit 1 with the exact error per paper.
Usage: python3 program/check_central.py [--recent N] [--slugs a,b]
       python3 program/check_central.py --self-test
"""
import argparse, hashlib, html as htmlmod, json, re, sys, time
from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).resolve().parent / "vendor"))
try:
    from json_repair import repair_json as _repair_json
except Exception:
    _repair_json = None
import urllib.request, urllib.error
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

CENTRAL = "https://andradepsa.github.io/fly"  # TOP 3 2026-12-25: endereco antigo removido; paper conferido na pagina da disciplina no GitHub
ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "program" / "check_central_state.json"; REPORT_JSON = ROOT / "program" / "check_central_relatorio.json"; REPORT_MD = ROOT / "program" / "check_central_relatorio.md"  # v2 2026-12-22 20:40 America/Sao_Paulo
SENTINEL_DIR = ROOT / "data" / "sentinela"  # sentinel folder inside the JSON folder
UA = {"User-Agent": "dragonfly-check-central/2.0"}
ERROR_MARKERS = ["Error 1101", "Worker threw exception", "Error 500",
                 "Internal Server Error", "Bad Gateway"]
PLACEHOLDERS = ["[object Object]", "{{title}}", "{{slug}}", "Lorem ipsum",
                "TODO:", "FIXME:", ">undefined<", "=undefined", ">NaN<"]
STALE_DAYS = 7

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        ctype = e.headers.get("Content-Type", "") if e.headers else ""
        return e.code, ctype, e.read()
    except Exception as e:
        return 0, "", str(e).encode()

def text_of(fragment):
    plain = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", htmlmod.unescape(plain)).strip()

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def fingerprint(paper):
    raw = "|".join(str(paper.get(k, "") or "") for k in
                   ("slug", "title", "published_at", "date", "discipline"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]

def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------- JSON validation (the JSON forms the page) ----------
def validate_json(data, slug, title=""):
    errors = []
    if not isinstance(data, dict):
        return [f"paper JSON is not an object: {type(data).__name__}"]
    if data.get("slug") != slug:
        errors.append(f"JSON slug mismatch: json={data.get('slug')!r} expected={slug!r}")
    jtitle = data.get("title") or ""
    if not isinstance(jtitle, str) or not jtitle.strip():
        errors.append("JSON title missing/empty")
    elif title and norm(title)[:60] not in norm(jtitle) and norm(jtitle)[:60] not in norm(title):
        errors.append(f"JSON title mismatch: discipline={title!r} json={jtitle!r}")
    abstract = data.get("abstract") or ""
    if not isinstance(abstract, str) or len(abstract.strip()) < 100:
        errors.append(f"JSON abstract too short/missing: {len(abstract) if isinstance(abstract, str) else type(abstract).__name__} chars (min 100)")
    keywords = data.get("keywords")
    if not isinstance(keywords, list) or not [k for k in keywords if str(k).strip()]:
        errors.append("JSON keywords missing/empty list")
    if "classification" in data and data["classification"] is not None:
        if not isinstance(data["classification"], list):
            errors.append("JSON classification is not a list")
    author = data.get("author") or data.get("authors")
    if isinstance(author, list):
        author_ok = bool([a for a in author if str(a).strip()])
    else:
        author_ok = isinstance(author, str) and bool(author.strip())
    if not author_ok:
        errors.append("JSON author/authors missing/empty")
    sections = data.get("sections")
    if not isinstance(sections, list) or len(sections) < 3:
        errors.append(f"JSON sections missing/too few: {len(sections) if isinstance(sections, list) else type(sections).__name__} (min 3)")
        sections = sections if isinstance(sections, list) else []
    headings = []
    for i, sec in enumerate(sections):
        if not isinstance(sec, dict):
            errors.append(f"JSON section {i} is not an object")
            continue
        head = sec.get("title") or sec.get("heading") or ""
        body = sec.get("text") or sec.get("body") or sec.get("content") or ""
        if not str(head).strip():
            errors.append(f"JSON section {i} missing title/heading")
        else:
            headings.append(str(head).strip())
        if not str(body).strip():
            errors.append(f"JSON section {i} ({head!r}) missing/empty text")
    dup_head = [h for h, c in Counter(headings).items() if c > 1]
    if dup_head:
        errors.append(f"JSON duplicated section headings: {dup_head[:3]}")
    refs = data.get("references")
    if not isinstance(refs, list) or not refs:
        errors.append("JSON references missing/empty list")
    for field in ("figures", "tables"):
        items = data.get(field)
        if items is None:
            continue
        if not isinstance(items, list):
            errors.append(f"JSON {field} is not a list")
            continue
        captions = []
        for it in items:
            if isinstance(it, dict):
                cap = it.get("caption") or it.get("title") or ""
            else:
                cap = str(it)
            if str(cap).strip():
                captions.append(str(cap).strip())
        dup_cap = [c[:80] for c, n in Counter(captions).items() if n > 1]
        if dup_cap:
            errors.append(f"JSON duplicated {field} captions: {dup_cap[:3]}")
    blob = json.dumps(data, ensure_ascii=False)
    if blob.count("$$") % 2:
        errors.append("JSON unbalanced $$ formula delimiters")
    low = blob.lower()
    for marker in ("katex-error", "parseerror"):
        if marker in low:
            errors.append(f"JSON contains formula error marker: {marker}")
    for ph in PLACEHOLDERS:
        if ph in blob:
            errors.append(f"JSON leaked placeholder: {ph}")
    for key in ("code", "identifier", "dragonfly_code"):
        val = data.get(key)
        if val:
            if not re.fullmatch(r"Dragonfly-[A-Za-z0-9]{6,}", str(val).strip()):
                errors.append(f"JSON identifier malformed ({key}): {val!r}")
            break
    orcid = data.get("orcid")
    if orcid and not re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[0-9X]", str(orcid).strip()):
        errors.append(f"JSON ORCID malformed: {orcid!r}")
    return errors


def repair_json_text(text):
    """Correct broken JSON with vendored json-repair 0.64.0 (MIT).
    Returns (data, repaired_text) or (None, None). Never raises."""
    if _repair_json is None:
        return None, None
    try:
        repaired = _repair_json(text)
        if not isinstance(repaired, str):
            repaired = json.dumps(repaired, ensure_ascii=False)
        return json.loads(repaired), repaired
    except Exception:
        return None, None

def check_json(slug, title, central=CENTRAL, json_url=None):
    url = json_url or f"{central}/articles/{slug}/article.json"
    status, ctype, body = fetch(url)
    if status != 200:
        return [f"paper JSON missing on central HTTP {status} at {url} "
                f"(missing article.json on the discipline page)"]
    if "json" not in ctype.lower():
        return [f"paper JSON wrong content-type ({ctype}) at {url} "
                f"(discipline page served non-JSON where article.json should be)"]
    try:
        data = json.loads(body)
    except Exception as e:
        repaired, _ = repair_json_text(body.decode("utf-8", "replace"))
        if repaired is None:
            return [f"paper JSON invalid/unparseable at {url}: {e} (json-repair could not correct it)"]
        rest = validate_json(repaired, slug, title)
        try:
            out = SENTINEL_DIR / "corrigidos"
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{slug}.json").write_text(
                json.dumps(repaired, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8")
            saved = f"corrected JSON saved to data/sentinela/corrigidos/{slug}.json"
        except Exception as we:
            saved = f"could not save corrected JSON: {we}"
        return [f"paper JSON broken at {url}: {e} -- corrected by json-repair; "
                f"{saved}; source JSON must be fixed/republished"] + rest
    return validate_json(data, slug, title)

# ---------- HTML validation ----------
def validate_html(page, slug, title="", central=CENTRAL):
    errors = []
    low = page.lower()
    for marker in ERROR_MARKERS:
        if marker.lower() in low:
            errors.append(f"error marker in page: {marker}")
    if len(page) < 3000:
        errors.append(f"page too short/truncated: {len(page)} bytes")
    m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
    page_title = text_of(m.group(1)) if m else ""
    if not page_title:
        errors.append("missing/empty <title>")
    elif title and norm(title)[:60] not in norm(page_title):
        if norm(page_title)[:60] not in norm(title):
            errors.append(f"title mismatch: discipline={title!r} central={page_title!r}")
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S | re.I)
    if not h1 or not text_of(h1[0]):
        errors.append("missing/empty <h1>")
    canon = re.search(r'rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', page, re.I)
    if not canon:
        canon = re.search(r'href=["\']([^"\']+)["\'][^>]*rel=["\']canonical', page, re.I)
    if not canon:
        errors.append("missing canonical link")
    elif slug and slug not in canon.group(1):
        errors.append(f"canonical does not contain slug: {canon.group(1)}")
    if not re.search(r'name=["\']description["\']', page, re.I):
        errors.append("missing meta description")
    headings = [text_of(h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", page, re.S | re.I)]
    if len(headings) < 3:
        errors.append(f"too few <h2> sections: {len(headings)} {headings}")
    body_text = text_of(page)
    for needed in ("Abstract", "References"):
        if needed.lower() not in body_text.lower():
            errors.append(f"missing section: {needed}")
    dup_head = [h for h, c in Counter(headings).items() if h and c > 1]
    if dup_head:
        errors.append(f"duplicated section headings: {dup_head[:3]}")
    captions = [text_of(c) for c in re.findall(r"<figcaption[^>]*>(.*?)</figcaption>", page, re.S | re.I)]
    captions += [text_of(c) for c in re.findall(r"<caption[^>]*>(.*?)</caption>", page, re.S | re.I)]
    dup_cap = [c[:80] for c, n in Counter(captions).items() if c and n > 1]
    if dup_cap:
        errors.append(f"duplicated captions: {dup_cap[:3]}")
    ids = re.findall(r'\bid=["\']([^"\']+)["\']', page)
    dup_ids = [i for i, n in Counter(ids).items() if n > 1]
    if dup_ids:
        errors.append(f"duplicated element ids: {dup_ids[:5]}")
    # $$ in the page is legitimate: KaTeX renders it client-side.
    # The real formula errors are katex-error / ParseError markers.
    for marker in ("katex-error", "ParseError"):
        if marker.lower() in low:
            errors.append(f"formula render error marker in page: {marker}")
    visible = re.sub(r"<(script|style|code|pre)[^>]*>.*?</\1>", " ", page, flags=re.S | re.I)
    patterns = [(r"\\\\\(", "\\("), (r"\\\\\[", "\\["),
                (r"\\\\(frac|sqrt|sum|int|alpha|beta|theta|lambda)\b", "raw LaTeX command")]
    for pat, label in patterns:
        if re.search(pat, visible):
            errors.append(f"raw/unrendered formula marker: {label}")
    for ph in PLACEHOLDERS:
        if ph in page:
            errors.append(f"leaked placeholder: {ph}")
    if "Dragonfly code" in page and not re.search(r"Dragonfly-[A-Za-z0-9]{6,}", page):
        errors.append("Dragonfly code label present but identifier malformed/missing")
    for doi in re.findall(r"10\.\d{4,9}/[^\s\"'<]+", page):
        if len(doi) < 10:
            errors.append(f"malformed DOI: {doi}")
    for orcid in re.findall(r"orcid\.org/([0-9X\-]+)", page, re.I):
        if not re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[0-9X]", orcid):
            errors.append(f"malformed ORCID: {orcid}")
    if re.search(r'href=["\']\s*["\']', page) or re.search(r'src=["\']\s*["\']', page):
        errors.append("empty href/src attribute")
    if re.search(r'href=["\']javascript:', page, re.I):
        errors.append("javascript: link present")
    for img in re.findall(r"<img[^>]*>", page, re.I):
        if not re.search(r'\balt=["\'][^"\']+', img, re.I):
            errors.append(f"image without alt text: {img[:100]}")
            break
    return errors

def collect_urls(page, base):
    urls = []
    for attr in ("href", "src"):
        for u in re.findall(attr + r'=["\']([^"\']+)["\']', page, re.I):
            u = htmlmod.unescape(u.strip())
            if u and not u.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
                urls.append(urljoin(base, u))
    return sorted(set(urls))

def check_url(url):
    status, ctype, body = fetch(url, timeout=20)
    if status != 200:
        return f"broken link/asset HTTP {status}: {url}"
    path = urlparse(url).path.lower()
    if path.endswith(".pdf") and "pdf" not in ctype.lower() and body[:4] != b"%PDF":
        return f"PDF link does not serve a PDF ({ctype}): {url}"
    if path.endswith((".tex", ".bib")) and b"<html" in body[:200].lower():
        return f"LaTeX/BibTeX link serves HTML instead: {url}"
    if path.endswith(".json") and "json" not in ctype.lower():
        return f"JSON link does not serve JSON ({ctype}): {url}"
    if path.endswith(".js") and "javascript" not in ctype.lower():
        if "ecmascript" not in ctype.lower():
            return f"JS library asset wrong content-type ({ctype}): {url}"
    if path.endswith(".css") and "css" not in ctype.lower():
        return f"CSS asset wrong content-type ({ctype}): {url}"
    return None

def check_paper(paper, central=CENTRAL):
    slug, title = paper["slug"], paper.get("title", "")
    url = paper.get("url") or f"{central}/articles/{slug}/"
    errors = []
    if paper.get("missing_from_catalog"):
        errors.append("slug not found in any discipline articles.json catalog")
    errors += check_json(slug, title, central, url + "article.json")
    status, ctype, body = fetch(url)
    page = body.decode("utf-8", "replace")
    if status != 200:
        marker = next((m for m in ERROR_MARKERS if m.lower() in page.lower()), "")
        errors.append(f"discipline page HTTP {status} {marker} at {url}".strip())
        return slug, errors
    if "html" not in ctype.lower():
        errors.append(f"discipline page wrong content-type ({ctype}): {url}")
    errors += validate_html(page, slug, title, central)
    hosts = (urlparse(central).netloc, "andradepsa.github.io")
    urls = [u for u in collect_urls(page, url) if urlparse(u).netloc in hosts]
    if not any(urlparse(u).path.lower().endswith(".pdf") for u in urls):
        errors.append("no PDF download link on discipline page")
    with ThreadPoolExecutor(max_workers=8) as pool:
        for err in pool.map(check_url, urls[:60]):
            if err:
                errors.append(err)
    return slug, errors

def load_catalog():
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    papers = {}
    for proj in cfg.get("projects", []):
        src = proj.get("articles_json")
        if not src:
            continue
        status, _, body = fetch(src)
        if status != 200:
            print(f"WARN catalog HTTP {status}: {src}")
            continue
        try:
            items = json.loads(body)
        except Exception as e:
            print(f"WARN catalog invalid JSON {src}: {e}")
            continue
        if isinstance(items, dict):
            items = items.get("articles", [])
        for it in items:
            if isinstance(it, dict) and it.get("slug"):
                it = dict(it)
                it["discipline"] = proj.get("name", "")
                base = proj.get("articles_url") or (proj.get("url", "") + "articles/")
                it["url"] = base + it["slug"] + "/"
                papers[it["slug"]] = it
    return papers

# ---------- history state ----------
def load_state():
    try:
        state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        if isinstance(state, dict) and isinstance(state.get("papers"), dict):
            return state
    except Exception:
        pass
    return {"papers": {}, "_summary": {}}

def save_state(state, catalog_total):
    papers = state["papers"]
    passed = sum(1 for v in papers.values() if v.get("status") == "pass")
    failed = sum(1 for v in papers.values() if v.get("status") == "fail")
    state["_summary"] = {
        "catalog_total": catalog_total,
        "checked_total": len(papers),
        "passed": passed,
        "failed": failed,
        "remaining_never_checked": max(catalog_total - len(papers), 0),
        "updated_at": now_iso(),
    }
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=1,
                                     sort_keys=True) + "\n", encoding="utf-8")

def needs_check(paper, entry):
    if not entry:
        return True
    if entry.get("status") != "pass":
        return True
    if entry.get("fingerprint") != fingerprint(paper):
        return True
    try:
        checked = datetime.strptime(entry.get("checked_at", ""),
                                    "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except Exception:
        return True
    return datetime.now(timezone.utc) - checked > timedelta(days=STALE_DAYS)

def select_papers(catalog, state, recent, slugs):
    if slugs:
        wanted = [s.strip() for s in slugs.split(",") if s.strip()]
        return [catalog.get(s, {"slug": s, "missing_from_catalog": True})
                for s in wanted], 0
    ordered = sorted(catalog.values(), reverse=True,
                     key=lambda p: p.get("published_at") or p.get("date") or "")
    if recent == 0:
        return ordered, 0
    todo = [p for p in ordered if needs_check(p, state["papers"].get(p["slug"]))]
    failed = [p for p in todo
              if state["papers"].get(p["slug"], {}).get("status") == "fail"]
    rest = [p for p in todo if p not in failed]
    queue = failed + rest
    return queue[:recent], max(len(queue) - recent, 0)

def self_test():
    good = ("<html><head><title>Good Paper | Dragonfly</title>"
            '<link rel="canonical" href="https://andradepsa.github.io/dragonfly-game/articles/good-paper/">'
            '<meta name="description" content="x"></head><body><h1>Good Paper</h1>'
            "<h2>Abstract</h2><p>" + "word " * 800 + " $$x^2$$</p><h2>Method</h2><p>m</p>"
            "<h2>Results</h2><p>r</p><h2>References</h2><p>ref</p>"
            "<figure><figcaption>Figure 1. A</figcaption></figure>"
            "Dragonfly code: Dragonfly-AbCd1234</body></html>")
    bad = ("<html><head><title>Error 1101</title></head><body><h1></h1>"
           "<p>Worker threw exception \\frac{1}{2} undefined</p>"
           '<span class="katex-error">ParseError</span>'
           "<figure><figcaption>Figure 1. Same</figcaption></figure>"
           "<figure><figcaption>Figure 1. Same</figcaption></figure>"
           '<div id="a"></div><div id="a"></div><img src="x.png">'
           "</body></html>")
    good_err = validate_html(good, "good-paper", "Good Paper")
    bad_err = validate_html(bad, "bad-paper", "Bad Paper")
    good_json = {
        "slug": "good-paper", "title": "Good Paper",
        "abstract": "a " * 80, "keywords": ["k1"], "classification": ["X"],
        "author": "Paulo Sérgio de Andrade", "orcid": "0009-0007-6299-2008",
        "code": "Dragonfly-AbCd1234",
        "sections": [{"title": "Introduction", "text": "t $$x^2$$"},
                     {"title": "Method", "text": "t"},
                     {"title": "References", "text": "t"}],
        "references": [{"authors": "A", "title": "R", "year": 2020}],
        "figures": [{"caption": "Figure 1. A"}],
        "tables": [{"caption": "Table 1. B"}],
    }
    bad_json = {
        "slug": "other-paper", "title": "Wrong Title", "abstract": "short",
        "keywords": [], "classification": "not-a-list", "author": "",
        "orcid": "123", "code": "Dragonfly-!!",
        "sections": [{"title": "Intro", "text": ""},
                     {"title": "Intro", "text": "t $$unbalanced"}],
        "references": [],
        "figures": [{"caption": "Figure 1. Same"}, {"caption": "Figure 1. Same"}],
        "tables": "not-a-list",
    }
    good_jerr = validate_json(good_json, "good-paper", "Good Paper")
    bad_jerr = validate_json(bad_json, "bad-paper", "Bad Paper")
    print(f"SELF-TEST good page errors: {good_err}")
    print(f"SELF-TEST bad page errors ({len(bad_err)}):")
    for e in bad_err:
        print(f"  - {e}")
    print(f"SELF-TEST good JSON errors: {good_jerr}")
    print(f"SELF-TEST bad JSON errors ({len(bad_jerr)}):")
    for e in bad_jerr:
        print(f"  - {e}")
    broken = '{"slug": "good-paper", "title": "Good Paper" "keywords": ["k1",],}'
    repaired, repaired_text = repair_json_text(broken)
    repair_ok = isinstance(repaired, dict) and repaired.get("slug") == "good-paper" \
        and repaired.get("keywords") == ["k1"]
    print(f"SELF-TEST json-repair broken JSON corrected: {repair_ok} -> {repaired_text}")
    ok = not good_err and len(bad_err) >= 5 and not good_jerr and len(bad_jerr) >= 8 and repair_ok
    print("SELF-TEST", "PASS (bad blocked, good passed)" if ok else "FAIL")
    return 0 if ok else 1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--recent", type=int, default=25)
    ap.add_argument("--slugs", default="")
    ap.add_argument("--central", default=CENTRAL)
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--retry-delay", type=int, default=20)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    catalog = load_catalog()
    state = load_state()
    print(f"Discipline catalog: {len(catalog)} papers; "
          f"history: {len(state['papers'])} already checked")
    papers, remaining = select_papers(catalog, state, args.recent, args.slugs)
    skipped = len(catalog) - len(papers) - remaining if not args.slugs else 0
    print(f"Checking {len(papers)} central papers at {args.central} "
          f"(skipped already-passed unchanged: {max(skipped, 0)}, "
          f"remaining needing check after this run: {remaining})")
    _qf=Path('central-quarantine.json')
    _q=json.loads(_qf.read_text(encoding='utf-8')) if _qf.exists() else []
    _qs={x['slug']:x for x in _q if isinstance(x,dict) and x.get('slug')}
    _quarantined=[x for x in papers if x['slug'] in _qs]
    [print('QUARANTINE '+x['slug']+': '+str(_qs[x['slug']].get('reason','missing source'))+' ('+str(_qs[x['slug']].get('discipline',''))+')') for x in _quarantined]
    papers=[x for x in papers if x['slug'] not in _qs] if _quarantined and len(_quarantined)<len(papers) else papers
    print('quarantine: '+str(len(_quarantined))+' papers without source, not counted as failures')
    failures, pending = {}, papers
    for attempt in range(args.retries + 1):
        failures = {}
        with ThreadPoolExecutor(max_workers=6) as pool:
            for slug, errors in pool.map(lambda p: check_paper(p, args.central), pending):
                if errors:
                    failures[slug] = errors
                else:
                    print(f"PASS {slug}")
        if not failures or attempt == args.retries:
            break
        print(f"Retry {attempt + 1}/{args.retries} for {sorted(failures)} in {args.retry_delay}s")
        time.sleep(args.retry_delay)
        pending = [p for p in papers if p["slug"] in failures]
    checked_at = now_iso()
    for paper in papers:
        slug = paper["slug"]
        errors = failures.get(slug, [])
        state["papers"][slug] = {
            "status": "fail" if errors else "pass",
            "errors": errors,
            "checked_at": checked_at,
            "fingerprint": fingerprint(paper),
            "title": paper.get("title", ""),
            "discipline": paper.get("discipline", ""),
            "published_at": paper.get("published_at") or paper.get("date") or "",
            "central_url": paper.get("url") or f"{args.central}/articles/{slug}/",
        }
    save_state(state, len(catalog))
    for slug, errors in sorted(failures.items()):
        print(f"FAIL {slug} {state['papers'][slug].get('central_url', '')}")
        for e in errors:
            print(f"  - {e}")
    print(f"RESULT: {len(papers) - len(failures)}/{len(papers)} passed, "
          f"{len(failures)} failed, remaining needing check: {remaining}")
    _write_report_from_main(args, papers, failures, catalog, remaining); return 1 if failures else 0

if __name__ == "__main__":
    pass  # v2: guard movido para o fim, depois das funcoes do relatorio

# --- check_central v2 2026-12-22 20:40 America/Sao_Paulo: relatorio de erros em arquivo ---
def _now_sp():
    try:
        from zoneinfo import ZoneInfo
        tz = ZoneInfo('America/Sao_Paulo')
    except Exception:
        tz = timezone(timedelta(hours=-3))
    return datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S %Z')

def build_report(entrada, paginas, resumo, prova):
    return {'versao': 2, 'gerado_em': _now_sp(), 'fuso': 'America/Sao_Paulo', 'entrada': entrada, 'saida_resumo': resumo, 'prova': prova, 'paginas': paginas}

def render_report_md(r):
    L = ['# Relatorio de erros - check_central v2', '', f"Data/hora: {r['gerado_em']} ({r['fuso']})", '', '## Entrada']
    L += [f'- {k}: {v}' for k, v in r['entrada'].items()]
    L += ['', '## Saida / resumo']
    L += [f'- {k}: {v}' for k, v in r['saida_resumo'].items()]
    L += ['', '## Prova']
    L += [f'- {k}: {v}' for k, v in r['prova'].items()]
    L += ['', '## Erro exato por pagina']
    for p in r['paginas']:
        L.append(f"### {p['status']} {p['slug']}")
        L.append(f"- titulo: {p.get('title','')}")
        L.append(f"- disciplina: {p.get('discipline','')}")
        L.append(f"- url: {p.get('url','')}")
        L += [f'- erro: {e}' for e in p['erros']] or ['- erro: nenhum']
        L.append('')
    return '\n'.join(L)

def write_report(report, json_path=REPORT_JSON, md_path=REPORT_MD):
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    md_path.write_text(render_report_md(report), encoding='utf-8')
    print(f'REPORT written: {json_path} + {md_path}')
    return json_path, md_path
    
def _categorias(paper, erros):
    txt = ' '.join(erros).lower()
    def st(*keys):
        return 'FAIL' if any(k in txt for k in keys) else 'PASS'
    return {
        'pagina': st('title','canonical','section','empty href','broken link','fetch failed','http '),
        'json': st('json','structured data','schema.org','@type','identifier','abstract','keywords'),
        'pdf': st('pdf'),
        'latex': st('latex','tex link','.tex'),
        'indexador': 'PASS' if paper.get('slug') and paper.get('title') and paper.get('discipline') else 'FAIL',
    }

def _write_report_from_main(args, papers, failures, catalog, remaining):
    paginas = []
    for p in papers:
        slug = p.get('slug','')
        erros = list(failures.get(slug, []))
        paginas.append({'slug': slug, 'title': p.get('title',''), 'discipline': p.get('discipline',''), 'url': p.get('central_url') or p.get('url') or f"{CENTRAL}/articles/{slug}/", 'status': 'FAIL' if erros else 'PASS', 'categorias': _categorias(p, erros), 'erros': erros})
    passed = len(papers) - len(failures)
    report = build_report(
        {'central': CENTRAL, 'lote_conferido': len(papers), 'catalogo_total': len(catalog), 'recent': getattr(args,'recent',None), 'slugs': getattr(args,'slugs',None), 'ordem': 'indexador primeiro, verificador depois; sem disparo manual do indexador'},
        paginas,
        {'conferidas': len(papers), 'passaram': passed, 'falharam': len(failures), 'restantes': remaining},
        {'resultado': f'RESULT: {passed}/{len(papers)} passed, {len(failures)} failed, remaining needing check: {remaining}', 'arquivos': 'program/check_central_relatorio.json + program/check_central_relatorio.md', 'estado': 'program/check_central_state.json'},
    )
    return write_report(report)

if __name__ == '__main__':
    sys.exit(main())

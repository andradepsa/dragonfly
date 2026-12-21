"""Separate central-site verifier/corrector for Dragonfly (standalone).

NOT part of production: nothing in production calls this file, and
deleting/disabling it or its workflow cannot affect publishing or the
other AIs. It runs alone (schedule/manual, check-central.yml), finds
the most recently published discipline papers by itself, and checks
each whole central page: discipline catalog x central existence,
HTTP status / Error 1101 / 5xx, title/H1 vs discipline, canonical,
meta description, sections, raw formulas, duplicated captions/ids,
identifiers (Dragonfly code, DOI, ORCID), broken internal links,
PDF/LaTeX links, JS/CSS library assets, images, placeholders.
Exit 1 with the exact error per paper. The separate workflow then
triggers the existing sync-central once (if none queued/running) to
correct missing/1101 papers and reports the rest.
Usage: python3 program/check_central.py [--recent N] [--slugs a,b]
       python3 program/check_central.py --self-test
"""
import argparse, html as htmlmod, json, re, sys, time
import urllib.request, urllib.error
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse

CENTRAL = "https://d-fly.pages.dev"
ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "dragonfly-check-central/1.0"}
ERROR_MARKERS = ["Error 1101", "Worker threw exception", "Error 500",
                 "Internal Server Error", "Bad Gateway"]
PLACEHOLDERS = ["[object Object]", "{{title}}", "{{slug}}", "Lorem ipsum",
                "TODO:", "FIXME:", "undefined</", ">undefined<", ">NaN<"]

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
    visible = re.sub(r"<(script|style|code|pre)[^>]*>.*?</\1>", " ", page, flags=re.S | re.I)
    patterns = [(r"\$\$", "$$"), (r"\\\\\(", "\\("), (r"\\\\\[", "\\["),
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
    url = f"{central}/articles/{slug}/"
    errors = []
    if paper.get("missing_from_catalog"):
        errors.append("slug not found in any discipline articles.json catalog")
    status, ctype, body = fetch(url)
    page = body.decode("utf-8", "replace")
    if status != 200:
        marker = next((m for m in ERROR_MARKERS if m.lower() in page.lower()), "")
        errors.append(f"central page HTTP {status} {marker} at {url}".strip())
        return slug, errors
    if "html" not in ctype.lower():
        errors.append(f"central page wrong content-type ({ctype}): {url}")
    errors += validate_html(page, slug, title, central)
    hosts = (urlparse(central).netloc, "andradepsa.github.io")
    urls = [u for u in collect_urls(page, url) if urlparse(u).netloc in hosts]
    if not any(urlparse(u).path.lower().endswith(".pdf") for u in urls):
        errors.append("no PDF download link on central page")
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
                papers[it["slug"]] = it
    return papers

def self_test():
    good = ("<html><head><title>Good Paper | Dragonfly</title>"
            '<link rel="canonical" href="https://d-fly.pages.dev/articles/good-paper/">'
            '<meta name="description" content="x"></head><body><h1>Good Paper</h1>'
            "<h2>Abstract</h2><p>" + "word " * 800 + "</p><h2>Method</h2><p>m</p>"
            "<h2>Results</h2><p>r</p><h2>References</h2><p>ref</p>"
            "<figure><figcaption>Figure 1. A</figcaption></figure>"
            "Dragonfly code: Dragonfly-AbCd1234</body></html>")
    bad = ("<html><head><title>Error 1101</title></head><body><h1></h1>"
           "<p>Worker threw exception $$x^2$$ \\frac{1}{2} undefined</p>"
           "<figure><figcaption>Figure 1. Same</figcaption></figure>"
           "<figure><figcaption>Figure 1. Same</figcaption></figure>"
           '<div id="a"></div><div id="a"></div><img src="x.png">'
           "</body></html>")
    good_err = validate_html(good, "good-paper", "Good Paper")
    bad_err = validate_html(bad, "bad-paper", "Bad Paper")
    print(f"SELF-TEST good page errors: {good_err}")
    print(f"SELF-TEST bad page errors ({len(bad_err)}):")
    for e in bad_err:
        print(f"  - {e}")
    ok = not good_err and len(bad_err) >= 5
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
    print(f"Discipline catalog: {len(catalog)} papers")
    if args.slugs:
        wanted = [s.strip() for s in args.slugs.split(",") if s.strip()]
        papers = [catalog.get(s, {"slug": s, "missing_from_catalog": True}) for s in wanted]
    else:
        papers = sorted(catalog.values(), reverse=True,
                        key=lambda p: p.get("published_at") or p.get("date") or "")
        if args.recent:
            papers = papers[:args.recent]
    print(f"Checking {len(papers)} central pages at {args.central}")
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
    for slug, errors in sorted(failures.items()):
        print(f"FAIL {slug} {args.central}/articles/{slug}/")
        for e in errors:
            print(f"  - {e}")
    print(f"RESULT: {len(papers) - len(failures)}/{len(papers)} passed, {len(failures)} failed")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())

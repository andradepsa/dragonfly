#!/usr/bin/env python3
"""Regenerate showcase to international scholarly-publishing standard.

Emits index.html + scoreboard.html + sources.html (theoretical base subpage) + policies.html + robots.txt + sitemap.xml + oai.xml
(OAI-PMH Identify/ListRecords, Dublin Core) + feed.xml (Atom).
Metadata: Dublin Core, Highwire citation_*, Open Graph, JSON-LD
(schema.org Periodical). No invented registrations.
English only.
"""
import json, html, datetime, re, math, shutil, urllib.parse, urllib.request, hashlib, string
from common import R, CFG, PATTERN, slugify as _disc_slug, minify_html, mint_code, site_nav, SITE_NAV_CSS, bare_code, display_code, CODE_ALPHABET

# SINGLE PATTERN: shared assets live only in the central pattern; every
# showcase generation refreshes the output copies in the data root.
for _asset in ("stats.js","reader-map.js","organograma.html","article-inbox/README.md","article-inbox/schedule.md"):
    _src = PATTERN / _asset
    if _src.exists() and (R / _asset).resolve() != _src.resolve():
        (R / _asset).parent.mkdir(parents=True, exist_ok=True); shutil.copy(_src, R / _asset)
# organograma.html is a shared asset with no SEO head: inject it here, per
# site base, so every copy is born indexable (canonical/OG/Twitter/DC/JSON-LD).
_org = R / "organograma.html"
if _org.exists():
    _t = _org.read_text(encoding="utf-8")
    if 'rel="canonical"' not in _t:
        _b = CFG["site_base"].rstrip("/") + "/"; _u = _b + "organograma.html"
        _d = "How Dragonfly works: single central pattern, 14 discipline projects, automatic publishing line and quality gates."
        _ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage",
            "name": "Dragonfly — Organization Chart", "url": _u, "description": _d,
            "inLanguage": "en", "isPartOf": {"@type": "Periodical", "name": "Dragonfly",
            "url": "https://d-fly.pages.dev/"}}, ensure_ascii=False,separators=(",",":"))
        _seo = (f'<meta name="description" content="{_d}">'
            f'<link rel="canonical" href="{_u}">'
            '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
            f'<link rel="alternate" hreflang="en" href="{_u}"><link rel="alternate" hreflang="x-default" href="{_u}">'
            '<meta name="DC.title" content="Dragonfly — Organization Chart">'
            f'<meta name="DC.description" content="{_d}"><meta name="DC.language" content="en">'
            f'<meta name="DC.identifier" content="{_u}">'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Dragonfly">'
            '<meta property="og:title" content="Dragonfly — Organization Chart">'
            f'<meta property="og:description" content="{_d}"><meta property="og:url" content="{_u}">'
            '<meta property="og:locale" content="en_US">'
            '<meta property="og:image" content="https://d-fly.pages.dev/og-image.png">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="Dragonfly — scientific articles">'
            '<meta name="twitter:card" content="summary_large_image">'
            '<meta name="twitter:title" content="Dragonfly — Organization Chart">'
            f'<meta name="twitter:description" content="{_d}">'
            '<meta name="twitter:image" content="https://d-fly.pages.dev/og-image.png">'
            f'<script type="application/ld+json">{_ld}</script>')
        _org.write_text(minify_html(_t.replace("</title>", "</title>" + _seo, 1)), encoding="utf-8")
    else:
        _org.write_text(minify_html(_t), encoding="utf-8")
    _t = _org.read_text(encoding="utf-8")
    _t = re.sub(r'<nav aria-label="Site".*?</nav>', site_nav(), _t, count=1, flags=re.S)
    if "nav.sitenav" not in _t:
        _t = _t.replace("</style>", SITE_NAV_CSS + "nav.sitenav a{color:#f5a623}</style>", 1)
    _org.write_text(minify_html(_t), encoding="utf-8")
    _t = _org.read_text(encoding="utf-8")
    _t = re.sub(r'<nav aria-label="Site".*?</nav>', site_nav(), _t, count=1, flags=re.S)
    if "nav.sitenav" not in _t:
        _t = _t.replace("</style>", SITE_NAV_CSS + "nav.sitenav a{color:#f5a623}</style>", 1)
    _org.write_text(minify_html(_t), encoding="utf-8")
arts = []
if (R / "articles.json").exists():
    arts = json.loads((R / "articles.json").read_text(encoding="utf-8"))
name = CFG.get("project", "Dragonfly")
base = CFG["site_base"].rstrip("/") + "/"
orcid = CFG["author_orcid"]; orcid_url = CFG["author_orcid_url"]
issn = CFG.get("issn", "PENDING-ISSN-REGISTRATION")
license_url = CFG.get("license_url", "https://creativecommons.org/licenses/by/4.0/")
license_name = CFG.get("license", "CC BY 4.0")
desc = (f"{name}: a science communication website with scientific articles of "
        "10 to 15 pages across 14 disciplines, in English, with a Dragonfly code, "
        "open PDF and LaTeX.")
def _long_date(a):
    v=str(a.get("published_long") or "")
    if v: return v
    iso=str(a.get("published_at") or "")
    try:
        dt=datetime.datetime.fromisoformat(iso.replace("Z","+00:00"))
        return f"{dt.day} {dt.strftime('%B')} {dt.year}, {dt:%H:%M} UTC (GMT)"
    except ValueError:
        return ""
# Central showcase aggregates every discipline project present locally, so the
# static HTML (search robots / no-JavaScript readers) lists the real articles;
# the script below still refreshes it live. A discipline showcase lists only
# its own articles, where "none yet" can be the truth (Portuguese/English).
_is_central = bool(CFG.get("projects"))
_all_arts = [dict(a, _base="https://d-fly.pages.dev/", _file_base=base) for a in arts]
if _is_central:
    for _p in CFG["projects"]:
        _f = R / "projects" / _p["repository"] / "articles.json"
        _rows = None
        if _f.exists():
            try: _rows = json.loads(_f.read_text(encoding="utf-8"))
            except (ValueError, OSError): _rows = None
        if _rows is None:
            # The central REPOSITORY has no projects/ folder: without this
            # fetch, regenerating the central site there listed 0 articles
            # and wiped home/listing/feed/OAI/sitemap. Local copy wins
            # (offline tests); live discipline articles.json is the fallback.
            try:
                with urllib.request.urlopen(_p["articles_json"], timeout=20) as _r:
                    _rows = json.loads(_r.read().decode("utf-8"))
                if not isinstance(_rows, list): raise ValueError("articles.json is not a list")
            except Exception as _ex:
                # Fail closed (v38 re-audit): a network failure must never
                # regenerate the central listing without this discipline
                # (proved: 12 -> 0, exit 0). Keep the published site as is.
                raise SystemExit(f"central showcase aborted: cannot fetch {_p['articles_json']} ({_ex}); listing left untouched")
        _all_arts += [dict(a, _base="https://d-fly.pages.dev/", _file_base=_p["url"], _repo=_p["repository"]) for a in _rows if isinstance(a, dict)]
_all_arts.sort(key=lambda a: str(a.get("published_at", "")), reverse=True)
# Own resolver codes (Paulo 2026-12-21): Dragonfly- + 12 chars upper+lower+
# digits, minted ONCE, kept in central code-registry.json (slug -> bare 12);
# regeneration never changes a code. The first 12 papers had 10-char codes
# already shown: each was extended once, deterministically, by 2 chars
# (old 10 kept as prefix) and the old 10 stays in code-legacy.json so it
# still resolves. New papers may arrive with a code from publish_batch.
_code_reg_path = R / "code-registry.json"
_code_reg = {}
if _code_reg_path.exists():
    try: _code_reg = json.loads(_code_reg_path.read_text(encoding="utf-8"))
    except (ValueError, OSError): _code_reg = {}
_legacy_path = R / "code-legacy.json"
_legacy = {}
if _legacy_path.exists():
    try: _legacy = json.loads(_legacy_path.read_text(encoding="utf-8"))
    except (ValueError, OSError): _legacy = {}
def _extend12(_slug, _old):
    _h = hashlib.sha256(f"{_slug}:{_old}".encode()).digest()
    return _old + CODE_ALPHABET[_h[0] % 62] + CODE_ALPHABET[_h[1] % 62]
_taken = {bare_code(c) for c in _code_reg.values()} | {bare_code(c) for c in _legacy.values()} | {bare_code(a.get("code")) for a in _all_arts if a.get("code")}
_seen_code = {}
for _a in _all_arts:
    _slug = _a.get("slug", "")
    if not _slug: continue
    _code = bare_code(_code_reg.get(_slug) or _a.get("code"))
    if _code and len(_code) == 10 and _is_central:
        _legacy[_slug] = _code; _code = _extend12(_slug, _code)
    if not _code and _is_central:
        _code = mint_code(_taken); _taken.add(_code)
    if _code:
        if _code in _seen_code and _seen_code[_code] != _slug:
            raise SystemExit(f"duplicate Dragonfly code {_code} for {_slug} and {_seen_code[_code]}")
        _seen_code[_code] = _slug; _a["code"] = _code
        if _legacy.get(_slug): _a["legacy_code"] = _legacy[_slug]
        if _is_central: _code_reg[_slug] = _code
if _is_central:
    # Single paper page (Paulo 2026-12-21): central data/<slug>.json is
    # the only per-paper upload; the Worker mounts paper.html from it.
    # Local discipline copy wins; live article.json is the fallback.
    # v63: a paper published before article.json existed must not abort
    # the whole central sync (that left its code unregistered: resolver
    # 404). Register code/listing anyway, link to the discipline page,
    # and skip only its central data file until article.json appears.
    from paper_template import write_template as _write_paper_template
    _write_paper_template(R)
    (R / "data").mkdir(exist_ok=True)
    for _a in _all_arts:
        _slug = _a.get("slug", "")
        if not _slug: continue
        _local = R / "projects" / _a.get("_repo", "") / "articles" / _slug / "article.json"
        _dst = R / "data" / f"{_slug}.json"
        if _local.exists():
            _obj = json.loads(_local.read_text(encoding="utf-8"))
        elif _dst.exists():
            _obj = json.loads(_dst.read_text(encoding="utf-8"))
        else:
            _obj = None
            for _u in (_a.get("_file_base", "") + f"articles/{_slug}/article.json",
                       f"https://raw.githubusercontent.com/andradepsa/{_a.get('_repo','')}/main/articles/{_slug}/article.json"):
                try:
                    with urllib.request.urlopen(_u, timeout=20) as _r:
                        _obj = json.loads(_r.read().decode("utf-8")); break
                except Exception:
                    continue
            if _obj is None:
                _a["_base"] = _a.get("_file_base") or _a.get("_base", "")
                print(f"warning: no article.json for {_slug}; code registered, linking to discipline page")
                continue
        _obj["code"] = display_code(_a.get("code", ""))
        _obj["canonical"] = f"https://d-fly.pages.dev/articles/{_slug}/"
        _fb = (_a.get("_file_base") or base).rstrip("/")
        _obj["pdf_url"] = f"{_fb}/articles/{_slug}/article.pdf"
        _obj["tex_url"] = f"{_fb}/articles/{_slug}/article.tex"
        _dst.write_text(json.dumps(_obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
if _is_central:
    _code_reg_path.write_text(json.dumps(_code_reg, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    _legacy_path.write_text(json.dumps(_legacy, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
# All-articles listing (Central de Estudos layered-index pattern): light entry
# with counts + paginated per-discipline listing, born ready for 10k/1M papers.
# Static pages (SEO/no-JS): central all-disciplines listing 10/page with
# pagination, filter and search (Paulo 2026-12-20); discipline listing
# 100/page. Lightweight index shards of 1000 (no abstracts) so
# home/scoreboard/search fetch only a manifest/shards, never everything.
LIST_PAGE_SIZE = 10 if _is_central else 100
INDEX_SHARD_SIZE = 1000
_listing = _all_arts  # central: every discipline; discipline repo: only its own
_listing_total = len(_listing)
_listing_pages = max(1, math.ceil(_listing_total / LIST_PAGE_SIZE))
_disc_name = CFG.get("discipline") or ""
_listing_title = f"All {_disc_name} articles" if _disc_name else "All articles"
def _light(a):
    d = {k: a.get(k, "") for k in
         ("slug","title","discipline","published_at","published_long","article_type","code","legacy_code","author")}
    if _is_central:  # central search results link to the discipline site
        d["base"] = a.get("_base", "")
    return d
cards = "".join(
    f'<li><a href="{a.get("_base","")}articles/{a.get("slug","")}/">{html.escape(a.get("title",""))}</a>'
    f' — Dragonfly {html.escape(a.get("discipline",""))}'
    + (f' · Published <time datetime="{html.escape(str(a.get("published_at","")))}">{html.escape(_long_date(a))}</time>' if a.get("published_at") else "")
    + (f' · {html.escape(display_code(a["code"]))}' if a.get("code") else "")
    + '</li>' for a in _all_arts[:12]
) or ("<li>Loading articles…</li>" if _is_central else
      "<li>No articles published yet. First batch in preparation.</li>")
disc = "".join(
    f'<li><a href="articles/?discipline={urllib.parse.quote_plus(p["discipline"])}">'
    f'Dragonfly {html.escape(p["discipline"])}</a></li>'
    for p in CFG.get("projects", [])) or \
       "".join(f"<li>Dragonfly {html.escape(d)}</li>" for d in CFG["disciplines"])

ld = {
    "@context": "https://schema.org", "@type": "Periodical",
    "name": name, "url": base, "description": desc, "inLanguage": "en",
    "isAccessibleForFree": True, "license": license_url,
    "publisher": {"@type": "Person", "@id": orcid_url, "sameAs": orcid_url,
                  "url": "https://www.matematico10.com.br/"},
    "hasPart": [{"@type": "WebSite", "name": p["name"], "url": p["url"]}
                for p in CFG.get("projects", [])],
}
if not issn.startswith("PENDING"):
    ld["issn"] = issn

OG_IMAGE = "https://d-fly.pages.dev/og-image.png"
def head_extra_for(url, title, page_desc):
    return f"""<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="author" content="{orcid_url}">
<link rel="license" href="{license_url}">
<link rel="alternate" type="application/atom+xml" title="{name} articles" href="feed.xml">
<link rel="sitemap" type="application/xml" href="sitemap.xml">
<meta name="DC.title" content="{title}">
<meta name="DC.creator" content="{orcid_url}">
<meta name="DC.subject" content="science communication; scientific articles; open access">
<meta name="DC.description" content="{page_desc}">
<meta name="DC.publisher" content="{orcid_url}">
<meta name="DC.type" content="Periodical">
<meta name="DC.format" content="text/html">
<meta name="DC.identifier" content="{url}">
<meta name="DC.language" content="en">
<meta name="DC.rights" content="{license_name} {license_url}">
<meta name="citation_journal_title" content="{name}">
<meta name="citation_language" content="en">{'' if issn.startswith('PENDING') else chr(10)+f'<meta name="citation_issn" content="{issn}">'}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{name}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{page_desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dragonfly — scientific articles">
<meta property="og:image:type" content="image/png">
<meta property="og:image:secure_url" content="{OG_IMAGE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{page_desc}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="Dragonfly — scientific articles">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",",":"))}</script>"""

CSS = (":root{--bg:#0b0e17;--card:#121827;--text:#eaeef5;--muted:#a8b6cc;--gold:#f5a623;"
       "--gold-d:#c47b10;--gold-hi:#ffc857;--border:rgba(255,255,255,.07);"
       "--shadow:0 8px 24px rgba(0,0,0,.45)}*{box-sizing:border-box}"
       "body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--bg);"
       "color:var(--text);max-width:860px;margin:auto;padding:24px;line-height:1.6}"
       "header,footer{background:var(--card);border:1px solid var(--border);border-radius:16px;"
       "box-shadow:var(--shadow);padding:20px 24px}h1{color:var(--gold);margin-top:0}"
       "h2{color:var(--gold-hi)}a{color:var(--gold)}a:hover{color:var(--gold-hi)}"
       "a:focus-visible{outline:3px solid var(--gold-hi);outline-offset:2px}"
       "footer{color:var(--muted);margin-top:32px}.grid{columns:2;padding-left:20px}"
       ".grid li{margin:6px 0}"+SITE_NAV_CSS+
       ".skip{position:absolute;left:-9999px}.skip:focus{position:static}"
       "@media(max-width:560px){.grid{columns:1}}"
       "@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}")

# Theoretical base sources, visible to every author/AI entering the project.
# Generated from the registry itself, so page and pre-test never disagree.
_src_file = PATTERN / "theoretical-base-sources.json"
if _src_file.exists():
    _reg = json.loads(_src_file.read_text(encoding="utf-8"))
    _general = [s["name"] for s in _reg["sources"] if "*" in s.get("disciplines", [])]
    _by_disc = "".join(
        f"<li><strong>{html.escape(d)}:</strong> {html.escape(', '.join(v))}</li>"
        for d, v in _reg.get("discipline_bases", {}).items())
    sources_html = (
        '<h2 id="theoretical-base-sources">Theoretical base sources</h2>'
        '<p><strong>For authors and AIs entering this project:</strong> these are the '
        'recognized scientific sources available as the theoretical base of every '
        'article, beyond BNCC (BNCC is curricular alignment only and never counts '
        'as theoretical base). Every article needs at least 3 references from these '
        'sources, at least 2 distinct ones, with the Theoretical Background citing '
        'at least 2 distinct ones — the pre-test enforces it. Full registry: '
        f'<a href="{"theoretical-base-sources.json" if _is_central else "https://d-fly.pages.dev/theoretical-base-sources.json"}">theoretical-base-sources.json</a> '
        f'({len(_reg["sources"])} sources).</p>'
        f'<p><strong>General sources (all disciplines):</strong> '
        f'{html.escape(", ".join(_general))}.</p>'
        f'<p><strong>Sources by discipline:</strong></p><ul>{_by_disc}</ul>')
else:
    sources_html = ""

footer = (f"<footer>{name} · Paulo Sérgio de Andrade · ORCID "
          f'<a href="{orcid_url}">{orcid}</a> · '
          f'<a href="https://www.matematico10.com.br/">matematico10.com.br</a></footer>')
nav = site_nav()

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Science Communication and Scientific Articles</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{base}">
<meta name="theme-color" content="#0b0e17">
<link rel="preconnect" href="https://andradepsa.github.io" crossorigin>
{head_extra_for(base, name + " — Science Communication and Scientific Articles", desc)}
<style>{CSS}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name}</h1><p><strong>A science communication website</strong> with scientific articles of 10 to 15 pages, across 14 disciplines, in English (ORCID <a href="{orcid_url}">{orcid}</a>). Every article carries one persistent identifier — its <strong>Dragonfly code</strong> — with open PDF and LaTeX files. <span id="dg-total" style="opacity:.75"></span></p></header>
{nav}<main id="main">
<h2>Disciplines</h2><ul class="grid">{disc}</ul>
<h2>Papers</h2><p><label>Search <input id="dg-q" type="search" placeholder="code, title or author"></label> <button id="dg-go" type="button">Search</button></p><ul id="dg-articles">{cards}</ul><p><button id="dg-prev" type="button">‹ Previous</button> <span id="dg-page" aria-live="polite"></span> <button id="dg-next" type="button">Next ›</button></p><p><a href="articles/">All articles ({_listing_total}) →</a></p><script>function dgEsc(s){{return String(s||"").replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})}}var DG_ALL=[],DG_VIEW=[],DG_PAGE=0;function dgRender(){{var chunk=DG_VIEW.slice(DG_PAGE*10,DG_PAGE*10+10);document.getElementById("dg-articles").innerHTML=chunk.map(function(a){{return '<li><a href="'+(a.base||"")+"articles/"+encodeURIComponent(a.slug)+'/">'+dgEsc(a.title)+"</a> — Dragonfly "+dgEsc(a.discipline)+(a.code?" · Dragonfly-"+dgEsc(a.code):"")+"</li>"}}).join("")||"<li>No papers found.</li>";document.getElementById("dg-page").textContent=DG_VIEW.length?("Page "+(DG_PAGE+1)+" of "+Math.max(1,Math.ceil(DG_VIEW.length/10))):"";document.getElementById("dg-prev").disabled=DG_PAGE<=0;document.getElementById("dg-next").disabled=(DG_PAGE+1)*10>=DG_VIEW.length}}function dgShuffle(x){{for(var i=x.length-1;i>0;i--){{var j=Math.floor(Math.random()*(i+1));var t=x[i];x[i]=x[j];x[j]=t}}return x}}function dgSearch(){{var q=document.getElementById("dg-q").value.trim();var bare=q.replace(/^dragonfly-/i,"");var hit=DG_ALL.find(function(a){{return a.code===bare||a.legacy_code===bare}});if(hit&&hit.code)bare=hit.code;if(hit){{location.href="https://d-fly.pages.dev/r/Dragonfly-"+encodeURIComponent(bare);return}}var s=q.toLowerCase();DG_VIEW=s?DG_ALL.filter(function(a){{return (a.title+" "+a.discipline+" Dragonfly-"+(a.code||"")+" "+(a.code||"")+" "+(a.author||"")).toLowerCase().includes(s)}}):DG_ALL;DG_PAGE=0;dgRender()}}document.getElementById("dg-go").onclick=dgSearch;document.getElementById("dg-q").addEventListener("keydown",function(e){{if(e.key==="Enter")dgSearch()}});document.getElementById("dg-prev").onclick=function(){{if(DG_PAGE>0){{DG_PAGE--;dgRender()}}}};document.getElementById("dg-next").onclick=function(){{if((DG_PAGE+1)*10<DG_VIEW.length){{DG_PAGE++;dgRender()}}}};fetch("articles-index.json").then(function(r){{return r.json()}}).then(function(m){{return Promise.all((m.shards||[]).map(function(f){{return fetch(f).then(function(r){{return r.ok?r.json():[]}}).catch(function(){{return[]}})}}))}}).then(function(parts){{DG_ALL=dgShuffle(parts.flat());DG_VIEW=DG_ALL;if(DG_ALL.length)dgRender()}}).catch(function(){{}})</script>
<h2>How to cite</h2><p>Cite the Dragonfly code printed on each article, in the form Dragonfly-&lt;12 characters&gt; (it resolves at d-fly.pages.dev/r/Dragonfly-&lt;code&gt;) The identifier always leads to the same article, even if the address changes.</p>
<h2>Open access</h2><p>All articles are free to read, with open PDF and LaTeX, under <a href="{license_url}">{license_name}</a>. See <a href="policies.html">editorial policies, ethics and licensing</a>.</p><header style="margin-top:32px"><h2>🪰 Dragonfly — Identifier Resolver API</h2><p>Every article carries its own persistent identifier, <code>Dragonfly-&lt;12&gt;</code>. No login is needed:</p><ul><li><code>GET /api/resolve/Dragonfly-&lt;12&gt;</code> — returns the code, title, discipline and URL.</li><li><code>POST /api/register</code> with <code>{{"url":"https://..."}}</code> — registers that exact URL and returns its code; the same URL always returns the same code.</li><li><code>/r/Dragonfly-&lt;12&gt;</code> — redirects to the article.</li></ul><p>Real example: <a href="/api/resolve/Dragonfly-r58dOYbowBYY">GET /api/resolve/Dragonfly-r58dOYbowBYY</a> · <a href="/r/Dragonfly-r58dOYbowBYY">/r/Dragonfly-r58dOYbowBYY</a></p></header>
</main>
{footer}<script>fetch("articles-index.json?v="+Date.now(),{{cache:"no-store"}}).then(r=>r.json()).then(d=>{{document.getElementById("dg-total").textContent="· "+d.total.toLocaleString("en-US")+" papers";}}).catch(()=>{{}});</script></body></html>"""
(R / "index.html").write_text(minify_html(page), encoding="utf-8")

policies = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Editorial Policies, Ethics and Licensing</title>
<meta name="description" content="{name} editorial policy, peer review, publication ethics, licensing, archiving, corrections and accessibility.">
<link rel="canonical" href="{base}policies.html">
<meta name="theme-color" content="#0b0e17">
{head_extra_for(base + "policies.html", name + " — Editorial Policies, Ethics and Licensing", name + " editorial policy, peer review, publication ethics, licensing, archiving, corrections and accessibility.")}
<style>{CSS}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name} — Policies</h1><p><strong>A science communication website</strong> (ORCID <a href="{orcid_url}">{orcid}</a>).</p></header>
{nav}<main id="main">
<h2>About and scope</h2><p>{name} publishes scientific articles of 10 to 15 pages, in English, across 14 disciplines, each with a Dragonfly code and open PDF and LaTeX files.</p>
<h2>Editorial policy and peer review</h2><p>Every article passes an automated pre-test (format, length, language, references with a theoretical base from recognized scientific sources beyond BNCC, identifiers, anti-duplication) and editorial review before publication. Review is editorial; no double-blind external peer review is claimed. Articles that fail the pre-test are not published.</p>
<h2>Publication ethics</h2><p>Following COPE guidance: no plagiarism, no duplicate publication, no fabricated data or references, conflicts of interest must be declared, and authorship follows contribution. Suspected misconduct is investigated and, if confirmed, the article is corrected or retracted with a public notice.</p>
<h2>Corrections and retractions</h2><p>Errors are corrected in place with a dated correction note; the persistent identifiers never change. Retracted articles keep their landing page, marked as retracted, so citations remain resolvable.</p>
<h2>Licensing and copyright</h2><p>Articles are open access under <a href="{license_url}">Creative Commons Attribution 4.0 ({license_name})</a>. Copyright stays with the author; reuse is allowed with attribution.</p>
<h2>Archiving and preservation</h2><p>Each article is preserved as HTML, PDF and LaTeX in a public Git repository, listed in the sitemap, Atom feed and OAI-PMH endpoint, with an append-only identifier registry. Identifier: the Dragonfly code (Dragonfly-&lt;12 characters&gt;), resolving at d-fly.pages.dev/r/.</p>
<h2>Indexing and metadata</h2><p>Pages carry Dublin Core, Highwire citation_* and schema.org JSON-LD metadata, plus sitemap.xml, robots.txt, feed.xml and oai.xml for harvesters. No indexing service listing is claimed until confirmed.</p>
<h2>Accessibility</h2><p>This site aims at WCAG 2.2 AA: semantic landmarks, skip link, visible focus, sufficient contrast, reduced-motion support and full keyboard access.</p>
<h2>Privacy and paper statistics</h2><p>No tracking cookies and no reader accounts. Each paper shows aggregate statistics (views, unique readers, PDF and LaTeX downloads, citation copies, shares, reading completions, average reading time and scroll depth, referrers, countries, approximate city-level reader locations for the map above (coordinates rounded to about 11 km), devices, browsers, operating systems, languages and campaign sources) on its page and on the <a href="stats.html">statistics dashboard</a>. Unique readers use a daily-rotating hash of IP address and user agent; no raw IP address is stored and nobody is tracked across days.</p>
<h2>Contact</h2><p>Editorial contact via <a href="https://www.matematico10.com.br/">matematico10.com.br</a> · ORCID <a href="{orcid_url}">{orcid}</a>.</p>
</main>
{footer}</body></html>"""
(R / "policies.html").write_text(minify_html(policies), encoding="utf-8")

# Theoretical base lives on its OWN subpage (sources.html), linked from home;
# the home page itself stays as originally approved, without this section.
sources_page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Theoretical Base Sources</title>
<meta name="description" content="Recognized scientific sources available as the theoretical base of every {name} article, general and by discipline.">
<link rel="canonical" href="{base}sources.html">
<meta name="theme-color" content="#0b0e17">
{head_extra_for(base + "sources.html", name + " — Theoretical Base Sources", "Recognized scientific sources available as the theoretical base of every " + name + " article, general and by discipline.")}
<style>{CSS}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name} — Theoretical Base Sources</h1><p><strong>A science communication website</strong> (ORCID <a href="{orcid_url}">{orcid}</a>).</p></header>
{nav}<main id="main">
{sources_html}
<p><a href="./">← Home</a></p>
</main>
{footer}</body></html>"""
(R / "sources.html").write_text(minify_html(sources_page), encoding="utf-8")



# Identifier resolver (Paulo 2026-12-21): one more page of the site, English,
# site pattern, lean. Dragonfly code resolves here; external identifiers go
# through n2t.net by the prefix:code method (900+ types).
resolver_page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Identifier Resolver</title>
<meta name="description" content="Paste a Dragonfly code, DOI, ARK, Handle, URN, ORCID or any identifier and open the article it points to.">
<link rel="canonical" href="{base}resolver.html">
<meta name="theme-color" content="#0b0e17">
{head_extra_for(base + "resolver.html", name + " — Identifier Resolver", "Paste a Dragonfly code, DOI, ARK, Handle, URN, ORCID or any identifier and open the article it points to.")}
<style>{CSS}input,button{{background:var(--card);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:10px}}#dg-id{{width:min(520px,100%);font-family:ui-monospace,monospace}}.ex button{{margin:4px 4px 0 0;padding:6px 10px;cursor:pointer}}#dg-out{{margin-top:14px;word-break:break-all}}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name} — Identifier Resolver</h1><p>Paste any identifier code and open the article it points to. Nothing to install.</p></header>
{nav}<main id="main">
<p><label>Identifier <input id="dg-id" type="text" placeholder="Dragonfly-SzPM65PEGhQE, doi:10.15488/4316, ark:/13960/t21c9gb80" autocomplete="off"></label> <button id="dg-go" type="button">Resolve</button></p>
<p class="ex">Try: <button type="button" data-ex="Dragonfly-SzPM65PEGhQE">Dragonfly-SzPM65PEGhQE</button><button type="button" data-ex="ark:/13960/t21c9gb80">ark:/13960/t21c9gb80</button><button type="button" data-ex="doi:10.15488/4316">doi:10.15488/4316</button></p>
<div id="dg-out" aria-live="polite"></div>
<h2>What resolves here</h2>
<p><strong>Dragonfly</strong> code (fixed part <code>Dragonfly-</code> plus 12 characters, upper and lower case letters and digits, printed on every article; the bare 12 characters also work, and the earlier 10-character codes still resolve) resolves on this site. External identifiers resolve through <a href="https://n2t.net/">n2t.net</a> by the <code>prefix:code</code> method, covering 900+ identifier types: DOI, ARK, Handle, URN, PURL, ORCID, ISNI, ROR, ISBN, arXiv, PMID, PMCID and many more. A bare DOI, ORCID or arXiv code also works. The identifier only resolves if it was registered with its resolver.</p>
<h2>Free public API</h2>
<p>Anyone may resolve a Dragonfly code from their own program: free, no sign-up, read-only. Send a GET request and get JSON back with the code, title, discipline and article address; an unknown code returns 404 JSON.</p>
<p><code>GET https://d-fly.pages.dev/api/resolve/Dragonfly-SzPM65PEGhQE</code></p>
<p>The bare 12 characters work too: <code>GET https://d-fly.pages.dev/api/resolve/SzPM65PEGhQE</code></p>
<h2>Register a URL, get its code</h2>
<p>Like DOI: register the public https URL of a paper or page and receive its Dragonfly code (<code>Dragonfly-</code> plus 12 characters, upper and lower case letters and digits), free, with no login, no account and no password: just the URL, no personal data. The code is bound to that exact URL: resolving the code returns the URL, and registering the same URL again returns the same code, never a second one. A different URL, even on the same site, gets its own code. We also fetch the page title from the original URL to show with the code; if the title cannot be fetched, the URL is registered without one.</p>
<p><label>URL <input id="dg-url" type="url" placeholder="https://example.org/paper" autocomplete="off"></label> <input id="dg-website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px"> <button id="dg-register" type="button">Register URL</button></p>
<div id="dg-reg-out" aria-live="polite"></div>
<p>Programs can register too: <code>POST https://d-fly.pages.dev/api/register</code> with JSON <code>{{"url":"https://example.org/paper"}}</code> returns the code, the URL and the fetched title as JSON. The public registry export is <code>GET https://d-fly.pages.dev/api/register/export</code>.</p>
<h2>Find a code on the web</h2>
<p>Put a code on an external page or in a comment? If that code is not registered on Dragonfly yet, resolving it above also shows exact web searches for it (Google, Bing and DuckDuckGo, in quotes) so you can find where it was placed. Honest limit: web search only finds a code after a search engine has indexed that page. It is not instant, and it cannot find a code in a private, hidden or login-only place.</p>
<p>Programs can get the same searches as JSON, read-only, no sign-up: <code>GET https://d-fly.pages.dev/api/search/Dragonfly-SzPM65PEGhQE</code></p>
<h2>How the resolver works</h2><p>Register a URL and receive its code; resolve the code and get the URL back. Each Dragonfly code is minted once, without replacement, bound to one exact URL in the Dragonfly registry (one URL, one code), and resolved here code by code to that URL. The model follows NOID (Nice Opaque Identifier), the open-source identifier minter, binder and resolver by John A. Kunze at the California Digital Library (BSD-type licence), adapted to this site: secure randomness, a public registry, and exact web search for a code that is not registered yet. No resolver can find a code hidden in a private, hidden or login-only place: a resolver only returns the URL that was registered for the code.</p>
</main>
{footer}<script>
function dgResolve(v){{v=String(v||"").trim();if(!v)return null;
v=v.replace(/^https?:\\/\\/n2t\\.net\\//i,"").replace(/^https?:\\/\\/doi\\.org\\//i,"doi:");
if(/^https?:\\/\\//i.test(v))return["URL",v];
var dm=v.match(/^(?:dragonfly-)?([A-Za-z0-9]{{10}}(?:[A-Za-z0-9]{{2}})?)$/i);if(dm)return["Dragonfly","https://d-fly.pages.dev/r/Dragonfly-"+dm[1]];
if(/^ark:\\//i.test(v))return["ARK","https://n2t.net/"+v];
if(/^10\\.\\d{{4,9}}\\//.test(v))return["DOI","https://n2t.net/doi:"+v];
if(/^\\d{{4}}-\\d{{4}}-\\d{{4}}-\\d{{3}}[\\dX]$/i.test(v))return["ORCID","https://n2t.net/orcid:"+v];

if(/^\\d{{4}}\\.\\d{{4,5}}(v\\d+)?$/i.test(v))return["arXiv","https://n2t.net/arxiv:"+v];
if(/^[a-z][a-z0-9_-]*:\\S+$/i.test(v))return[v.split(":")[0].toUpperCase(),"https://n2t.net/"+v];
return null}}
function dgSearch(o,code){{var q=encodeURIComponent('"'+code+'"');
var p=document.createElement("p");
p.textContent="Not registered on Dragonfly yet. Search the web for this exact code to find where it was placed: ";
[["Google","https://www.google.com/search?q="+q],["Bing","https://www.bing.com/search?q="+q],
["DuckDuckGo","https://duckduckgo.com/?q="+q]].forEach(function(s,i){{
if(i)p.appendChild(document.createTextNode(" \u00b7 "));
var a=document.createElement("a");a.href=s[1];a.textContent=s[0];a.target="_blank";a.rel="noopener";
p.appendChild(a)}});o.appendChild(p);
var n=document.createElement("p");
n.textContent="Web search only finds the code after a search engine indexes that page: it is not instant, and it cannot find a code in a private, hidden or login-only place.";
o.appendChild(n)}}
function dgShow(){{var v=document.getElementById("dg-id").value,r=dgResolve(v),o=document.getElementById("dg-out");
if(!r){{o.textContent=v.trim()?"Not recognized. Use a Dragonfly code or prefix:code, for example doi:10.15488/4316.":"";return}}
o.innerHTML="";var p=document.createElement("p");p.textContent=r[0]+" \u2192 ";
var a=document.createElement("a");a.href=r[1];a.textContent=r[1];p.appendChild(a);o.appendChild(p);
var b=document.createElement("button");b.type="button";b.textContent="Open article";
b.onclick=function(){{location.href=r[1]}};o.appendChild(b);
if(r[0]==="Dragonfly"){{var code=r[1].split("/r/")[1];
fetch("https://d-fly.pages.dev/api/resolve/"+code).then(function(res){{
if(res.status===404)dgSearch(o,code);
else if(res.ok)return res.json().then(function(d){{var t=document.createElement("p");
t.textContent="Registered: "+(d.title||d.url)+" ("+d.discipline+")";o.appendChild(t)}});
else dgSearch(o,code)}}).catch(function(){{dgSearch(o,code)}})}}}}
document.getElementById("dg-go").onclick=dgShow;
document.getElementById("dg-id").addEventListener("keydown",function(e){{if(e.key==="Enter")dgShow()}});
document.getElementById("dg-register").onclick=function(){{var o=document.getElementById("dg-reg-out"),u=document.getElementById("dg-url").value.trim();o.textContent="Registering\u2026";
fetch("/api/register",{{method:"POST",headers:{{"content-type":"application/json"}},body:JSON.stringify({{url:u,website:document.getElementById("dg-website").value}})}}).then(function(r){{return r.json().then(function(d){{return[ r.ok,d]}})}}).then(function(x){{var ok=x[0],d=x[1];o.innerHTML="";
if(!ok){{o.textContent=d.error||"Registration failed.";return}}
var p=document.createElement("p");p.textContent=(d.existing?"Already registered. Its code is ":"Registered. Its code is ")+d.code+(d.title?" \u2014 "+d.title:"");o.appendChild(p);
var a=document.createElement("a");a.href=d.resolver;a.textContent=d.resolver;o.appendChild(a);
var cp=document.createElement("button");cp.type="button";cp.textContent="Copy code";
cp.onclick=function(){{function done(){{cp.textContent="Copied"}}
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(d.code).then(done,function(){{}});
else{{var t=document.createElement("textarea");t.value=d.code;document.body.appendChild(t);t.select();
try{{document.execCommand("copy");done()}}catch(e){{}}t.remove()}}}};o.appendChild(cp)}}).catch(function(){{o.textContent="Registration failed. Try again."}})}};
document.getElementById("dg-url").addEventListener("keydown",function(e){{if(e.key==="Enter")document.getElementById("dg-register").click()}});
document.querySelectorAll("[data-ex]").forEach(function(b){{b.onclick=function(){{
var i=document.getElementById("dg-id"),s=b.getAttribute("data-ex");i.value="";var n=0;
var t=setInterval(function(){{i.value=s.slice(0,++n);if(n>=s.length){{clearInterval(t);dgShow()}}}},45)}}}});
</script></body></html>"""
(R / "resolver.html").write_text(minify_html(resolver_page), encoding="utf-8")

# Statistics dashboard: own subpage, linked from home (home itself only gains the link).
stats_page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Paper Statistics</title>
<meta name="description" content="Views, unique readers, PDF and LaTeX downloads and every other statistic for every {name} paper.">
<link rel="canonical" href="{base}stats.html">
<meta name="theme-color" content="#0b0e17">
{head_extra_for(base + "stats.html", name + " — Paper Statistics", "Views, unique readers, PDF and LaTeX downloads and every other statistic for every " + name + " paper.")}
<style>{CSS}table{{border-collapse:collapse;width:100%;font-size:.92em}}th,td{{border:1px solid var(--border);padding:6px 8px;text-align:right}}th:first-child,td:first-child{{text-align:left}}th{{color:var(--gold-hi);cursor:pointer}}.cards{{display:flex;flex-wrap:wrap;gap:12px}}.card{{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px 18px;min-width:140px}}.card b{{font-size:1.5em;color:var(--gold);display:block}}input,select,button{{background:var(--card);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:8px}}.bar{{background:var(--gold);height:14px;border-radius:4px;min-width:2px}}.mapwrap{{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:12px}}.mapwrap svg{{width:100%;height:auto;display:block}}.land{{fill:#1d2a44;stroke:#35507c;stroke-width:1}}.grat{{stroke:rgba(255,255,255,.07);stroke-width:1}}.pin{{cursor:pointer}}.pin circle{{fill:var(--gold);fill-opacity:.75;stroke:var(--gold-hi);stroke-width:1.5}}.pin:hover circle,.pin:focus circle{{fill-opacity:1;stroke-width:3}}.maplist{{columns:2;padding-left:20px}}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name} — Paper Statistics</h1><p>Views, unique readers, downloads and everything measurable, per paper, updated automatically.</p></header>
{nav}<main id="main">
<p><label>Period <select id="days"><option value="0">All time</option><option value="7">Last 7 days</option><option value="30">Last 30 days</option><option value="365">Last year</option></select></label>
<label>Search paper <input id="q" type="search" placeholder="title, slug or discipline"></label>
<button id="refresh">Refresh</button> <span id="updated" aria-live="polite"></span></p>
<div id="cards" class="cards"><div class="card"><b>{_listing_total}</b>Published papers</div></div>
<h2 id="papers-title">Every paper — {_listing_total} published</h2><p id="papers-note" aria-live="polite"></p><div style="overflow-x:auto"><table id="papers"><thead><tr>
<th data-k="slug">Paper</th><th data-k="discipline">Discipline</th><th data-k="views">Views</th>
<th data-k="unique_readers">Unique readers</th><th data-k="pdf_downloads">PDF downloads</th>
<th data-k="tex_downloads">LaTeX downloads</th><th data-k="citation_copies">Citation copies</th>
<th data-k="shares">Shares</th><th data-k="reading_completions">Completions</th>
<th data-k="avg_reading_seconds">Avg reading (s)</th><th data-k="avg_scroll_percent">Avg scroll %</th>
<th data-k="bot_events">Bot events</th><th data-k="last_event_at">Last event</th>
</tr></thead><tbody></tbody></table></div>
<h2>Daily views and downloads</h2><div id="daily"></div>
<h2>Reader map — views by location</h2><div class="mapwrap"><div id="map" role="img" aria-label="World map with one point per reader location; larger points mean more views"></div><p>Each point is a reader location (city level, approximate); larger points mean more views. Click a point for that region: views, share and unique readers.</p><p id="mapdetail" aria-live="polite"></p><ul id="maplist" class="maplist"></ul></div>
<h2>Where readers come from</h2><div id="dims"></div>
<p>Counting is automatic for every published paper: page views, unique readers (daily-rotating hash, no cookies, no raw IP stored), PDF and LaTeX downloads through the counted download endpoint, citation copies, shares, reading completions, reading time, scroll depth, referrers, countries, devices, browsers, operating systems, languages and campaign (UTM) sources. Bot events are separated and excluded from these numbers. Unique readers are counted per day (daily-rotating hash), so a multi-day total is the sum of daily unique readers.</p>
<p><a href="./">← Home</a></p>
</main>
{footer}
<script src="reader-map.js"></script><script>
var ENDPOINT=location.hostname==="d-fly.pages.dev"?"/api/stats":"https://d-fly.pages.dev/api/stats";
var DATA=null,sortK="views",sortDir=-1;
var PUBLISHED={_listing_total},CATALOG=[],CATALOG_TOTAL=null,DISCIPLINE={json.dumps(_disc_name, separators=(',',':'))};
function fmt(n){{return Number(n||0).toLocaleString("en-US")}}
function esc(s){{return String(s||"").replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})}}
function render(){{
  if(!DATA)return; var t=DATA.totals||{{}};
  document.getElementById("cards").innerHTML=[["Views",t.views],["Unique readers",t.unique_readers],
    ["PDF downloads",t.pdf_downloads],["LaTeX downloads",t.tex_downloads],["Citation copies",t.citation_copies],
    ["Shares",t.shares],["Reading completions",t.reading_completions],["Published papers",PUBLISHED]]
    .map(function(x){{return '<div class="card"><b>'+fmt(x[1])+'</b>'+x[0]+'</div>'}}).join("");
  document.getElementById("papers-title").textContent="Every paper — "+fmt(PUBLISHED)+" published";
  var bySlug={{}};(DATA.papers||[]).forEach(function(p){{if(!DISCIPLINE||p.discipline===DISCIPLINE)bySlug[p.slug]=p}});
  CATALOG.forEach(function(a){{if(!bySlug[a.slug])bySlug[a.slug]={{slug:a.slug,title:a.title,discipline:a.discipline,views:0,unique_readers:0,pdf_downloads:0,tex_downloads:0,citation_copies:0,shares:0,reading_completions:0,avg_reading_seconds:0,avg_scroll_percent:0,bot_events:0,last_event_at:null}}}});
  var allRows=Object.keys(bySlug).map(function(k){{return bySlug[k]}});
  document.getElementById("papers-note").textContent=(allRows.length<PUBLISHED?"Showing "+fmt(allRows.length)+" of "+fmt(PUBLISHED)+" published papers (papers with statistics first; the published count above is the full total).":"All "+fmt(PUBLISHED)+" published papers are listed below, including papers with no views yet (shown as 0).");
  var q=document.getElementById("q").value.toLowerCase();
  var rows=allRows.filter(function(p){{return !q||(p.slug+" "+(p.title||"")+" "+p.discipline).toLowerCase().includes(q)}})
    .sort(function(a,b){{var x=a[sortK],y=b[sortK];return (typeof x==="string"?x.localeCompare(y):(x||0)-(y||0))*sortDir}});
  document.querySelector("#papers tbody").innerHTML=rows.map(function(p){{return "<tr><td>"+esc(p.slug)+"</td><td>"+esc(p.discipline)+"</td><td>"+fmt(p.views)+"</td><td>"+fmt(p.unique_readers)+"</td><td>"+fmt(p.pdf_downloads)+"</td><td>"+fmt(p.tex_downloads)+"</td><td>"+fmt(p.citation_copies)+"</td><td>"+fmt(p.shares)+"</td><td>"+fmt(p.reading_completions)+"</td><td>"+fmt(p.avg_reading_seconds)+"</td><td>"+fmt(p.avg_scroll_percent)+"</td><td>"+fmt(p.bot_events)+"</td><td>"+(p.last_event_at?new Date(p.last_event_at).toLocaleString("en-GB"):"—")+"</td></tr>"}}).join("")
    ||'<tr><td colspan="13">'+(PUBLISHED?"No paper matches the search.":"No papers published yet.")+'</td></tr>';
  var daily=DATA.daily||[],max=Math.max(1,...daily.map(function(d){{return d.views||0}}));
  document.getElementById("daily").innerHTML=daily.slice(-30).map(function(d){{return '<p>'+esc(d.day)+' — '+fmt(d.views)+' views, '+fmt(d.unique_readers)+' unique readers, '+fmt(d.pdf_downloads)+' PDF, '+fmt(d.tex_downloads)+' LaTeX</p><div class="bar" style="width:'+Math.round(100*(d.views||0)/max)+'%"></div>'}}).join("")||"<p>No daily data yet.</p>";
  var labels={{referrers:"Referrers",countries:"Countries",regions:"Regions",cities:"Cities",devices:"Devices",browsers:"Browsers",operating_systems:"Operating systems",languages:"Languages",utm_sources:"Campaign sources",utm_mediums:"Campaign mediums",utm_campaigns:"Campaigns",disciplines:"Disciplines"}};
  if(window.renderReaderMap)renderReaderMap(DATA,fmt,esc);
  document.getElementById("dims").innerHTML=Object.keys(labels).map(function(k){{
    var v=(DATA[k]||[]).map(function(x){{return esc(x.name)+": "+fmt(x.views)+" views"}}).join(" · ");
    return "<p><strong>"+labels[k]+":</strong> "+(v||"—")+"</p>"}}).join("");
}}
function loadCatalog(){{
  return fetch("articles-index.json").then(function(r){{return r.ok?r.json():null}}).then(function(m){{
    if(!m)return; if(typeof m.total==="number")PUBLISHED=m.total;
    var shards=m.shards||[];
    if(CATALOG_TOTAL===PUBLISHED&&CATALOG.length)return;
    if(PUBLISHED>5000){{CATALOG=m.latest||[];CATALOG_TOTAL=PUBLISHED;return;}}
    return Promise.all(shards.map(function(f){{return fetch(f).then(function(r){{return r.ok?r.json():[]}}).catch(function(){{return[]}})}}))
      .then(function(parts){{CATALOG=[].concat.apply([],parts);CATALOG_TOTAL=PUBLISHED;}});
  }}).catch(function(){{}});
}}
function load(){{
  loadCatalog().then(function(){{if(DATA)render()}});
  var days=document.getElementById("days").value;
  fetch(ENDPOINT+"?days="+days+(DISCIPLINE?"&discipline="+encodeURIComponent(DISCIPLINE):"")).then(function(r){{return r.json().then(function(d){{return{{ok:r.ok,d:d}}}})}})
   .then(function(x){{ if(!x.ok) throw new Error(x.d.error||"statistics unavailable");
     DATA=x.d; render();
     document.getElementById("updated").textContent="Updated "+new Date().toLocaleTimeString("en-GB");
   }}).catch(function(e){{document.getElementById("updated").textContent="Statistics not counting yet: "+e.message;}});
}}
document.getElementById("days").onchange=load;
document.getElementById("refresh").onclick=load;
document.getElementById("q").oninput=render;
document.querySelectorAll("#papers th").forEach(function(th){{th.onclick=function(){{var k=th.dataset.k;sortDir=sortK===k?-sortDir:-1;sortK=k;render()}}}});
load(); setInterval(load,60000);
</script></body></html>"""
(R / "stats.html").write_text(minify_html(stats_page), encoding="utf-8")


# Scoreboard: own subpage, discreet trophy icon in menu (like Central).
_disc_all = ["Mathematics","Portuguese","English","Chemistry","Physics","History","Geography","Biology","Philosophy","Sociology","Literature","General Knowledge","Computer Science","Game"]
# Static scoreboard mirrors the JS result at generation time (central: all
# disciplines aggregated above); JS refreshes today/total/latest live, so the
# static HTML never claims 0 / "no articles" when articles exist. In a
# discipline repo the other disciplines are not local: neutral loading text.
_today_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
if _is_central and _all_arts:
    def _sb_span(d):
        ts=sorted(str(a.get('published_at',''))[11:16] for a in _all_arts if a.get('discipline')==d and str(a.get('published_at',''))[:10]==_today_utc)
        return f"{ts[0]}–{ts[-1]}" if ts else "—"
    _sb_rows = "".join(
        f"<tr><td>{d}</td><td>{sum(1 for a in _all_arts if a.get('discipline')==d and str(a.get('published_at',''))[:10]==_today_utc)}</td>"
        f"<td>{_sb_span(d)}</td></tr>" for d in _disc_all)
    _sb_today = str(sum(1 for a in _all_arts if str(a.get("published_at", ""))[:10] == _today_utc))
    _all_ts=sorted(str(a.get('published_at',''))[11:16] for a in _all_arts if str(a.get('published_at',''))[:10]==_today_utc)
    _sb_span_all=f"{_all_ts[0]}–{_all_ts[-1]}" if _all_ts else "—"
    _sb_latest = "".join(
        f'<li><a href="{a.get("_base","")}articles/{a.get("slug","")}/">{html.escape(a.get("title",""))}</a>'
        f' — {html.escape(a.get("discipline",""))}'
        + (f' · {html.escape(_long_date(a))}' if _long_date(a) else "") + "</li>"
        for a in _all_arts[:10])
else:
    _sb_rows = "".join(f"<tr><td>{d}</td><td>—</td><td>—</td></tr>" for d in _disc_all)
    _sb_today = "0"; _sb_span_all = "—"
    _sb_latest = "<li>Loading articles…</li>"
scoreboard_page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — Scoreboard</title>
<meta name="description" content="Articles published today, by discipline, with the 10 latest articles.">
<link rel="canonical" href="{base}scoreboard.html">
<meta name="theme-color" content="#0b0e17">
<link rel="preconnect" href="https://andradepsa.github.io" crossorigin>
{head_extra_for(base + "scoreboard.html", name + " — Scoreboard", "Articles published today, by discipline, with the 10 latest articles.")}
<style>{CSS}table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid var(--border);padding:8px 10px;text-align:right}}th:first-child,td:first-child{{text-align:left}}th{{color:var(--gold-hi)}}tfoot td{{font-weight:700;color:var(--gold)}}button{{background:var(--card);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:8px 14px;cursor:pointer}}button:hover{{border-color:var(--gold)}}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🏆 {name} — Scoreboard</h1><p>Articles published today (UTC), by discipline. Updates automatically.</p></header>
{nav}<main id="main">
<p><button id="refresh" type="button">Refresh</button> <span id="updated" aria-live="polite"></span></p>
<table><thead><tr><th>Discipline</th><th>Today (UTC)</th><th>Start–end (UTC)</th></tr></thead>
<tbody id="rows" data-date="{_today_utc}">{_sb_rows}</tbody><tfoot><tr><td>All disciplines</td><td id="today-total">{_sb_today}</td><td id="span-total">{_sb_span_all}</td></tr></tfoot></table>
<h2>Latest 10 articles</h2><ol id="latest">{_sb_latest}</ol><p><a href="articles/">All articles →</a></p>
<p><a href="./">← Home</a></p>
</main>
{footer}
<script>
var DISCIPLINES={json.dumps(_disc_all, separators=(',',':'))};
function esc(s){{return String(s||"").replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})}}
function bust(u){{return u+(u.includes("?")?"&":"?")+"t="+Date.now()}}
async function getJSON(u,fresh){{try{{var r=fresh===false?await fetch(u):await fetch(bust(u),{{cache:"no-store"}});return r.ok?await r.json():null}}catch(e){{return null}}}}
async function load(){{
  var projects=await getJSON("projects.json",false)||await getJSON("https://d-fly.pages.dev/projects.json",false)||[];
  var today=new Date().toISOString().slice(0,10),tt=0,latestAll=[],spans={{}};var _rows=document.getElementById("rows");if(_rows&&_rows.dataset.date===today){{_rows.querySelectorAll("tr").forEach(function(tr){{var c=tr.children;if(c.length>=3){{var m=c[2].textContent.match(/(\\d\\d:\\d\\d)[\u2013-](\\d\\d:\\d\\d)/);if(m)spans[c[0].textContent]=[m[1],m[2]];}}}});}}
  var perDisc={{}}; DISCIPLINES.forEach(function(d){{perDisc[d]={{today:0,total:0}}}});
  await Promise.all(projects.map(async function(p){{
    var m=await getJSON(p.articles_index||(p.url+"articles-index.json"));
    if(m&&typeof m.total==="number"){{
      var d=p.discipline; if(perDisc[d]){{perDisc[d].total+=m.total;perDisc[d].today+=(m.by_day||{{}})[today]||0}}
      (m.latest||[]).forEach(function(a){{if(a.published_at&&String(a.published_at).slice(0,10)===today){{(spans[d]=spans[d]||[]).push(String(a.published_at).slice(11,16));}}latestAll.push(Object.assign({{}},a,{{discipline:a.discipline||d,base:p.url}}))}});
      return;
    }}
    var as=await getJSON(p.articles_json)||[];
    as.forEach(function(a){{var d=a.discipline||p.discipline;
      if(perDisc[d]){{perDisc[d].total++;if(String(a.published_at||"").slice(0,10)===today){{perDisc[d].today++;(spans[d]=spans[d]||[]).push(String(a.published_at).slice(11,16));}}}}
      latestAll.push(Object.assign({{}},a,{{discipline:d,base:p.url}}));}});
  }}));
  if(!projects.length){{var local=await getJSON("articles.json")||[];
    local.forEach(function(a){{if(perDisc[a.discipline]){{perDisc[a.discipline].total++;
      if(String(a.published_at||"").slice(0,10)===today){{perDisc[a.discipline].today++;(spans[a.discipline]=spans[a.discipline]||[]).push(String(a.published_at).slice(11,16));}}}}
      latestAll.push(Object.assign({{}},a,{{base:""}}));}});}}
  document.getElementById("rows").innerHTML=DISCIPLINES.map(function(d){{
    tt+=perDisc[d].today; var sp=(spans[d]||[]).sort();
    return "<tr><td>"+esc(d)+"</td><td>"+perDisc[d].today+"</td><td>"+(sp.length?sp[0]+"–"+sp[sp.length-1]:"—")+"</td></tr>";
  }}).join("");
  document.getElementById("today-total").textContent=tt;
  var allSp=Object.values(spans).flat().sort();document.getElementById("span-total").textContent=allSp.length?allSp[0]+"–"+allSp[allSp.length-1]:"—";
  var latest=latestAll.sort(function(a,b){{return String(b.published_at||"").localeCompare(String(a.published_at||""))}}).slice(0,10);
  document.getElementById("latest").innerHTML=latest.length?latest.map(function(a){{
    var when=a.published_long||a.published_at||"";
    return '<li><a href="'+esc(a.base||"")+'articles/'+encodeURIComponent(a.slug||"")+'/">'+esc(a.title)+'</a> — '+esc(a.discipline)+(when?' · '+esc(when):"")+'</li>';
  }}).join(""):"<li>No articles published yet.</li>";
  document.getElementById("updated").textContent="Updated "+new Date().toUTCString();
}}
document.getElementById("refresh").onclick=load;
load(); setInterval(load,60000);
</script></body></html>"""
(R / "scoreboard.html").write_text(minify_html(scoreboard_page), encoding="utf-8")


# Start Here: complete handover so any AI given only this site URL can take
# over from zero. Rendered from START-HERE.md (single source, central folder).
def _md_inline(t):
    t = html.escape(t)
    # Protect markdown links and code spans first: the bare-URL autolinker
    # below must never rewrite a URL already inside href="..." or <code>
    # (that produced nested, broken <a href="<a href=..."> links).
    _stash = []
    def _keep(m, render):
        _stash.append(render(m))
        return f"\x00{len(_stash) - 1}\x00"
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
               lambda m: _keep(m, lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>'), t)
    t = re.sub(r"`([^`]+)`",
               lambda m: _keep(m, lambda m: f"<code>{m.group(1)}</code>"), t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w/=\"\x00])(https://[^\s<)]+)", r'<a href="\1">\1</a>', t)
    t = re.sub(r"\x00(\d+)\x00", lambda m: _stash[int(m.group(1))], t)
    return t
def _md_to_html(md):
    out, in_list, in_code, para = [], False, False, []
    def flush():
        if para: out.append("<p>" + _md_inline(" ".join(para)) + "</p>"); para.clear()
    for line in md.splitlines():
        if line.strip().startswith("```"):
            flush()
            if in_list: out.append("</ul>"); in_list = False
            out.append("</code></pre>" if in_code else "<pre><code>"); in_code = not in_code; continue
        if in_code: out.append(html.escape(line)); continue
        m = re.match(r"(#{1,3})\s+(.*)", line)
        if m:
            flush()
            if in_list: out.append("</ul>"); in_list = False
            lvl = min(len(m.group(1))+1,4); out.append(f"<h{lvl}>{_md_inline(m.group(2))}</h{lvl}>"); continue
        if line.strip() == "---":
            flush()
            if in_list: out.append("</ul>"); in_list = False
            out.append("<hr>"); continue
        m = re.match(r"\s*[-*]\s+(.*)", line) or re.match(r"\s*\d+\.\s+(.*)", line)
        if m:
            flush()
            if not in_list: out.append("<ul>"); in_list = True
            out.append(f"<li>{_md_inline(m.group(1))}</li>"); continue
        if not line.strip():
            flush()
            if in_list: out.append("</ul>"); in_list = False
            continue
        if in_list and line[:1].isspace() and out and out[-1].startswith("<li>"):
            # Continuation of the previous list item (wrapped markdown line):
            # keep it inside the <li>, never a <p> directly inside <ul>.
            out[-1] = out[-1][:-5] + " " + _md_inline(line.strip()) + "</li>"
            continue
        para.append(line.strip())
    flush()
    if in_list: out.append("</ul>")
    if in_code: out.append("</code></pre>")
    return "\n".join(out)
_sh = PATTERN / "START-HERE.md"
if _sh.exists():
    _body = _md_to_html(_sh.read_text(encoding="utf-8"))
    (R / "start-here.html").write_text(minify_html(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Start Here — {name}: complete handover for any AI</title>
<meta name="description" content="Complete Dragonfly handover: any AI given only this URL can take over the whole project from zero.">
<link rel="canonical" href="{base}start-here.html">
<meta name="theme-color" content="#0b0e17">
{head_extra_for(base + "start-here.html", "Start Here — " + name + ": complete handover for any AI", "Complete Dragonfly handover: any AI given only this URL can take over the whole project from zero.")}
<style>{CSS}code{{background:var(--card);padding:1px 5px;border-radius:5px}}pre{{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:16px;overflow-x:auto}}pre code{{background:none;padding:0}}hr{{border-color:var(--border)}}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1>🪰 {name} — Start Here</h1><p>Complete handover for any AI taking over from zero. Source: <a href="{"START-HERE.md" if _is_central else "https://d-fly.pages.dev/START-HERE.md"}">START-HERE.md</a></p></header>
{nav}<main id="main">
{_body}
</main>{footer}</body></html>"""), encoding="utf-8")


# --- All-articles listing pages + lightweight index (scalable by design) ---
# Formula (Central de Estudos): total = links across listing pages =
# manifest total = entries across index shards; orphans = 0. Audit/tests check.
_by_day = {}
for _a in _listing:
    _d = str(_a.get("published_at", ""))[:10]
    if _d: _by_day[_d] = _by_day.get(_d, 0) + 1
_shards = []
_idx_dir = R / "articles-index"; _idx_dir.mkdir(exist_ok=True)
for _i in range(0, max(1, _listing_total), INDEX_SHARD_SIZE):
    _chunk = [_light(a) for a in _listing[_i:_i + INDEX_SHARD_SIZE]]
    _fn = f"{_i // INDEX_SHARD_SIZE + 1:04d}.json"
    (_idx_dir / _fn).write_text(json.dumps(_chunk, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
    _shards.append(f"articles-index/{_fn}")
for _old in _idx_dir.glob("*.json"):
    if f"articles-index/{_old.name}" not in _shards: _old.unlink()
_disc_names = [p["discipline"] for p in CFG["projects"]] if _is_central else list(CFG["disciplines"])
_by_discipline = {d: sum(1 for a in _listing if a.get("discipline") == d) for d in _disc_names}
_disc_dir = _idx_dir / "by-discipline"; _disc_dir.mkdir(exist_ok=True)
_discipline_shards = {}
for _d in _disc_names:
    _mine = [_light(a) for a in _listing if a.get("discipline") == _d]
    _files = []
    for _i in range(0, max(1, len(_mine)), INDEX_SHARD_SIZE):
        _fn = f"{_disc_slug(_d)}-{_i // INDEX_SHARD_SIZE + 1:04d}.json"
        (_disc_dir / _fn).write_text(
            json.dumps(_mine[_i:_i + INDEX_SHARD_SIZE], ensure_ascii=False, separators=(",",":")), encoding="utf-8")
        _files.append(f"articles-index/by-discipline/{_fn}")
    _discipline_shards[_d] = _files
for _old in _disc_dir.glob("*.json"):
    if f"articles-index/by-discipline/{_old.name}" not in sum(_discipline_shards.values(), []):
        _old.unlink()
(R / "articles-index.json").write_text(json.dumps({
    "total": _listing_total, "page_size": LIST_PAGE_SIZE,
    "shard_size": INDEX_SHARD_SIZE, "pages": _listing_pages,
    "shards": _shards, "by_day": _by_day,
    "by_discipline": _by_discipline, "discipline_shards": _discipline_shards,
    "latest": [_light(a) for a in _listing[:12]],
}, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
# URN resolver map (own resolver, internal namespace): code -> article URL.
# Worker route /urn/<code> or /urn/urn:m10:article:<code> redirects here.
# v63: never deregister a code. A regeneration from a stale local copy
# must not wipe codes already registered centrally.
_rmap = {}; _amap = {}
for _f, _d in (("resolver-map.json", _rmap), ("resolve-map.json", _amap)):
    if (R / _f).exists():
        try: _d.update(json.loads((R / _f).read_text(encoding="utf-8")))
        except (ValueError, OSError): pass
for a in _listing:
    if not (a.get("code") and a.get("slug")): continue
    _url = "https://d-fly.pages.dev/articles/" + str(a.get("slug","")) + "/"  # o codigo registra sempre a pagina central, nunca a da disciplina/GitHub
    for _k in (a["code"], a.get("legacy_code")):
        if _k:
            _rmap[_k] = _url
            _amap[_k] = {"code": a["code"], "title": a.get("title",""),
                         "discipline": a.get("discipline",""), "url": _url}
(R / "resolver-map.json").write_text(json.dumps(_rmap, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
(R / "resolve-map.json").write_text(json.dumps(_amap, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
_urn_map = {str(a.get("urn","")).rsplit(":",1)[-1]:
        (a.get("_base") or base) + "articles/" + str(a.get("slug","")) + "/"
    for a in _listing if a.get("urn") and a.get("slug")}
if _is_central and (_urn_map or not (R / "urn-map.json").exists()):
    (R / "urn-map.json").write_text(json.dumps(_urn_map, ensure_ascii=False, separators=(",",":")), encoding="utf-8")

def _page_url(n):  # clean address, no .html (Central pattern)
    return base + "articles/" if n == 1 else f"{base}articles/page/{n}/"
def _page_href(n, cur):
    if n == cur: return None
    if cur == 1: return "./" if n == 1 else f"page/{n}/"
    return "../../" if n == 1 else f"../{n}/"
def _pagination(cur):
    if _listing_pages <= 1: return ""
    win = sorted({1, 2, cur - 2, cur - 1, cur, cur + 1, cur + 2,
                  _listing_pages - 1, _listing_pages} & set(range(1, _listing_pages + 1)))
    out, prev = [], 0
    def link(n, label):
        h = _page_href(n, cur)
        return (f'<strong aria-current="page">{label}</strong>' if h is None
                else f'<a href="{h}">{label}</a>')
    if cur > 1: out.append(link(1, "« First")); out.append(link(cur - 1, "‹ Previous"))
    for n in win:
        if prev and n > prev + 1: out.append("<span>…</span>")
        out.append(link(n, str(n))); prev = n
    if cur < _listing_pages:
        out.append(link(cur + 1, "Next ›")); out.append(link(_listing_pages, "Last »"))
    return ('<nav id="pages" aria-label="Article list pages" class="pages">'
            + " ".join(out) + "</nav>")
_search = ""
if _listing_total:
    _search = ('<p><label>Search all articles <input id="q" type="search" '
               'placeholder="code, title, author or discipline"></label> '
               '<button id="go" type="button">Search</button> '
               '<span id="qstat" aria-live="polite"></span></p><ul id="results"></ul>'
               '<script>var SHARDS=' + json.dumps(_shards, separators=(',',':')) + ';'
               'function esc2(s){return String(s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}'
               'async function dgSearch(){var q=document.getElementById("q").value.trim().toLowerCase();'
               'var st=document.getElementById("qstat"),ul=document.getElementById("results");'
               'var list=document.getElementById("list"),pages=document.getElementById("pages");'
               'if(!q){ul.innerHTML="";st.textContent="";if(list)list.style.display="";if(pages)pages.style.display="";return}'
               'if(list)list.style.display="none";if(pages)pages.style.display="none";'
               'var prefix=location.pathname.includes("/articles/page/")?"../../../":"../";'
               'var found=[],loaded=0;st.textContent="Searching…";'
               'for(var i=0;i<SHARDS.length&&found.length<100;i++){'
               'try{var r=await fetch(prefix+SHARDS[i]);var as=r.ok?await r.json():[];loaded++;'
               'as.forEach(function(a){if(found.length<100&&(a.title+" "+a.discipline+" dragonfly-"+(a.code||"")+" "+(a.code||"")+" "+(a.author||"")).toLowerCase().includes(q))found.push(a)});'
               'st.textContent="Searching… "+loaded+"/"+SHARDS.length+" index parts, "+found.length+" found";}catch(e){}}'
               'ul.innerHTML=found.map(function(a){return "<li><a href=\\""+(a.base||prefix)+"articles/"+encodeURIComponent(a.slug)+"/\\">"+esc2(a.title)+"</a> — Dragonfly "+esc2(a.discipline)+(a.published_long?" · Published "+esc2(a.published_long):"")+(a.code?" · Dragonfly-"+esc2(a.code):"")+(a.urn?" · "+esc2(a.urn):"")+"</li>"}).join("");'
               'st.textContent=found.length+(found.length>=100?" (first 100)":"")+" result(s)";}'
               'document.getElementById("go").onclick=dgSearch;'
               'document.getElementById("q").addEventListener("keydown",function(e){if(e.key==="Enter")dgSearch()});</script>')
# Central only (Paulo 2026-12-20): Filter-by-discipline button + search over
# ALL papers + pagination 10/page, all on this ONE central page (minimum
# maintenance: no per-discipline page to maintain). Home discipline links
# land here already filtered (?discipline=Mathematics); the dropdown has no
# "All" option (hide All) and the filtered title drops "All" too. The
# filtered view reads only the one per-discipline shard holding the
# requested 10/page slice, so it stays light and correct at 10k/1M articles
# -- filtering only the 10 items on the current page would miss the rest.
# Central search reads the lightweight global shards (each entry carries
# its discipline base URL) and caps at 100 results.
if _is_central:
    _opts = "".join(
        f'<option value="{html.escape(p["discipline"])}">'
        f'Dragonfly {html.escape(p["discipline"])} '
        f'({sum(1 for a in _listing if a.get("discipline") == p["discipline"])})</option>'
        for p in CFG["projects"])
    _filter = ('<p><label>Filter by discipline <select id="disc">'
               '<option value="" selected>Choose a discipline</option>'
               + _opts + '</select></label> '
               '<button id="filter" type="button">Filter</button></p>'
               '<script>var DISCIPLINES=' + json.dumps(_disc_names, separators=(',',':')) + ';'
               'function dgArticlesRoot(){return location.pathname.includes("/articles/page/")?"../../":"./"}'
               'document.getElementById("filter").onclick=function(){'
               'var v=document.getElementById("disc").value;'
               'if(v)location.href=dgArticlesRoot()+"?discipline="+encodeURIComponent(v)};'
               '(async function(){var q=new URLSearchParams(location.search);'
               'var want=(q.get("discipline")||"").trim().toLowerCase();if(!want)return;'
               'function slug(x){return x.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")}'
               'var name=DISCIPLINES.find(function(d){return d.toLowerCase()===want||slug(d)===slug(want)});'
               'if(!name)return;'
               'var sel=document.getElementById("disc");if(sel)sel.value=name;'
               'var prefix=location.pathname.includes("/articles/page/")?"../../../":"../";'
               'var root=dgArticlesRoot();'
               'try{var m=await (await fetch(prefix+"articles-index.json")).json();'
               'var total=(m.by_discipline||{})[name]||0;'
               'var pages=Math.max(1,Math.ceil(total/10));'
               'var page=Math.min(pages,Math.max(1,parseInt(q.get("page")||"1",10)||1));'
               'document.title=name+" articles \u2014 "+document.title.split(" \u2014 ").pop();'
               'var h=document.getElementById("list-title");if(h)h.textContent="🪰 "+name+" articles";'
               'var sum=document.getElementById("list-summary");'
               'if(sum)sum.textContent=total+" article(s) published in "+name+", newest first. Page "+page+" of "+pages+" (10 per page).";'
               'var ol=document.getElementById("list");'
               'if(!total){if(ol)ol.innerHTML="<li>No articles published yet in "+name+". First batch in preparation.</li>";}'
               'else{var files=(m.discipline_shards||{})[name]||[];'
               'var start=(page-1)*10,shard=Math.floor(start/(m.shard_size||1000));'
               'var as=await (await fetch(prefix+files[shard])).json();'
               'var chunk=as.slice(start-shard*(m.shard_size||1000),start-shard*(m.shard_size||1000)+10);'
               'if(ol){ol.start=start+1;ol.innerHTML=chunk.map(function(a){'
               'return "<li><a href=\\""+(a.base||prefix)+"articles/"+encodeURIComponent(a.slug)+"/\\">"+esc2(a.title)+"</a> \u2014 Dragonfly "+esc2(a.discipline)'
               '+(a.published_long?" \u00b7 Published "+esc2(a.published_long):"")+(a.code?" \u00b7 Dragonfly-"+esc2(a.code):"")+"</li>"}).join("");}}'
               'var nav=document.getElementById("pages");'
               'if(nav){function href(n){return root+"?discipline="+encodeURIComponent(name)+(n>1?"&page="+n:"")}'
               'function link(n,label){return n===page?"<strong aria-current=\\"page\\">"+label+"</strong>":"<a href=\\""+href(n)+"\\">"+label+"</a>"}'
               'var win=[...new Set([1,2,page-2,page-1,page,page+1,page+2,pages-1,pages])]'
               '.filter(function(n){return n>=1&&n<=pages}).sort(function(a,b){return a-b});'
               'var out=[],prev=0;'
               'if(page>1){out.push(link(1,"\u00ab First"));out.push(link(page-1,"\u2039 Previous"))}'
               'win.forEach(function(n){if(prev&&n>prev+1)out.push("<span>\u2026</span>");out.push(link(n,String(n)));prev=n});'
               'if(page<pages){out.push(link(page+1,"Next \u203a"));out.push(link(pages,"Last \u00bb"))}'
               'nav.innerHTML=pages>1?out.join(" "):"";'
               '}'
               '}catch(e){var s2=document.getElementById("list-summary");'
               'if(s2)s2.textContent="Filtered view could not load; showing every discipline.";}'
               '})();</script>')
    _search = _filter + _search
for _n in range(1, _listing_pages + 1):
    _chunk = _listing[(_n - 1) * LIST_PAGE_SIZE:_n * LIST_PAGE_SIZE]
    _prefix = "../" if _n == 1 else "../../../"
    _items = "".join(
        f'<li><a href="{a.get("_base","") + "articles/" + a.get("slug","") + "/" if a.get("_base") else _prefix + "articles/" + a.get("slug","") + "/"}">'
        f'{html.escape(a.get("title",""))}</a> — Dragonfly {html.escape(a.get("discipline",""))}'
        + (f' · Published <time datetime="{html.escape(str(a.get("published_at","")))}">{html.escape(_long_date(a))}</time>' if a.get("published_at") else "")
        + (f' · {html.escape(display_code(a["code"]))}' if a.get("code") else "") + "</li>"
        for a in _chunk) or "<li>No articles published yet. First batch in preparation.</li>"
    _ld = {"@context": "https://schema.org", "@type": "ItemList",
           "name": _listing_title, "numberOfItems": _listing_total,
           "itemListElement": [{"@type": "ListItem",
               "position": (_n - 1) * LIST_PAGE_SIZE + i + 1,
               "url": (a.get("_base") or base) + "articles/" + a.get("slug", "") + "/",
               "name": a.get("title", "")} for i, a in enumerate(_chunk)]}
    _rel = (f'<link rel="prev" href="{_page_url(_n-1)}">' if _n > 1 else "") + \
           (f'<link rel="next" href="{_page_url(_n+1)}">' if _n < _listing_pages else "")
    _nav = nav.replace('href="', f'href="{_prefix}').replace(f'href="{_prefix}./"', f'href="{_prefix}"')
    _foot = footer.replace('href="https://orcid.org', 'href="https://orcid.org')
    _pg = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_listing_title} — {name} (page {_n} of {_listing_pages})</title>
<meta name="description" content="Every published article in {name}: {_listing_total} article(s), newest first, page {_n} of {_listing_pages}.">
<link rel="canonical" href="{_page_url(_n)}">
<meta name="theme-color" content="#0b0e17">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="alternate" hreflang="en" href="{_page_url(_n)}">
<link rel="alternate" hreflang="x-default" href="{_page_url(_n)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{name}">
<meta property="og:title" content="{_listing_title} — {name}">
<meta property="og:description" content="Every published article: {_listing_total} article(s), newest first.">
<meta property="og:url" content="{_page_url(_n)}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dragonfly — scientific articles">
<meta property="og:image:type" content="image/png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{_listing_title} — {name}">
<meta name="twitter:description" content="Every published article: {_listing_total} article(s), newest first.">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="Dragonfly — scientific articles">
{_rel}
<script type="application/ld+json">{json.dumps(_ld, ensure_ascii=False, separators=(",",":"))}</script>
<style>{CSS}.pages a,.pages strong{{margin-right:10px}}input,select,button{{background:var(--card);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:8px}}</style></head>
<body><a class="skip" href="#main">Skip to main content</a><header><h1 id="list-title">🪰 {_listing_title}</h1><p id="list-summary">{_listing_total} article(s) published, newest first. Page {_n} of {_listing_pages} ({LIST_PAGE_SIZE} per page).</p></header>
{_nav}<main id="main">
{_search if (_n == 1 or _is_central) else ""}
<ol id="list" start="{(_n - 1) * LIST_PAGE_SIZE + 1}">{_items}</ol>
{_pagination(_n) or '<nav id="pages" aria-label="Article list pages" class="pages"></nav>'}
<p><a href="{_prefix}">← Home</a></p>
</main>
{_foot}</body></html>"""
    _dir = R / "articles" if _n == 1 else R / "articles" / "page" / str(_n)
    _dir.mkdir(parents=True, exist_ok=True)
    (_dir / "index.html").write_text(minify_html(_pg), encoding="utf-8")
_page_root = R / "articles" / "page"
if _page_root.exists():
    for _old in _page_root.iterdir():
        if _old.is_dir() and _old.name.isdigit() and int(_old.name) > _listing_pages:
            shutil.rmtree(_old)

(R / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n", encoding="utf-8")
urls = [base, base + "articles/", base + "scoreboard.html", base + "start-here.html", base + "sources.html", base + "stats.html", base + "policies.html", base + "organograma.html", base + "resolver.html"]
urls += [_page_url(n) for n in range(2, _listing_pages + 1)]
_art_urls = [((a.get("_base") or base) + "articles/" + a.get("slug", "") + "/", str(a.get("published_at", "")))
             for a in _listing]
_SITEMAP_MAX = 40000
_sm_files = []
def _write_sitemap(fn, pairs):
    body = "".join(f"<url><loc>{html.escape(u)}</loc>"
                   + (f"<lastmod>{html.escape(d)}</lastmod>" if d else "")
                   + "</url>\n" for u, d in pairs)
    (R / fn).write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "</urlset>\n", encoding="utf-8")
    _sm_files.append(fn)
_write_sitemap("sitemap-pages.xml", [(u, "") for u in urls])
for _i in range(0, max(1, len(_art_urls)), _SITEMAP_MAX):
    _write_sitemap(f"sitemap-articles-{_i // _SITEMAP_MAX + 1:04d}.xml",
                   _art_urls[_i:_i + _SITEMAP_MAX])
for _old in R.glob("sitemap-articles-*.xml"):
    if _old.name not in _sm_files: _old.unlink()
(R / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<sitemap><loc>{base}{f}</loc></sitemap>\n" for f in _sm_files)
    + "</sitemapindex>\n", encoding="utf-8")
_arts_desc = sorted(_listing, key=lambda a: str(a.get("published_at","")), reverse=True)
# Deterministic timestamps (audit 2026-12-20): feed/OAI "updated" = latest
# paper, not wall-clock now, so regenerating an unchanged site produces
# byte-identical files (no churn commits, slim at any scale).
_latest_stamp = str(_arts_desc[0].get("published_at","")) if _arts_desc and _arts_desc[0].get("published_at") else "2026-12-20T00:00:00Z"
records = "".join(
    "<record><header><identifier>oai:dragonfly:" + html.escape(a.get("slug", "")) +
    "</identifier>" + (f"<datestamp>{html.escape(str(a.get('published_at',''))[:10])}</datestamp>" if a.get("published_at") else "") +
    "</header><metadata><oai_dc:dc "
    'xmlns:oai_dc="http://www.openarchives.org/OAI/2.0/oai_dc/" '
    'xmlns:dc="http://purl.org/dc/elements/1.1/">'
    f"<dc:title>{html.escape(a.get('title',''))}</dc:title>"
    f"<dc:creator>{html.escape(a.get('author',''))}</dc:creator>"
    + "".join(f"<dc:subject>{html.escape(str(k))}</dc:subject>" for k in a.get("keywords",[]) or [])
    + (f"<dc:description>{html.escape(str(a.get('abstract','')))}</dc:description>" if a.get("abstract") else "")
    + f"<dc:publisher>{html.escape(name)}</dc:publisher><dc:language>en</dc:language>"
    f"<dc:type>Text</dc:type><dc:identifier>{a.get('_base') or base}articles/{a.get('slug','')}/</dc:identifier>" +
    (f"<dc:date>{html.escape(str(a.get('published_at','')))}</dc:date>" if a.get("published_at") else "") +
    f"<dc:rights>{license_name}</dc:rights></oai_dc:dc></metadata></record>"
    for a in _arts_desc[:1000])
(R / "oai.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/">'
    f"<responseDate>{_latest_stamp}</responseDate>"
    f'<request verb="Identify">{base}oai.xml</request>'
    f"<Identify><repositoryName>{name}</repositoryName><baseURL>{base}oai.xml</baseURL>"
    "<protocolVersion>2.0</protocolVersion>"
    f"<adminEmail>{CFG.get('team_email','')}</adminEmail>"
    "<deletedRecord>persistent</deletedRecord><granularity>YYYY-MM-DD</granularity></Identify>"
    f"<ListRecords>{records}</ListRecords></OAI-PMH>\n", encoding="utf-8")
entries = "".join(
    f"<entry><title>{html.escape(a.get('title',''))}</title>"
    f'<link href="{a.get("_base") or base}articles/{a.get("slug","")}/"/>'
    f'<link rel="alternate" type="application/pdf" href="{a.get("_base") or base}articles/{a.get("slug","")}/article.pdf"/>'
    f"<id>{a.get('_base') or base}articles/{a.get('slug','')}/</id>"
    + (f"<author><name>{html.escape(str(a.get('author','')))}</name></author>" if a.get("author") else "")
    + "".join(f'<category term="{html.escape(str(k))}"/>' for k in a.get("keywords",[]) or [])
    + (f"<summary>{html.escape(str(a.get('abstract','')))}</summary>" if a.get("abstract") else "")
    + (f"<published>{html.escape(str(a.get('published_at','')))}</published><updated>{html.escape(str(a.get('published_at','')))}</updated>" if a.get("published_at") else "")
    + f"<rights>{license_name}</rights></entry>" for a in _arts_desc[:100])
(R / "feed.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">'
    f"<title>{name}</title><link href=\"{base}\"/><id>{base}</id>"
    f"<updated>{_latest_stamp}</updated>"
    f"<rights>{license_name}</rights>{entries}</feed>\n", encoding="utf-8")
print("index.html", len(page), f"all-articles listing {_listing_total} in {_listing_pages} page(s), index shards {len(_shards)}, scoreboard/sources/policies/robots/sitemap-index/oai/feed ok")

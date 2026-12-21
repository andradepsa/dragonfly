import json,pathlib,re,unicodedata,datetime,os,secrets,string
# SINGLE PATTERN (Paulo 2026-12-20): the pattern (program, standard, sources)
# lives ONLY in the central repository. PATTERN = where this program lives.
# R = data root being published (central itself, or one thin discipline repo
# via DRAGONFLY_ROOT). Disciplines carry no program copies anymore.
PATTERN=pathlib.Path(__file__).resolve().parent.parent
R=pathlib.Path(os.environ.get('DRAGONFLY_ROOT') or PATTERN).resolve()
CFG=json.loads((PATTERN/"config.json").read_text(encoding="utf-8"))
if R!=PATTERN and (R/"config.json").exists():
    # thin discipline: only its identity overrides the single central pattern
    _own=json.loads((R/"config.json").read_text(encoding="utf-8"))
    for _k in ("project","discipline","disciplines","discipline_code","volume","site_base"):
        if _k in _own: CFG[_k]=_own[_k]
    CFG.pop("projects",None)
def norm(s):
    s=unicodedata.normalize("NFKD",str(s).lower()); s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]"," ",s).split()
def word_count(a):
    t=a.get("abstract","")+" "+" ".join(s.get("title","")+" "+s.get("text","") for s in a.get("sections",[]))
    return len(t.split())

MONTHS=["January","February","March","April","May","June","July","August","September","October","November","December"]
def parse_published_at(a):
    """Required publication timestamp, UTC/GMT only: 2026-12-20T22:05:00Z.
    Returns aware UTC datetime or None if missing/invalid/not UTC."""
    v=a.get("published_at") if isinstance(a,dict) else None
    if not isinstance(v,str): return None
    m=re.fullmatch(r"(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}(?::\d{2})?)(Z|\+00:00)",v.strip())
    if not m: return None
    try:
        dt=datetime.datetime.fromisoformat(m.group(1)+"T"+m.group(2)+"+00:00")
    except ValueError:
        return None
    return dt.astimezone(datetime.timezone.utc)
def published_iso(a):
    dt=parse_published_at(a)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else ""
def published_long(a):
    """Visible full date + Greenwich time: 20 December 2026, 22:05 UTC (GMT)."""
    dt=parse_published_at(a)
    if not dt: return ""
    return f"{dt.day} {MONTHS[dt.month-1]} {dt.year}, {dt:%H:%M} UTC (GMT)"
def published_citation_date(a):
    dt=parse_published_at(a)
    return dt.strftime("%Y/%m/%d") if dt else ""

# --- Shared helpers (single source; pre-test, quality, generators reuse) ---
def minify_html(s):
    """Safe HTML minification for every generated page (Paulo 2026-12-20):
    delivery is already Brotli (Cloudflare) / gzip (GitHub Pages); this
    shrinks the source too. script/style/pre/textarea bodies untouched."""
    parts=re.split(r"(<(?:script|style|pre|textarea)\b.*?</(?:script|style|pre|textarea)>)",str(s),flags=re.S|re.I)
    out=[]
    for part in parts:
        if re.match(r"<(?:script|style|pre|textarea)\b",part,re.I): out.append(part);continue
        part=re.sub(r"<!--(?!\[if).*?-->","",part,flags=re.S)
        part=re.sub(r">\s+<","><",part)
        part=re.sub(r"[ \t]+\n","\n",part);part=re.sub(r"\n[ \t]+","\n",part)
        part=re.sub(r"\n{2,}","\n",part)
        out.append(part)
    return "".join(out).strip()+"\n"
def minify_js(s):
    """Conservative JS shrink (Paulo 2026-12-20): drop full-line comments,
    blank lines and indentation only; line breaks kept (ASI-safe), strings
    and template literals untouched."""
    return "\n".join(l.strip() for l in str(s).splitlines()
                      if l.strip() and not l.strip().startswith("//"))+"\n"
def slugify(s):
    return re.sub(r"[^a-z0-9]+","-",str(s).lower()).strip("-")
def sentences(t):
    return [s.strip() for s in re.split(r"[.!?]+",str(t)) if len(s.split())>=4]
def shingles(words,n=8):
    return {" ".join(words[i:i+n]) for i in range(max(0,len(words)-n+1))}
def sim(a,b):
    return len(a&b)/max(1,min(len(a),len(b))) if a and b else 0
def cited_numbers(body):
    out=[]
    for grp in re.findall(r"\[([0-9]+(?:\s*,\s*[0-9]+)*)\]",str(body)):
        out+=[int(x) for x in grp.split(",")]
    return out
MIDDLE_SECTIONS={"research":("Method","Results and Discussion"),
                 "case-study":("Method","Results and Discussion"),
                 "game-design":("Method","Development and Discussion")}
def expected_sections(t):
    m,r=MIDDLE_SECTIONS.get(t,("Approach","Development and Discussion"))
    return ["Introduction","Theoretical Background",m,r,"Conclusion"]
try:
    THEORETICAL_SOURCES=json.loads((PATTERN/"theoretical-base-sources.json").read_text(encoding="utf-8"))["sources"]
except Exception:
    THEORETICAL_SOURCES=[]
def recognized_source(r):
    """Match a reference against the recognized scientific-source registry
    (theoretical-base-sources.json) by source name/alias or URL domain.
    BNCC/MEC deliberately does not count: curricular alignment only."""
    if not isinstance(r,dict): return None
    src=" ".join(norm(r.get("source","")))+" "+" ".join(norm(r.get("database","")))
    urls=" ".join(str(r.get(k,"")).lower() for k in ("url","source_site"))
    for s in THEORETICAL_SOURCES:
        if any(d in urls for d in s["domains"]): return s
        if any((" "+a+" ") in (" "+src+" ") for a in s["aliases"]): return s
    return None

CODE_ALPHABET=string.ascii_letters+string.digits  # 62 symbols (Paulo 2026-12-21)
CODE_PREFIX="Dragonfly-"  # fixed part (Paulo 2026-12-21); changing part: 12 chars
def bare_code(v):
    """Internal form: only the 12 changing chars.
    Accepts Dragonfly-<12> or bare <12> (legacy bare <10> also passes through)."""
    s=str(v or "").strip()
    return s[len(CODE_PREFIX):] if s.lower().startswith(CODE_PREFIX.lower()) else s
def display_code(v):
    """Shown form everywhere: Dragonfly-<12>, e.g. Dragonfly-SzPM65PEGhQE."""
    b=bare_code(v)
    return CODE_PREFIX+b if b else ""
# NOID-inspired minter/binder/resolver (Paulo 2026-12-21): adapted own
# implementation of the ideas in NOID (Nice Opaque Identifier, John A. Kunze /
# California Digital Library, CPAN Noid-0.424, 132062-byte tarball, BSD-type
# licence, Copyright 2002-2006 UC Regents): mint opaque identifiers without
# replacement, bind each code to its article in a registry, resolve code ->
# article. No NOID code copied: the original is Perl + BerkeleyDB and does not
# fit Cloudflare/GitHub Pages; this is the same model in Python/JS, secure
# randomness (secrets / crypto.getRandomValues), registry = code-registry.json
# + resolve-map.json. A resolver cannot find a code hidden in a private,
# hidden or login-only place; unregistered codes fall back to exact web search.
def validate_code(v):
    """True for Dragonfly-<12> or bare <12> (62-symbol alphabet)."""
    return bool(re.fullmatch(r"[A-Za-z0-9]{12}", bare_code(v)))
def mint_code(taken=()):
    """Mint one opaque 12-char code without replacement vs taken registry."""
    taken={bare_code(c) for c in taken if c}
    while True:
        c="".join(secrets.choice(CODE_ALPHABET) for _ in range(12))
        if c not in taken: return c
def mint_codes(n,taken=()):
    """Mint n codes, none repeated within the batch or vs taken."""
    taken={bare_code(c) for c in taken if c}; out=[]
    for _ in range(n):
        c=mint_code(taken); taken.add(c); out.append(c)
    return out
def bind_code(bindings,code,article):
    """Bind code -> article (NOID binder); refuse rebinding to another slug."""
    b=bare_code(code)
    if not validate_code(b): raise ValueError(f"invalid Dragonfly code {code!r}")
    old=bindings.get(b)
    if old and old.get("slug")!=article.get("slug"):
        raise ValueError(f"Dragonfly code {b} already bound to {old.get('slug')}")
    bindings[b]=article; return bindings
def resolve_code(bindings,code):
    """Resolve Dragonfly-<12>/bare <12> -> bound article dict or None."""
    return bindings.get(bare_code(code))

# Site menu (Paulo 2026-12-21): whole site, two rows of five.
# Row 1: Home + trophy, Start here, Sources, Statistics, Policies.
# Row 2: Organization chart, Atom feed, OAI-PMH, Sitemap, Identifier resolver.
SITE_NAV_CSS=("nav.sitenav{display:grid;grid-template-columns:repeat(5,1fr);gap:6px 14px;margin:16px 0}"
 "nav.sitenav a{margin:0}nav.sitenav .home{white-space:nowrap}"
 "@media(max-width:680px){nav.sitenav{display:flex;flex-wrap:wrap;gap:6px 14px}}")
def site_nav(prefix="",trophy=True):
    home=prefix or "./"
      cup=f'<a class="trophy"  href="{prefix}scoreboard.html" aria-label="Scoreboard" title="Scoreboard">\U0001f3c6</a>' if trophy else ''
    return ('<nav class="sitenav" aria-label="Site">'
      f'<span class="home"><a href="{home}">Home</a> '
      f'{cup}</span>'
      f'<a href="{prefix}start-here.html">Start here</a>'
      f'<a href="{prefix}sources.html">Sources</a>'
      f'<a href="{prefix}stats.html">Statistics</a>'
      f'<a href="{prefix}policies.html">Policies</a>'
      f'<a href="{prefix}organograma.html">Organization chart</a>'
      f'<a href="{prefix}feed.xml">Atom feed</a>'
      f'<a href="{prefix}oai.xml">OAI-PMH</a>'
      f'<a href="{prefix}sitemap.xml">Sitemap</a>'
      f'<a href="{prefix}resolver.html">Identifier resolver</a></nav>')

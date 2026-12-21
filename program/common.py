import json,pathlib,re,unicodedata,datetime,os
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

#!/usr/bin/env python3
"""Dragonfly publishing test: after generation, verify the whole article
end to end (page + LaTeX + PDF) against article-standard.md, like the
question pages verify the whole page after posting."""
import re,pathlib,shutil,subprocess,html,json
from common import display_code,CFG,published_iso,published_long,published_citation_date
from quality_check import quality_report,MIN_SCORE as QUALITY_MIN
def ref_text(r):
    if isinstance(r,dict):
        s=f"{r.get('authors','')} ({r.get('year','')}). {r.get('title','')}. {r.get('source','')}."
        if r.get("doi"):
            d=str(r['doi']).strip()
            for pre in ("https://doi.org/","http://doi.org/","doi:"):
                if d.lower().startswith(pre): d=d[len(pre):]
            s+=f" https://doi.org/{d}"
        elif r.get("url"): s+=f" {r['url']}"
        return s
    return str(r)
def pdf_page_count(path):
    """Authoritative PDF page count, fail-closed (Paulo: 10-15 pages, no
    exceptions). pdfinfo (poppler) reads the PDF page tree; pdftotext form
    feeds cross-check it. Returns (pages, errors): pages is None and errors
    non-empty whenever the count cannot be proven - a paper whose page
    count is unproven is never published. Counting form feeds alone was
    the old gate: it trusts extracted text, ignores tool failures, and a
    blank/short final page can shift it."""
    errors=[]
    if not shutil.which("pdfinfo"):
        return None,["pdfinfo (poppler) missing: PDF page count cannot be proven (10-15 pages gate)"]
    r=subprocess.run(["pdfinfo",str(path)],capture_output=True,text=True)
    m=re.search(r"^Pages:\s*(\d+)\s*$",r.stdout or "",re.M)
    if r.returncode!=0 or not m:
        return None,[f"pdfinfo failed to read PDF page count: {(r.stderr or r.stdout or '')[:200]}"]
    pages=int(m.group(1))
    if not shutil.which("pdftotext"):
        return None,["pdftotext (poppler) missing: PDF cannot be verified end to end"]
    r2=subprocess.run(["pdftotext",str(path),"-"],capture_output=True,text=True)
    if r2.returncode!=0:
        return None,[f"pdftotext failed on PDF: {(r2.stderr or '')[:200]}"]
    feeds=(r2.stdout or "").count("\f")
    if feeds!=pages:
        errors.append(f"PDF page count disagreement: pdfinfo={pages} pdftotext={feeds}")
    lo=int(CFG.get("min_pages",10)); hi=int(CFG.get("max_pages",15))
    if not (lo<=pages<=hi):
        errors.append(f"PDF must be {lo}-{hi} pages: {pages}")
    return pages,errors
def verify(a,ids,base):
    e=[]
    _q=quality_report(a)
    if not _q["approved"]:
        _weak=", ".join(f"{k} {_q['criteria'][k]['score']}/{_q['criteria'][k]['max']}" for k in _q.get("weak_criteria",[]))
        _notes="; ".join(f"{k}: {'; '.join(_q['criteria'][k]['notes'])}" for k in _q.get("weak_criteria",[]) if _q['criteria'][k]['notes'])
        e.append(f"content quality {_q['score']}/100 barred (minimum {QUALITY_MIN} and every criterion >=80% of its max; weak: {_weak or 'none'}; hard: {'; '.join(_q.get('hard_failures',[])) or 'none'}; fix exactly: {_notes or 'see quality_check.py correction report'})")
    d=pathlib.Path(base)/"articles"/a["slug"]
    for f in ("index.html","article.json","article.tex","article.pdf"):
        if not (d/f).exists(): e.append(f"missing generated file {d/f} (generator must produce index.html + article.json + article.tex + article.pdf in articles/{a['slug']}/)")
    if e: return e
    # Pagina padrao unica TOP 2 (Paulo 2026-12-25 09:04, previa 08:56):
    # menu superior so Home centralizado, texto Dragonfly no final,
    # PDF/LaTeX diretos, codigo para a pagina do paper, sem compartilhar.
    _page=(d/"index.html").read_text(encoding="utf-8")
    for x in ('data-top2="2026-12-25-0904"','class="topmenu"',
              '<a href="https://andradepsa.github.io/fly/">Home</a>',
              'href="article.pdf" download','href="article.tex" download',
              'Dragonfly code:','How to cite',
              'A science communication website with scientific articles of 10 to 15 pages'):
        if x not in _page: e.append(f"paper page off-pattern TOP 2: missing {x}")
    for x in ('id="menu-btn"','id="menu-zone"','class="sitenav"','dgShare','>Share<'):
        if x in _page: e.append(f"paper page off-pattern TOP 2: old menu/share still present {x}")
    if "download?slug=" in _page: e.append("paper page off-pattern: old counted download address download?slug= (TOP 2 direct article.pdf/article.tex required)")
    _data=json.loads((d/"article.json").read_text(encoding="utf-8"))
    _pat=pathlib.Path(__file__).resolve().parent.parent
    h=(d/"article.json").read_text(encoding="utf-8")
    for _f in ("paper.html","_worker.js"):
        if (_pat/_f).exists(): h+=(_pat/_f).read_text(encoding="utf-8")
    tex=(d/"article.tex").read_text(encoding="utf-8")
    pdf=(d/"article.pdf").read_bytes()
    if not pdf.startswith(b"%PDF"): e.append(f"article.pdf is not a real PDF (starts with {pdf[:8]!r}, expected b'%PDF'); recompile from article.tex")
    if len(pdf)<15000: e.append(f"article.pdf too small to be a typeset paper: {len(pdf)} bytes (expected at least 15000); recompile the full LaTeX")
    journal=f"Dragonfly Journal of {a['discipline']}"
    pdf_text=""
    _npages,_perr=pdf_page_count(d/"article.pdf")
    e+=_perr
    if shutil.which("pdftotext"):
        r=subprocess.run(["pdftotext",str(d/"article.pdf"),"-"],capture_output=True,text=True)
        if r.returncode!=0: e.append(f"pdftotext failed on PDF: {(r.stderr or '')[:200]}")
        pdf_text=r.stdout or ""
        flat=" ".join(pdf_text.split())
        for label,needle in [("journal name",journal.upper()),("title",a["title"]),
            ("ORCID",CFG["author_orcid"]),("abstract heading","Abstract"),
            ("keywords","Keywords:"),("declarations","Declarations"),
            ("references","References"),("license","CC BY 4.0"),("Dragonfly code",display_code(ids.get("code",""))),
            ("publication day/month/year + Greenwich time",published_long(a))]:
            if needle not in flat: e.append(f"PDF missing {label}: expected text {needle[:80]!r} not found in extracted PDF text")
        for sec in a["sections"]:
            if sec["title"] not in flat: e.append(f"PDF missing section: {sec['title']}")
        if a["author"] in flat: e.append("author name must not appear in the paper (journal name + ORCID only)")
    from generate_article import article_base
    _canon=f"https://andradepsa.github.io/fly/articles/{a['slug']}/"
    _pdf=f"{article_base(a)}/articles/{a['slug']}/article.pdf"
    for label,needle in [("title",a["title"]),("author",a["author"]),("ORCID",CFG["author_orcid"]),
        ("abstract",a["abstract"][:80]),("Dragonfly code visible",display_code(ids.get("code",""))),
        ("canonical central single page",_canon),
        ("citation_pdf_url discipline preserved",_pdf),
        ("citation meta","citation_title"),
        ("robots max snippet",'name="robots" content="index,follow,max-image-preview:large,max-snippet:-1'),
        ("OG article",'og:type'),("OG url canonical",'og:url'),
        ("Twitter card",'summary_large_image'),("OG image",'og:image'),("DC.title",'DC.title'),
        ("citation abstract url",'citation_abstract_html_url'),
        ("BreadcrumbList JSON-LD","BreadcrumbList"),("ScholarlyArticle graph",'"@graph"'),
        ("Atom autodiscovery",'application/atom+xml'),("sitemap discovery",'sitemap.xml'),
        ("PDF alternate",'application/pdf'),("LaTeX alternate",'application/x-tex'),
        ("justified text","text-align:justify"),("single h1 marker",'article-title'),
        ("JSON-LD ScholarlyArticle","ScholarlyArticle"),("license","CC BY 4.0"),
        ("declarations","declarations"),("references heading","References"),
        ("direct PDF download","article.pdf"),("direct LaTeX download","article.tex"),
        ("visible publication date+UTC",published_long(a)),
        ("time datetime UTC",published_iso(a)),
        ("citation_date",'citation_date'),
        ("hreflang en",'hreflang="en"'),
        ("hreflang x-default",'hreflang="x-default"'),
        ("license link",'creativecommons.org/licenses/by/4.0'),
        ("OG image 1200x630 alt/type",'og:image:width'),
        ("OG image height",'og:image:height'),
        ("OG image alt",'og:image:alt'),
        ("OG image type",'og:image:type'),
        ("twitter image",'twitter:image'),
        ("twitter image alt",'twitter:image:alt'),
        ("article published_time","article:published_time"),
        ("article section","article:section"),
        ("DC.creator",'DC.creator'),
        ("DC.identifier Dragonfly code",'DC.identifier'),
        ("DC.relation canonical",'DC.relation'),
        ("citation_author_orcid",'citation_author_orcid'),
        ("citation_fulltext_html_url",'citation_fulltext_html_url'),
        ("citation_keywords",'citation_keywords'),
        ("JSON-LD thumbnail","thumbnailUrl"),("JSON-LD citations","citation:"),
        ("JSON-LD about keywords","about:"),
        ("keywords meta",'keywords'),

        ("citation_publication_date","citation_publication_date"),
        ("DC.date",'DC.date'),
        ("article:published_time","article:published_time"),
        ("JSON-LD datePublished",'datePublished')]:
        if needle not in h: e.append(f"page/JSON missing {label}: expected {needle[:80]!r} not found in article.json + paper.html + _worker.js")
    for s in a["sections"]:
        if s["title"] not in h: e.append(f"page/JSON missing section title {s['title']!r}")
        elif s["text"][:60] not in h: e.append(f"page/JSON missing section '{s['title']}' body (expected text starting {s['text'][:60]!r})")
        if s["title"] not in tex: e.append(f"LaTeX missing section {s['title']!r} (expected a section with exactly this title in article.tex)")
    for i,r in enumerate(a["references"],1):
        t=ref_text(r)
        if t.split(" http")[0][:60] not in h and str(r.get("title",""))[:60] not in h: e.append(f"page/JSON missing reference [{i}]: expected {t[:80]!r}")
    for label,needle in [("title",a["title"][:60]),("journal name",journal),("ORCID",CFG["author_orcid"]),
        ("Dragonfly code",display_code(ids.get("code",""))),
        ("abstract box","Abstract"),("keywords","Keywords:"),("declarations","Declarations"),
        ("references","References"),("bibliography","thebibliography"),("citations",r"\cite{"),
        ("geometry","geometry"),("hyperref metadata","pdftitle"),("masthead/header","fancyhead"),
        ("section styling","titleformat"),("license","CC BY 4.0"),
        ("publication date+UTC in LaTeX",published_long(a)),
        ("publication ISO UTC in LaTeX",published_iso(a))]:
        if needle not in tex: e.append(f"LaTeX missing {label}: expected {needle[:80]!r} in article.tex")
    if a["author"] in tex: e.append("author name must not appear in the LaTeX paper (journal name + ORCID only)")
    if '<html lang="en">' not in h: e.append('page lang is not en: expected <html lang="en"> in the generated page')
    _desc=" ".join(str(a.get("abstract","")).split())
    if len(_desc)<50: e.append(f"abstract too short for meta description (SEO): {len(_desc)} chars, need at least 50 (abstract itself must be 150-250 words)")
    _urn_where=[n for n,t in [("article.json",(d/"article.json").read_text(encoding="utf-8")),("article.tex",tex),("article.pdf text",pdf_text)] if "urn:m10" in t]
    if _urn_where: e.append(f"old URN identifier 'urn:m10' must not appear (Dragonfly code only); found in: {', '.join(_urn_where)}")
    if _data.get("canonical")!=_canon: e.append(f"article.json canonical is {_data.get('canonical')!r}, required exactly {_canon!r} (central single page)")
    if _data.get("pdf_url")!=_pdf: e.append(f"article.json pdf_url is {_data.get('pdf_url')!r}, required exactly {_pdf!r} (discipline PDF URL preserved)")
    for x in ("sharelinks","Share on X","linkedin.com/sharing","wa.me/?text=","twitter.com/intent"):
        if x in h: e.append(f"share button {x!r} must not be on article page (owner decision: no Share on X/LinkedIn/WhatsApp/E-mail); remove it from the page pattern")
    for x in ("lorem","placeholder","TODO"):
        _ph=[n for n,t in [("page/JSON",h),("article.tex",tex)] if x in t]
        if _ph: e.append(f"placeholder {x!r} in output ({', '.join(_ph)}); replace with real content")
    return e

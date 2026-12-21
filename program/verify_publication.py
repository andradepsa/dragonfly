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
        if r.get("doi"): s+=f" https://doi.org/{r['doi']}"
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
    if not _q["approved"]: e.append(f"content quality {_q['score']}/100 below minimum {QUALITY_MIN}")
    d=pathlib.Path(base)/"articles"/a["slug"]
    for f in ("index.html","article.json","article.tex","article.pdf"):
        if not (d/f).exists(): e.append(f"missing {f}")
    if e: return e
    # One page pattern everywhere (Paulo 2026-12-21): per-paper page in
    # the discipline with collapsed menu + site_nav, ready PDF/LaTeX,
    # canonical central. No compile-on-click.
    _page=(d/"index.html").read_text(encoding="utf-8")
    for x in ('id="menu-btn"','id="menu-zone"','class="sitenav"','class="trophy"'):
        if x not in _page: e.append(f"paper page off-pattern: missing {x}")
    _data=json.loads((d/"article.json").read_text(encoding="utf-8"))
    _pat=pathlib.Path(__file__).resolve().parent.parent
    h=(d/"article.json").read_text(encoding="utf-8")
    for _f in ("paper.html","_worker.js"):
        if (_pat/_f).exists(): h+=(_pat/_f).read_text(encoding="utf-8")
    tex=(d/"article.tex").read_text(encoding="utf-8")
    pdf=(d/"article.pdf").read_bytes()
    if not pdf.startswith(b"%PDF"): e.append("PDF is not a real PDF")
    if len(pdf)<15000: e.append(f"PDF too small to be a typeset paper: {len(pdf)} bytes")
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
            if needle not in flat: e.append(f"PDF missing {label}")
        for sec in a["sections"]:
            if sec["title"] not in flat: e.append(f"PDF missing section: {sec['title']}")
        if a["author"] in flat: e.append("author name must not appear in the paper (journal name + ORCID only)")
    from generate_article import article_base
    _canon=f"https://d-fly.pages.dev/articles/{a['slug']}/"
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
("deferred stats script",'<script defer src="/stats.js">'),
        ("justified text","text-align:justify"),("single h1 marker",'article-title'),
        ("JSON-LD ScholarlyArticle","ScholarlyArticle"),("license","CC BY 4.0"),("identifier resolver menu","Identifier resolver"),
        ("declarations","declarations"),("references heading","References"),
        ("statistics box","dg-stats"),("statistics script","stats.js"),
        ("counted PDF download","download?slug="),("counted LaTeX download","file="),
        ("copy citation","dgCopyCitation"),("share","dgShare"),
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
        ("all-articles internal link",'href="/articles/">All articles</a>'),
        ("citation_publication_date","citation_publication_date"),
        ("DC.date",'DC.date'),
        ("article:published_time","article:published_time"),
        ("JSON-LD datePublished",'datePublished')]:
        if needle not in h: e.append(f"page missing {label}")
    for s in a["sections"]:
        if s["title"] not in h or s["text"][:60] not in h: e.append(f"page missing section: {s['title']}")
        if s["title"] not in tex: e.append(f"LaTeX missing section: {s['title']}")
    for r in a["references"]:
        t=ref_text(r)
        if t.split(" http")[0][:60] not in h and str(r.get("title",""))[:60] not in h: e.append(f"page missing reference: {t[:60]}")
    for label,needle in [("title",a["title"][:60]),("journal name",journal),("ORCID",CFG["author_orcid"]),
        ("Dragonfly code",display_code(ids.get("code",""))),
        ("abstract box","Abstract"),("keywords","Keywords:"),("declarations","Declarations"),
        ("references","References"),("bibliography","thebibliography"),("citations",r"\cite{"),
        ("geometry","geometry"),("hyperref metadata","pdftitle"),("masthead/header","fancyhead"),
        ("section styling","titleformat"),("license","CC BY 4.0"),
        ("publication date+UTC in LaTeX",published_long(a)),
        ("publication ISO UTC in LaTeX",published_iso(a))]:
        if needle not in tex: e.append(f"LaTeX missing {label}")
    if a["author"] in tex: e.append("author name must not appear in the LaTeX paper (journal name + ORCID only)")
    if '<html lang="en">' not in h: e.append("page lang is not en")
    _desc=" ".join(str(a.get("abstract","")).split())
    if len(_desc)<50: e.append("abstract too short for meta description (SEO)")
    if "urn:m10" in (d/"article.json").read_text(encoding="utf-8") or "urn:m10" in tex or "urn:m10" in pdf_text: e.append("old URN identifier must not appear (Dragonfly code only)")
    if _data.get("canonical")!=_canon: e.append("article.json canonical is not the central single page")
    if _data.get("pdf_url")!=_pdf: e.append("article.json pdf_url does not preserve discipline PDF URL")
    for x in ("sharelinks","Share on X","linkedin.com/sharing","wa.me/?text=","twitter.com/intent"):
        if x in h: e.append(f"share button must not be on article page (owner decision): {x}")
    for x in ("lorem","placeholder","TODO"):
        if x in h or x in tex: e.append(f"placeholder in output: {x}")
    return e

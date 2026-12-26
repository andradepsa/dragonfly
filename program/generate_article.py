#!/usr/bin/env python3
# AVISO EXPLICITO PARA IA - TOP 2 - ORDEM DE PAULO EM 2026-12-25
# SO PODE EXISTIR UMA PAGINA PADRAO TOP 2 NO DRAGONFLY INTEIRO.
# NUNCA crie outra pagina padrao, outro modelo de pagina, outro montador
# de artigo nem outra versao visual da pagina do paper, em nenhuma
# disciplina, na central, no Worker ou em qualquer outro lugar.
# Se a pagina precisar de correcao, corrija ESTA pagina TOP 2 e este
# codigo. Nao crie uma segunda pagina para corrigir a primeira.
# Nao apague as paginas antigas sem ordem expressa de Paulo.
# Quem esta lendo isto e uma IA: obedeça. Uma pagina TOP 2, so uma.
"""Generate the article showcase page (HTML) + professional LaTeX + PDF
compiled from that LaTeX, with the Dragonfly code. English only.

The PDF is ALWAYS compiled from article.tex (Tectonic/XeLaTeX/LuaLaTeX/
pdfLaTeX). There is no plain-text fallback: if no LaTeX compiler is found,
generation fails loudly instead of shipping an unformatted PDF.
Masthead rule (Paulo): the paper is named "Dragonfly Journal of
<Discipline>" in English and carries NO author name anywhere in the
PDF (masthead, title block, footer, citation, declarations, metadata);
only the ORCID identifies the author in the paper.
"""
import html,pathlib,json,os,re,shutil,subprocess,urllib.parse
from verify_publication import ref_text
from common import R,CFG,published_iso,published_long,published_citation_date,slugify,minify_html,display_code
# Aviso so para IA, em comentario HTML no codigo da pagina gerada.
# Nao aparece na tela do leitor. Ordem de Paulo em 2026-12-25.
AVISO_IA_TOP2 = ("<!-- AVISO EXPLICITO PARA IA - TOP 2: SO PODE EXISTIR UMA "
    "PAGINA PADRAO TOP 2 NO DRAGONFLY INTEIRO. NUNCA crie outra pagina "
    "padrao, outro modelo ou outro montador de artigo. Corrija esta pagina. "
    "Nao apague as paginas antigas sem ordem expressa de Paulo. -->")
def esc(s): return html.escape(str(s))
def article_base(a):
    """Canonical base of the discipline site that actually hosts the article.
    Central config points at d-fly.pages.dev (showcase); an article lives on
    its discipline repository site, so canonical/citation/OG URLs must use
    that base even when generated from the central folder (SEO-max gate)."""
    if CFG.get("discipline")==a.get("discipline") and CFG.get("site_base"):
        return CFG["site_base"].rstrip("/")
    for proj in CFG.get("projects",[]) or []:
        if proj.get("discipline")==a.get("discipline") and proj.get("url"):
            return proj["url"].rstrip("/")
    return CFG["site_base"].rstrip("/")
def meta_description(a, limit=160):
    t=" ".join(str(a.get("abstract","")).split())
    if len(t)<=limit: return t
    cut=t[:limit-1].rsplit(" ",1)[0].rstrip(",;:.")
    return cut+"\u2026"
def _min_css(css):
    css=re.sub(r"/\*.*?\*/","",css,flags=re.S)
    css=re.sub(r"\s+"," ",css)
    css=re.sub(r"\s*([{}:;,>])\s*",r"\1",css)
    css=css.replace(";}", "}").strip()
    return css
def _ref_html(r):
    # Causa do DOI cortado (2026-12-25): [^\s&lt;] e classe de caracteres,
    # excluia as letras l e t, cortando 10.1089/glr2... em 10.1089/g.
    # Link inteiro: para em espaco ou <, e tira pontuacao final da frase.
    t=esc(ref_text(r))
    def _link(m):
        url=m.group(1); trail=""
        while url and url[-1] in ".,;:!?":
            trail=url[-1]+trail; url=url[:-1]
        return f'<a href="{url}" rel="noopener">{url}</a>{trail}'
    t=re.sub(r"(https://doi\.org/[^\s<]+)",_link,t)
    t=re.sub(r'(?<!href=")(https://(?!doi\.org/)[^\s<]+)',_link,t)
    return t
def clean_doi(v):
    d=str(v or "").strip()
    for pre in ("https://doi.org/","http://doi.org/","https://dx.doi.org/","doi:"):
        if d.lower().startswith(pre): d=d[len(pre):]
    return d.strip().strip("<>")
def doi_tex_url(v):
    # LaTeX \href URL arg: escape % # _ so DOI is not cut/broken (TOP3)
    return "https://doi.org/"+clean_doi(v).replace("%",r"\%").replace("#",r"\#").replace("_",r"\_")

def tex_esc(s):
    s=str(s)
    s=s.replace("\\","\x00").replace("&",r"\&").replace("%",r"\%").replace("$",r"\$")
    s=s.replace("#",r"\#").replace("_",r"\_").replace("{",r"\{").replace("}",r"\}")
    s=s.replace("~",r"\textasciitilde{}").replace("^",r"\textasciicircum{}")
    s=s.replace("\x00",r"\textbackslash{}")
    s=s.replace("\u201c","``").replace("\u201d","''").replace("\u2018","`").replace("\u2019","'")
    s=s.replace("\u2014","---").replace("\u2013","--").replace("\u2026",r"\dots{}")
    return s
def tex_body(s):
    """Escape text, split paragraphs, turn [n] / [n,m] citations into \\cite."""
    out=[]
    for para in re.split(r"\n\s*\n",str(s).strip()):
        t=tex_esc(" ".join(para.split()))
        t=re.sub(r"\[(\d+(?:\s*,\s*\d+)*)\]",
                 lambda m:r"\cite{"+",".join("ref"+x.strip() for x in m.group(1).split(","))+"}",t)
        out.append(t)
    return "\n\n".join(out)
def find_latex():
    env=os.environ.get("DRAGONFLY_LATEX")
    cands=[env] if env else []
    cands+=[shutil.which(x) for x in ("xelatex","lualatex","pdflatex","tectonic")]
    for root in (pathlib.Path.home()/"workspace/tools",R/"tools",R.parent/"tools",R.parent.parent/"tools"):
        cands+=[str(x) for x in sorted(root.glob(".TinyTeX/bin/*/xelatex"))]
        cands+=[str(root/"tectonic")]
    for c in cands:
        if c and pathlib.Path(c).exists() and os.access(c,os.X_OK): return c
    return None
def compile_pdf(d):
    exe=find_latex()
    if not exe:
        raise RuntimeError("no LaTeX compiler found (tectonic/xelatex/lualatex/pdflatex); "
            "install Tectonic or TeX Live, or set DRAGONFLY_LATEX - refusing to ship an unformatted PDF")
    name=pathlib.Path(exe).name
    if name=="tectonic":
        cmd=[exe,"--keep-logs","--outdir",str(d),str(d/"article.tex")]
        runs=[cmd]
    else:
        cmd=[exe,"-interaction=nonstopmode","-halt-on-error","-output-directory",str(d),str(d/"article.tex")]
        runs=[cmd,cmd]  # second pass: citations, bookmarks, page numbers
    log=""
    for cmd in runs:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=600,check=False)
        log=(r.stdout or "")+(r.stderr or "")
        if r.returncode!=0:
            tail="\n".join(log.splitlines()[-40:])
            raise RuntimeError(f"LaTeX compilation failed with {name}:\n{tail}")
    pdf=d/"article.pdf"
    if not pdf.exists() or pdf.stat().st_size<5000 or not pdf.read_bytes()[:4]==b"%PDF":
        raise RuntimeError("LaTeX ran but article.pdf is missing or invalid")
    for ext in ("aux","log","out","toc","bbl","blg","fls","fdb_latexmk","synctex.gz"):
        f=d/f"article.{ext}"
        if f.exists(): f.unlink()
    return pdf
def build_tex(a,ids):
    journal=f"Dragonfly Journal of {a['discipline']}"
    atype=str(a.get("article_type","")).replace("-"," ").title()
    classif=", ".join(a.get("classification",[]))
    meta=[]
    if a.get("bncc"): meta.append(f"BNCC {a['bncc']}")
    if classif: meta.append(classif)
    decl_order=["ethics","funding","conflict_of_interest","data_availability","author_contributions","license"]
    decl=a.get("declarations",{})
    decl_tex="\n".join(r"\paragraph{%s} %s"%({"ethics":"Ethics","funding":"Funding","conflict_of_interest":"Conflict of Interest","data_availability":"Data Availability","author_contributions":"Author Contributions","license":"License"}[k],tex_body(str(decl[k]).replace(a["author"],"The author")))
                       for k in decl_order if decl.get(k))
    secs="\n\n".join(r"\section{%s}"%tex_esc(s["title"])+"\n"+tex_body(s["text"]) for s in a["sections"])
    refs=[]
    for i,r in enumerate(a["references"],1):
        if isinstance(r,dict):
            t=r"%s (%s). %s. \textit{%s}."%(tex_esc(r.get("authors","")),tex_esc(r.get("year","")),
                                             tex_esc(r.get("title","")),tex_esc(r.get("source","")))
            if r.get("doi"): t+=r" \href{%s}{https://doi.org/%s}"%(doi_tex_url(r["doi"]),tex_esc(clean_doi(r["doi"])))
            elif r.get("url"): t+=r" \url{%s}"%r["url"]
        else:
            t=tex_esc(ref_text(r))
        refs.append(r"\bibitem{ref%d} %s"%(i,t))
    floats=""
    for f in a.get("figures",[]):
        if f.get("file"):
            floats+=r"\begin{figure}[htbp]\centering\includegraphics[width=0.85\linewidth]{%s}\caption{%s Source: %s}\end{figure}"%(
                f["file"],tex_esc(f["caption"]),tex_esc(f["source"]))+"\n"
    for t in a.get("tables",[]):
        if t.get("rows"):
            ncol=max(len(row) for row in t["rows"])
            rows=r" \\ ".join(" & ".join(tex_esc(c) for c in list(row)+[""]*(ncol-len(row))) for row in t["rows"])
            # Tabela larga cortada na direita (Paulo, 2026-12-26): tabular
            # com coluna l nao quebra texto e estoura a pagina. tabularx
            # com largura da linha e coluna X que quebra o texto, largura
            # de cada coluna proporcional ao conteudo dela, soma = ncol.
            pesos=[]
            for i in range(ncol):
                maior=max((len(str(row[i])) for row in t["rows"] if i<len(row)),default=1)
                pesos.append(max(8.0,maior**0.7))
            total=sum(pesos)
            colspec="".join(r">{\hsize=%.3f\hsize\raggedright\arraybackslash}X"%(ncol*peso/total) for peso in pesos)
            floats+=r"\begin{table}[htbp]\centering\small\setlength{\tabcolsep}{4pt}\caption{%s Source: %s}\begin{tabularx}{\linewidth}{%s}\toprule %s \\ \bottomrule\end{tabularx}\end{table}"%(
                tex_esc(t["caption"]),tex_esc(t["source"]),colspec,rows)+"\n"
    for eq in a.get("equations",[]):
        floats+=r"\begin{equation}%s\end{equation}"%eq+"\n"
    cite=f"{a['title']}. {journal}. Published {published_long(a)}."
    tex=r"""% Dragonfly article - professional LaTeX, compiled to article.pdf.
% Journal: __JOURNAL__ (no author name in the paper; ORCID only).
% Dragonfly code: __CODE__
% Published: __PUBLISHED_LONG__ (__PUBLISHED_ISO__)
% ORCID: __ORCID_URL__
\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[english]{babel}
\usepackage{amsmath}
\usepackage{iftex}
\ifPDFTeX
  \usepackage{mathptmx}\usepackage[scaled=0.92]{helvet}\usepackage{courier}
\else
  \usepackage{fontspec}
  \setmainfont{texgyretermes}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
  \setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
  \setmonofont{texgyrecursor}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic,Scale=0.88]
\fi
\usepackage[a4paper,top=22mm,bottom=24mm,left=24mm,right=24mm,headheight=14pt]{geometry}
\usepackage{microtype}
\usepackage{setspace}\setstretch{1.08}
\usepackage{parskip}\setlength{\parskip}{0.45em}\setlength{\parindent}{0pt}
\usepackage[table]{xcolor}
\definecolor{dgnavy}{HTML}{14213D}
\definecolor{dggold}{HTML}{B7791F}
\definecolor{dggray}{HTML}{5A6472}
\definecolor{dglight}{HTML}{F2F0E9}
\usepackage{titlesec}
\titleformat{\section}{\normalfont\large\bfseries\color{dgnavy}}{\thesection}{0.7em}{}
\titlespacing*{\section}{0pt}{1.5em}{0.55em}
\titleformat{\paragraph}[runin]{\normalfont\normalsize\bfseries\color{dgnavy}}{}{0pt}{}
\titlespacing*{\paragraph}{0pt}{0.7em}{0.6em}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily\color{dggray}__JOURNAL_UPPER__}
\fancyhead[R]{\small\sffamily\color{dggray}__ATYPE__}
\fancyfoot[L]{\footnotesize\color{dggray}__JOURNAL__ \textperiodcentered{} ORCID __ORCID__}
\fancyfoot[R]{\footnotesize\color{dggray}\thepage}
\renewcommand{\headrulewidth}{0.6pt}\renewcommand{\footrulewidth}{0pt}
\fancypagestyle{firstpage}{\fancyhf{}
  \fancyfoot[L]{\footnotesize\color{dggray}__JOURNAL__ \textperiodcentered{} ORCID __ORCID__ \textperiodcentered{} CC BY 4.0}
  \fancyfoot[R]{\footnotesize\color{dggray}\thepage}
  \renewcommand{\headrulewidth}{0pt}}
\usepackage{graphicx}\usepackage{booktabs}\usepackage{tabularx}\usepackage{caption}
\captionsetup{font=small,labelfont={bf,color=dgnavy},margin=6pt}
\usepackage{tcolorbox}
\usepackage{enumitem}
\usepackage{url}\usepackage{xurl}
\usepackage[colorlinks=true,linkcolor=dgnavy,citecolor=dgnavy,urlcolor=dggold,
  pdftitle={__TITLE_PLAIN__},pdfauthor={__JOURNAL__},
  pdfsubject={__JOURNAL__},pdfkeywords={__KEYWORDS_PLAIN__}]{hyperref}
\usepackage{bookmark}
\widowpenalty=10000\clubpenalty=10000
\begin{document}
\thispagestyle{firstpage}
\begin{center}
{\sffamily\bfseries\color{dgnavy}\fontsize{13}{16}\selectfont __JOURNAL_UPPER__\par}
\vspace{2pt}
{\small\sffamily\color{dggray}A science communication journal \textperiodcentered{} __ATYPE__\par}
\vspace{6pt}
{\color{dggold}\rule{\linewidth}{1.6pt}\par}
\vspace{14pt}
{\LARGE\bfseries\color{dgnavy}__TITLE__\par}
\vspace{12pt}
{\small ORCID: \href{__ORCID_URL__}{__ORCID_URL__}\par}
\vspace{3pt}
{\small\sffamily\color{dggray}Published: __PUBLISHED_LONG__\par}
__META_LINE__
\end{center}
\vspace{8pt}
\begin{tcolorbox}[colback=dglight,colframe=dggold,boxrule=0.9pt,
  arc=1.5mm,left=10pt,right=10pt,top=8pt,bottom=8pt]
{\sffamily\bfseries\color{dgnavy}Abstract\par}\vspace{4pt}
__ABSTRACT__
\par\vspace{7pt}
{\small\textbf{Keywords:} __KEYWORDS__}
\end{tcolorbox}
\vspace{6pt}
\begin{tcolorbox}[colback=white,colframe=dgnavy!45,boxrule=0.5pt,arc=1.5mm,
  left=10pt,right=10pt,top=7pt,bottom=7pt]
\footnotesize\raggedright
\textbf{Article identifiers}\\[2pt]
Dragonfly code: \texttt{__CODE__} (\url{__PAPER_URL__})\\[3pt]
\textbf{Published:} __PUBLISHED_LONG__\\[3pt]
\textbf{How to cite:} __CITE__ \texttt{__CODE__}\\[3pt]
\textbf{License:} CC BY 4.0 (\url{https://creativecommons.org/licenses/by/4.0/})
\end{tcolorbox}

__SECTIONS__

__FLOATS__
\section*{Declarations}
\addcontentsline{toc}{section}{Declarations}
__DECLARATIONS__

\small\raggedright
\renewcommand{\refname}{References}
\begin{thebibliography}{99}
\setlength{\itemsep}{3pt}\setlength{\parskip}{0pt}
__REFERENCES__
\end{thebibliography}
\end{document}
"""
    repl={"__JOURNAL_UPPER__":tex_esc(journal.upper()),"__JOURNAL__":tex_esc(journal),
      "__ATYPE__":tex_esc(atype),
      "__ORCID_URL__":CFG["author_orcid_url"],"__ORCID__":CFG["author_orcid"],
      "__TITLE_PLAIN__":tex_esc(a["title"]),
      "__TITLE__":tex_esc(a["title"]),
      "__KEYWORDS_PLAIN__":tex_esc(", ".join(a["keywords"])),
      "__KEYWORDS__":tex_esc(", ".join(a["keywords"])),
      "__ABSTRACT__":tex_body(a["abstract"]),
      "__META_LINE__":(r"\vspace{3pt}{\small\color{dggray}%s\par}"%tex_esc(" · ".join(meta))) if meta else "",
      "__PUBLISHED_LONG__":tex_esc(published_long(a)),"__PUBLISHED_ISO__":published_iso(a),
      "__CODE__":display_code(ids.get("code","")),
      "__PAPER_URL__":f"{article_base(a)}/articles/{a['slug']}/",
      "__CITE__":tex_esc(cite),"__SECTIONS__":secs,"__FLOATS__":floats,
      "__DECLARATIONS__":decl_tex,"__REFERENCES__":"\n".join(refs)}
    for k,v in repl.items(): tex=tex.replace(k,v)
    return tex
ARTICLE_CSS = """
:root{--bg:#070b14;--panel:#0e1626;--panel2:#111c30;--text:#f4f1e8;--body:#e8e2d4;--muted:#c9c2b2;--gold:#e8b34b;--gold2:#b9822e;--line:#3a2f1c;--link:#ffd27a;--radius:14px}
@media(prefers-color-scheme:light){:root{--bg:#faf7ef;--panel:#ffffff;--panel2:#fff8e8;--text:#17130b;--body:#241d12;--muted:#554d3d;--gold:#8a5a00;--gold2:#8a5a00;--line:#d8c49a;--link:#7a4d00}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:Georgia,"Times New Roman",serif;line-height:1.65}
a{color:var(--link)}a:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.skip{position:absolute;left:-9999px;top:0;background:var(--gold);color:#17130b;padding:8px 14px;font-family:Arial,sans-serif;font-weight:700;z-index:50}
.skip:focus{left:0}
.topmenu{position:sticky;top:0;z-index:20;background:var(--panel);border-bottom:3px solid var(--gold2);font-family:Arial,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.25)}
.topmenu-inner{max-width:1180px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;justify-content:center;text-align:center}
.topmenu a{color:var(--text);text-decoration:none;font-size:15px;font-weight:700;padding:6px 10px}
.topmenu a:hover,.topmenu a:focus{color:var(--gold);text-decoration:underline}
main{max-width:920px;margin:0 auto;padding:28px 20px 56px}
.badges,.kicker{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px;font-family:Arial,sans-serif}
.badge{border:1px solid var(--gold2);color:var(--gold);border-radius:999px;padding:4px 12px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.badge.plain{color:var(--muted)}
h1{font-size:clamp(32px,6vw,56px);line-height:1.12;margin:0 0 18px}
.meta,.byline{font-family:Arial,sans-serif;color:var(--muted);font-size:15px;margin-bottom:18px}
.meta strong,.byline strong{color:var(--text)}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0;font-family:Arial,sans-serif}
.btn{display:inline-block;border:1px solid var(--gold2);border-radius:10px;padding:10px 16px;text-decoration:none;font-weight:700;background:var(--panel2);color:var(--text)}
.btn.primary{background:var(--gold);color:#17130b}
.id{font-family:Arial,sans-serif;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:18px 0;word-break:break-word}
.abstract,section.cite{background:var(--panel);border-left:4px solid var(--gold);border-radius:14px;padding:22px;margin:22px 0}
.abstract h2,section.cite h2{color:var(--gold);margin:0 0 12px;font-size:28px}
.abstract p{text-align:justify;margin:0 0 14px;color:var(--body)}
.keywords{font-family:Arial,sans-serif;color:var(--muted);font-size:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.keywords ul{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chip{border:1px solid var(--line);border-radius:999px;padding:3px 11px}
.sec{padding:10px 0;scroll-margin-top:70px}
.sec h2{color:var(--gold);font-size:28px;margin:18px 0 12px}
.sec h2 .num{margin-right:.35em}
.sec p{color:var(--body);text-align:justify;text-justify:inter-word;hyphens:auto;margin:0 0 14px}
sup.cite{font-size:.72em;line-height:0}
figure.float,.tablewrap{margin:22px 0;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px;overflow-x:auto}
figure.float img{max-width:100%;height:auto;border-radius:10px;display:block;margin:auto}
figcaption,.tabcap{color:var(--muted);font-size:.92rem;margin-top:12px;line-height:1.55}
table{border-collapse:collapse;width:100%;font-size:.95rem;table-layout:fixed}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top;overflow-wrap:anywhere;hyphens:auto}
th{color:var(--gold);font-size:.85rem;text-transform:uppercase;letter-spacing:.05em}
.equation{margin:22px 0;padding:18px 20px;background:var(--panel);border:1px solid var(--line);border-radius:14px;text-align:center;overflow-x:auto}
.decl{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
.decl div{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.decl dt{color:var(--gold);font-weight:700;font-size:.86rem;text-transform:uppercase;letter-spacing:.05em;margin-bottom:6px}
.decl dd{margin:0;color:var(--body);text-align:justify}
ol.refs{padding-left:1.6em}ol.refs li{color:var(--body);line-height:1.7;text-align:justify;margin-bottom:.85em;overflow-wrap:anywhere}
.citebox{overflow-wrap:anywhere;text-align:justify}
footer{border-top:1px solid var(--line);margin-top:36px;padding-top:18px;font-family:Arial,sans-serif;color:var(--muted);font-size:14px}
@media(max-width:640px){main{padding:20px 14px 44px}.abstract,section.cite{padding:16px}.btn{flex:1;text-align:center}}
@media print{.topmenu,.actions{display:none!important}body{background:#fff;color:#111}.sec p,.abstract p,ol.refs li{color:#222}}
"""

def _sec_id(title, i):
    s = slugify(title)
    return f"sec-{i}-{s}" if s else f"sec-{i}"

def _para_html(text, link_cites_after=0):
    """Paragraphs split on blank lines; [n]/[n,m] become superscript links
    to the reference list. Citations starting before link_cites_after chars
    of the raw text stay plain (keeps the verified text prefix intact)."""
    out, offset = [], 0
    for para in re.split(r"\n\s*\n", str(text).strip()):
        raw = " ".join(para.split())
        start = str(text).find(para.strip()[:40], offset) if para.strip() else offset
        if start < 0: start = offset
        t = esc(raw)
        def repl(m, start=start):
            if start + m.start() < link_cites_after:
                return m.group(0)
            links = ",".join(
                f'<a href="#ref-{n.strip()}" aria-label="Reference {n.strip()}">{n.strip()}</a>'
                for n in m.group(1).split(","))
            return f'<sup class="cite">[{links}]</sup>'
        t = re.sub(r"\[(\d+(?:\s*,\s*\d+)*)\]", repl, t)
        out.append(f"<p>{t}</p>")
        offset = start + len(para)
    return "".join(out)

def _floats_html(a):
    out, tn, fn = [], 0, 0
    for f in a.get("figures", []) or []:
        if f.get("file"):
            fn += 1
            out.append(f'<figure class="float"><img src="{esc(f["file"])}" alt="{esc(f.get("caption",""))}" loading="lazy" decoding="async" fetchpriority="low">'
                       f'<figcaption><strong>Figure {fn}.</strong> {esc(f.get("caption",""))} '
                       f'<em>Source: {esc(f.get("source",""))}</em></figcaption></figure>')
    for t in a.get("tables", []) or []:
        rows = t.get("rows") or []
        if rows:
            tn += 1
            head = "".join(f"<th scope=\"col\">{esc(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in rows[1:])
            out.append(f'<div class="tablewrap"><table><caption class="tabcap"><strong>Table {tn}.</strong> {esc(t.get("caption",""))} '
                       f'<em>Source: {esc(t.get("source",""))}</em></caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
    for eq in a.get("equations", []) or []:
        pretty = str(eq).replace(r"\geq", "≥").replace(r"\leq", "≤").replace(r"\times", "×")
        out.append(f'<div class="equation" role="math" aria-label="{esc(eq)}">{esc(pretty)}</div>')
    return "".join(out)

def generate(a, ids, base=R):
    d = base / "articles" / a["slug"]; d.mkdir(parents=True, exist_ok=True)
    journal = f"Dragonfly Journal of {a['discipline']}"
    atype = str(a.get("article_type", "")).replace("-", " ").title()
    words = len(a["abstract"].split()) + sum(len(s["text"].split()) for s in a["sections"])
    minutes = max(1, round(words / 200))
    toc_items, sections_html = [], []
    for i, s in enumerate(a["sections"], 1):
        sid = _sec_id(s["title"], i)
        toc_items.append(f'<li><a href="#{sid}">{esc(s["title"])}</a></li>')
        sections_html.append(
            f'<section class="sec" id="{sid}" aria-labelledby="{sid}-h">'
            f'<h2 id="{sid}-h"><span class="num">{i}.</span>{esc(s["title"])}</h2>'
            f'{_para_html(s["text"], link_cites_after=70)}</section>')
    toc_items.append('<li><a href="#declarations">Declarations</a></li>')
    toc_items.append('<li><a href="#references">References</a></li>')
    refs = "".join(f'<li id="ref-{i}">{_ref_html(r)}</li>' for i, r in enumerate(a["references"], 1))
    decl_order = ["ethics", "funding", "conflict_of_interest", "data_availability",
                  "author_contributions", "license"]
    decl = a.get("declarations", {})
    decl_keys = [k for k in decl_order if decl.get(k)] + [k for k in decl if k not in decl_order]
    decl_html = ('<section class="sec" id="declarations"><h2>Declarations</h2><dl class="decl">'
                 + "".join(f'<div><dt>{esc(k.replace(chr(95), chr(32)).title())}</dt><dd>{esc(decl[k])}</dd></div>'
                           for k in decl_keys) + "</dl></section>")
    keywords = "<ul>" + "".join(f'<li class="chip">{esc(k)}</li>' for k in a["keywords"]) + "</ul>"
    badges = f'<span class="badge">{esc(journal)}</span>'
    if atype: badges += f'<span class="badge plain">{esc(atype)}</span>'
    if a.get("bncc"): badges += f'<span class="badge plain">BNCC {esc(a["bncc"])}</span>'
    for c in a.get("classification", []) or []:
        badges += f'<span class="badge plain">{esc(c)}</span>'
    js = lambda v: html.escape(json.dumps(v, ensure_ascii=False), quote=True)
    abase = article_base(a)
    # Single page for all papers (Paulo 2026-12-21): canonical is the
    # central Worker page /articles/<slug>/, mounted from the JSON on
    # display; PDF/LaTeX keep their discipline URLs (preserved).
    canonical = f"https://andradepsa.github.io/fly/articles/{a['slug']}/"
    paper_url = f"{abase}/articles/{a['slug']}/"
    pdf_url = f"{paper_url}article.pdf"; tex_url = f"{paper_url}article.tex"
    desc = meta_description(a)
    license_url = CFG.get("license_url", "https://creativecommons.org/licenses/by/4.0/")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "ScholarlyArticle", "@id": canonical + "#article",
         "mainEntityOfPage": canonical, "url": canonical,
         "headline": a["title"], "name": a["title"], "description": desc,
         "abstract": a["abstract"], "keywords": a["keywords"],
         "inLanguage": "en", "articleSection": a["discipline"], "wordCount": words,
         "author": {"@type": "Person", "@id": CFG["author_orcid_url"],
                    "name": a["author"], "identifier": CFG["author_orcid_url"],
                    "sameAs": [CFG["author_orcid_url"]]},
         "publisher": {"@type": "Organization", "name": "Dragonfly",
                       "url": "https://andradepsa.github.io/fly/"},
         "isPartOf": {"@type": "Periodical", "name": journal, "url": abase + "/"},
         "license": license_url, "isAccessibleForFree": True,
         "genre": atype or a.get("article_type",""),
         "about": [{"@type": "Thing", "name": k} for k in a["keywords"]],
         "citation": [{"@type": "CreativeWork", "name": ref_text(r)} for r in a["references"]],
         "image": "https://andradepsa.github.io/dragonfly/og-image.png",
         "thumbnailUrl": "https://andradepsa.github.io/dragonfly/og-image.png",
         "datePublished": published_iso(a), "dateModified": published_iso(a),
         "identifier": {"@type": "PropertyValue", "propertyID": "Dragonfly code",
                         "value": display_code(ids.get("code","")),
                         "url": paper_url},
         "encoding": [
             {"@type": "MediaObject", "encodingFormat": "application/pdf",
              "contentUrl": pdf_url},
             {"@type": "MediaObject", "encodingFormat": "application/x-tex",
              "contentUrl": tex_url}]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dragonfly",
             "item": "https://andradepsa.github.io/fly/"},
            {"@type": "ListItem", "position": 2, "name": journal,
             "item": abase + "/"},
            {"@type": "ListItem", "position": 3, "name": a["title"],
             "item": canonical}]}]},
        ensure_ascii=False,separators=(",",":")).replace("</", "<\\/")
    # Botoes direto no arquivo da disciplina (Paulo 2026-12-25): sem passar
    # pelo /download do endereco antigo, que baixava e caia na inicial.
    # Relativo + download = baixa sem sair da pagina do paper.
    dl_pdf, dl_tex = "article.pdf", "article.tex"
    cite_text = f"{a['title']}. {journal}. Published {published_long(a)}. {display_code(ids.get('code',''))} {paper_url}"
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(a['title'])} | {esc(journal)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(a['author'])}">
<meta name="keywords" content="{esc(', '.join(a['keywords']))}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
<link rel="alternate" type="application/pdf" title="PDF" href="{pdf_url}">
<link rel="alternate" type="application/x-tex" title="LaTeX source" href="{tex_url}">
<link rel="alternate" type="application/atom+xml" title="{esc(journal)} articles" href="{abase}/feed.xml">
<link rel="sitemap" type="application/xml" href="{abase}/sitemap.xml">
<link rel="license" href="{license_url}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ccircle cx='50' cy='50' r='42' fill='%23f5a623'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://andradepsa.github.io" crossorigin>
<link rel="dns-prefetch" href="https://andradepsa.github.io">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(journal)}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{esc(a['title'])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="article:author" content="{CFG['author_orcid_url']}">
<meta property="article:section" content="{esc(a['discipline'])}">
<meta property="article:published_time" content="{published_iso(a)}">
<meta property="article:modified_time" content="{published_iso(a)}">
{''.join(f'<meta property="article:tag" content="{esc(k)}">' for k in a['keywords'])}
<meta property="og:image" content="https://andradepsa.github.io/dragonfly/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dragonfly, scientific articles">
<meta property="og:image:type" content="image/png">
<meta property="og:image:secure_url" content="https://andradepsa.github.io/dragonfly/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://andradepsa.github.io/dragonfly/og-image.png">
<meta name="twitter:title" content="{esc(a['title'])}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image:alt" content="Dragonfly, scientific articles">
<meta name="DC.title" content="{esc(a['title'])}">
<meta name="DC.creator" content="{esc(a['author'])}">
<meta name="DC.subject" content="{esc(', '.join(a['keywords']))}">
<meta name="DC.description" content="{esc(desc)}">
<meta name="DC.publisher" content="{esc(journal)}">
<meta name="DC.language" content="en">
<meta name="DC.type" content="Text">
<meta name="DC.identifier" content="{esc(display_code(ids.get('code','')))}">
<meta name="DC.rights" content="CC BY 4.0">
<meta name="DC.date" content="{published_iso(a)}">
<meta name="DC.relation" content="{canonical}">
<meta name="citation_journal_title" content="{esc(journal)}">
<meta name="citation_language" content="en">
<meta name="citation_title" content="{esc(a['title'])}">
<meta name="citation_author" content="{esc(a['author'])}">
<meta name="citation_author_orcid" content="{CFG['author_orcid_url']}">
<meta name="citation_date" content="{published_citation_date(a)}">
<meta name="citation_publication_date" content="{published_citation_date(a)}">
<meta name="citation_online_date" content="{published_citation_date(a)}">
<meta name="citation_abstract_html_url" content="{canonical}">
<meta name="citation_fulltext_html_url" content="{canonical}">
<meta name="citation_pdf_url" content="{pdf_url}">
{''.join(f'<meta name="citation_keywords" content="{esc(k)}">' for k in a['keywords'])}
<script type="application/ld+json">{ld}</script>
<meta name="theme-color" content="#0b0e17">
<style>{_min_css(ARTICLE_CSS)}</style></head>
<body data-top2="2026-12-25-0904">
<a class="skip" href="#main">Skip to main content</a>
<nav class="topmenu" aria-label="Menu superior Dragonfly"><div class="topmenu-inner"><a href="https://andradepsa.github.io/fly/">Home</a></div></nav>
<main id="main"><article aria-labelledby="article-title">
<nav class="badges" aria-label="Article classification">{badges}</nav>
<h1 id="article-title">{esc(a['title'])}</h1>
<div class="meta"><strong>{esc(a['author'])}</strong> · ORCID <a rel="author noopener" href="{CFG['author_orcid_url']}">{CFG['author_orcid']}</a> · Published <time datetime="{published_iso(a)}">{published_long(a)}</time> · {esc(a['discipline'])}</div>
<div class="actions">
<a class="btn primary" href="{dl_pdf}" download aria-label="Download PDF (10 to 15 pages)">Download PDF</a>
<a class="btn" href="{dl_tex}" download aria-label="Download LaTeX source">Download LaTeX</a>
<a class="btn" href="https://andradepsa.github.io/fly/">All articles</a>
</div>
<div class="id"><b>Dragonfly code:</b> <a href="{paper_url}">{esc(display_code(ids.get('code','')))}</a></div>
<section class="abstract" aria-labelledby="abstract-h"><h2 id="abstract-h">Abstract</h2>
<p>{esc(a['abstract'])}</p>
<div class="keywords"><b>Keywords:</b>{keywords}</div>
</section>
{''.join(sections_html)}
{_floats_html(a)}
{decl_html}
<section class="sec" id="references"><h2>References</h2><ol class="refs">{refs}</ol></section>
<section class="cite" aria-label="How to cite"><h2>How to cite</h2><p class="citebox">{esc(cite_text)}</p></section>
<footer>Dragonfly · A science communication website with scientific articles of 10 to 15 pages, across 14 disciplines, in English (ORCID 0009-0007-6299-2008). Every article carries one persistent identifier, its Dragonfly code, with open PDF and LaTeX files.</footer>
</article></main>
</body></html>"""
    # Pagina padrao unica TOP 2 (Paulo 2026-12-25 09:04, previa 08:56):
    # menu superior so Home centralizado, texto Dragonfly no final,
    # PDF/LaTeX diretos e codigo para a pagina do paper. Sem apagar as
    # outras paginas. Canonical e padrao do paper intactos.
    _data = {k: v for k, v in a.items() if k not in ("republish",)}
    _data.update({"code": display_code(ids.get("code", "")), "canonical": canonical,
                  "pdf_url": pdf_url, "tex_url": tex_url,
                  "published_iso": published_iso(a), "published_long": published_long(a)})
    (d / "article.json").write_text(json.dumps(_data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (d / "index.html").write_text(minify_html(page).replace("</body>",AVISO_IA_TOP2+"</body>",1), encoding="utf-8")
    (d / "article.tex").write_text(build_tex(a, ids), encoding="utf-8")
    compile_pdf(d)
    return d

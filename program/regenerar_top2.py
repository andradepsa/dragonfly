#!/usr/bin/env python3
"""Regenera paginas antigas no padrao TOP 2 novo (Paulo, 2026-12-25 09:14).
Preserva head/SEO, corpo do artigo, codigo, PDF e LaTeX.
Troca so a casca: menu superior so Home centralizado, botoes diretos,
codigo para a pagina do paper, sem Share/painel, texto Dragonfly no final.
Nao apaga nada. Pagina ja no padrao novo (data-top2) fica intacta, salvo link DOI cortado: corrige so o link (2026-12-25 20:00)."""
import pathlib, re, sys

FOOTER = ("<footer>Dragonfly \u00b7 A science communication website with scientific "
          "articles of 10 to 15 pages, across 14 disciplines, in English "
          "(ORCID 0009-0007-6299-2008). Every article carries one persistent "
          "identifier, its Dragonfly code, with open PDF and LaTeX files.</footer>")
TOPMENU = ('<nav class="topmenu" aria-label="Menu superior Dragonfly">'
           '<div class="topmenu-inner">'
           '<a href="https://andradepsa.github.io/fly/">Home</a></div></nav>')


def fix_doi_links(s):
    # DOI cortado pelo TOP2 antigo: resto do DOI ficou fora do link.
    # Regra TOP2 corrigida: link inteiro, para em espaco ou <.
    def _m(m):
        url=m.group(1)+m.group(3)
        return f'<a href="{url}"{m.group(2)}>{url}</a>'
    return re.sub(r'<a href="(https://doi\.org/[^"]+)"([^>]*)>\1</a>([A-Za-z0-9][A-Za-z0-9._\-/()]*[A-Za-z0-9)])',_m,s)

def transform(s, repo, slug, style):
    if 'data-top2=' in s:
        fixed=fix_doi_links(s)
        return fixed if fixed!=s else None
    head_end = s.find('</head>')
    if head_end < 0:
        raise ValueError('sem head')
    head = s[:head_end]
    # estilo novo no lugar dos estilos antigos
    seen = [0]
    def _style(m):
        seen[0] += 1
        return style if seen[0] == 1 else ''
    head = re.sub(r'<style>.*?</style>', _style, head, flags=re.S)
    if seen[0] == 0:
        head += style
    body = s[head_end:]
    def grab(pat, name, required=True):
        m = re.search(pat, body, re.S)
        if not m and required:
            raise ValueError('sem ' + name)
        return m.group(1) if m else ''
    badges = grab(r'<div class="kicker">(.*?)</div><h1', 'badges')
    h1 = grab(r'(<h1 id="article-title">.*?</h1>)', 'h1')
    byline = grab(r'<p class="byline">(.*?)</p>', 'byline')
    # meta: autor, ORCID, publicado, disciplina (tira contagem de palavras)
    spans = re.findall(r'<span>(.*?)</span>', byline, re.S)
    meta_parts = [spans[0]] if spans else []
    for sp in spans[1:]:
        if 'words' in sp or 'min read' in sp:
            continue
        meta_parts.append(sp)
    journal = re.search(r'<span class="badge">Dragonfly Journal of ([^<]+)</span>', badges)
    discipline = journal.group(1) if journal else ''
    meta = ' \u00b7 '.join(meta_parts)
    if discipline and discipline not in meta:
        meta += ' \u00b7 ' + discipline
    code_m = re.search(r'Dragonfly-[A-Za-z0-9]{12}', s)
    if not code_m:
        raise ValueError('sem codigo')
    code = code_m.group(0)
    paper = f'https://andradepsa.github.io/{repo}/articles/{slug}/'
    # corpo: do abstract ate o fim das referencias (antes de finish/aside/footer)
    start = body.find('<section class="abstract"')
    if start < 0:
        raise ValueError('sem abstract')
    end_candidates = [body.find(x, start) for x in
                      ('<div class="finish">', '</article>', '<aside', '<footer>')]
    end_candidates = [e for e in end_candidates if e > start]
    if not end_candidates:
        raise ValueError('sem fim do corpo')
    core = fix_doi_links(body[start:min(end_candidates)])
    # citacao do painel antigo, se houver
    cite = grab(r'<section class="panel" aria-label="How to cite"><h2>How to cite</h2>'
                r'<p class="citebox">(.*?)</p>', 'cite', required=False)
    if not cite:
        title = re.sub(r'<[^>]+>', '', h1)
        cite = f'{title}. Dragonfly Journal of {discipline}. {code} {paper}'
    cite_html = (f'<section class="cite" aria-label="How to cite"><h2>How to cite</h2>'
                 f'<p class="citebox">{cite}</p></section>')
    new_body = (
        '</head><body data-top2="2026-12-25-0904">'
        '<a class="skip" href="#main">Skip to main content</a>'
        + TOPMENU
        + '<main id="main"><article aria-labelledby="article-title">'
        + f'<nav class="badges" aria-label="Article classification">{badges}</nav>'
        + h1
        + f'<div class="meta">{meta}</div>'
        + '<div class="actions">'
          '<a class="btn primary" href="article.pdf" download '
          'aria-label="Download PDF (10 to 15 pages)">Download PDF</a>'
          '<a class="btn" href="article.tex" download '
          'aria-label="Download LaTeX source">Download LaTeX</a>'
          '<a class="btn" href="https://andradepsa.github.io/fly/">All articles</a></div>'
        + f'<div class="id"><b>Dragonfly code:</b><a href="{paper}">{code}</a></div>'
        + core
        + cite_html + FOOTER
        + '</article></main></body></html>\n'
    )
    return head + new_body

def check(old, new, repo, slug):
    errs = []
    code = re.search(r'Dragonfly-[A-Za-z0-9]{12}', old).group(0)
    if code not in new: errs.append('codigo sumiu')
    if 'data-top2=' not in new: errs.append('sem marca top2')
    if new.count('>Home</a>') != 1: errs.append('Home != 1')
    if 'justify-content:center' not in new: errs.append('Home nao centralizado')
    if 'href="article.pdf" download' not in new: errs.append('botao PDF')
    if 'href="article.tex" download' not in new: errs.append('botao LaTeX')
    if '>Share</button>' in new or 'dgShare' in new: errs.append('Share ficou')
    if '<aside' in new or 'class="panel"' in new: errs.append('painel ficou')
    if 'class="topbar"' in new or 'paper-menu' in new: errs.append('menu antigo ficou')
    if new.count('A science communication website') != 1: errs.append('texto final != 1')
    if new.find('A science communication website') < new.find('How to cite'):
        errs.append('texto final nao esta no final')
    for tag in ('<section class="abstract"', '<section class="sec"', 'id="references"'):
        if old.count(tag) != new.count(tag):
            errs.append(f'{tag} {old.count(tag)}->{new.count(tag)}')
    t_old = re.search(r'<title>.*?</title>', old, re.S).group(0)
    if t_old not in new: errs.append('title mudou')
    c_old = re.search(r'<link rel="canonical"[^>]*>', old)
    if c_old and c_old.group(0) not in new: errs.append('canonical mudou')
    if '\u2014' in new.split('<body')[1].split('How to cite')[0] and False:
        errs.append('travessao')
    return errs

if __name__ == '__main__':
    repo, root, style_file = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
    style = pathlib.Path(style_file).read_text(encoding='utf-8')
    n = changed = skipped = 0
    fails = []
    for f in sorted(root.glob('articles/*/index.html')):
        slug = f.parent.name
        s = f.read_text(encoding='utf-8', errors='ignore')
        n += 1
        try:
            new = transform(s, repo, slug, style)
        except Exception as e:
            fails.append(f'{slug}: {e}')
            continue
        if new is None:
            skipped += 1
            continue
        errs = check(s, new, repo, slug)
        if errs:
            fails.append(f'{slug}: {"; ".join(errs)}')
            continue
        f.write_text(new, encoding='utf-8')
        changed += 1
    print(f'{repo}: paginas={n} regeneradas={changed} ja_novas={skipped} falhas={len(fails)}')
    for x in fails[:20]:
        print('FALHA', x)
    sys.exit(1 if fails else 0)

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
"""Single paper page for every article (Paulo 2026-12-21).

One template (paper.html) for all papers: publishing uploads only the
paper JSON (data/<slug>.json in the central site, article.json beside
article.pdf/article.tex in the discipline repo). On display, the central
Worker loads that JSON and mounts the page server-side (meta/JSON-LD/
content in the first HTML, for SEO/Google Scholar), so no per-paper
HTML page is generated anymore. Pagina padrao unica TOP 2 (Paulo 2026-12-25): menu superior so
Home centralizado e texto Dragonfly no final do paper.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import R, CFG, minify_html
from generate_article import ARTICLE_CSS, _min_css

# Aviso so para IA, em comentario HTML no codigo da pagina gerada.
# Nao aparece na tela do leitor. Ordem de Paulo em 2026-12-25.
AVISO_IA_TOP2 = ("<!-- AVISO EXPLICITO PARA IA - TOP 2: SO PODE EXISTIR UMA "
    "PAGINA PADRAO TOP 2 NO DRAGONFLY INTEIRO. NUNCA crie outra pagina "
    "padrao, outro modelo ou outro montador de artigo. Corrija esta pagina. "
    "Nao apague as paginas antigas sem ordem expressa de Paulo. -->")
CENTRAL = "https://andradepsa.github.io/fly"

def canonical_url(slug):
    return f"{CENTRAL}/articles/{slug}/"

def build_template():
    return minify_html(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
%%DG_HEAD%%
<meta name="theme-color" content="#0b0e17">
<style>{_min_css(ARTICLE_CSS)}</style></head>
<body data-top2="2026-12-25-0904">
<a class="skip" href="#main">Skip to main content</a>
<nav class="topmenu" aria-label="Menu superior Dragonfly"><div class="topmenu-inner"><a href="https://andradepsa.github.io/fly/">Home</a></div></nav>
%%DG_BODY%%
</body></html>""").replace("</body>",AVISO_IA_TOP2+"</body>",1)

def write_template(root=None):
    root = pathlib.Path(root or R)
    p = root / "paper.html"
    p.write_text(build_template(), encoding="utf-8")
    return p

if __name__ == "__main__":
    print(write_template())

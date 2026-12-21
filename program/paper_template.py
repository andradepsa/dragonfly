#!/usr/bin/env python3
"""Single paper page for every article (Paulo 2026-12-21).

One template (paper.html) for all papers: publishing uploads only the
paper JSON (data/<slug>.json in the central site, article.json beside
article.pdf/article.tex in the discipline repo). On display, the central
Worker loads that JSON and mounts the page server-side (meta/JSON-LD/
content in the first HTML, for SEO/Google Scholar), so no per-paper
HTML page is generated anymore. Menu starts collapsed (only the paper
shows); hovering the top edge or the Menu button brings it back.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import R, CFG, minify_html, site_nav, SITE_NAV_CSS
from generate_article import ARTICLE_CSS, _min_css

CENTRAL = "https://d-fly.pages.dev"

def canonical_url(slug):
    return f"{CENTRAL}/articles/{slug}/"

def build_template():
    return minify_html(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
%%DG_HEAD%%
<meta name="theme-color" content="#0b0e17">
<style>{_min_css(ARTICLE_CSS)+SITE_NAV_CSS}</style><noscript><style>.topbar{{position:sticky;transform:none}}#menu-zone,#menu-btn{{display:none}}</style></noscript></head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div id="progress" aria-hidden="true"></div>
<div id="menu-zone" aria-hidden="true"></div><button id="menu-btn" type="button" aria-expanded="false" aria-controls="paper-menu">Menu</button><header class="topbar" id="paper-menu"><div class="topbar-in">
<a class="brand" href="/" aria-label="Dragonfly home"><span class="fly" aria-hidden="true">🪰</span> Dragonfly</a>
<span class="crumbs"><a href="/articles/">All articles</a> › Article</span>
{site_nav("/")}
</div></header>
%%DG_BODY%%
<script defer src="/stats.js"></script>
<script>
var _t=false;addEventListener("scroll",function(){{if(_t)return;_t=true;
requestAnimationFrame(function(){{_t=false;var h=document.documentElement;
var p=h.scrollHeight>innerHeight?100*scrollY/(h.scrollHeight-innerHeight):0;
document.getElementById("progress").style.width=Math.min(100,Math.max(0,p))+"%";}});}},{{passive:true}});
var _mb=document.getElementById("menu-btn"),_mz=document.getElementById("menu-zone"),_mh=document.getElementById("paper-menu"),_pin=false;
function _menu(o){{document.body.classList.toggle("menu-open",o);_mb.setAttribute("aria-expanded",o?"true":"false");}}
_mz.addEventListener("mouseenter",function(){{_menu(true);}});
_mh.addEventListener("mouseenter",function(){{_menu(true);}});
_mh.addEventListener("mouseleave",function(){{if(!_pin)_menu(false);}});
_mb.addEventListener("click",function(){{_pin=!_pin;_menu(_pin);}});
addEventListener("keydown",function(e){{if(e.key==="Escape"){{_pin=false;_menu(false);_mb.focus();}}}});
</script>
</body></html>""")

def write_template(root=None):
    root = pathlib.Path(root or R)
    p = root / "paper.html"
    p.write_text(build_template(), encoding="utf-8")
    return p

if __name__ == "__main__":
    print(write_template())

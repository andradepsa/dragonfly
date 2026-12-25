#!/usr/bin/env python3
"""Regenera botoes/codigo nas paginas antigas (Paulo 2026-12-25 01:27).
Mesma saida do gerador corrigido: PDF/LaTeX direto article.pdf/article.tex
com download, codigo identificador para a pagina do paper na disciplina.
Nao recompila PDF/LaTeX, nao muda padrao nem codigo."""
import pathlib, re, sys
repo = sys.argv[1]  # ex dragonfly-portuguese
root = pathlib.Path(sys.argv[2])
n = changed = 0
for f in sorted(root.glob("articles/*/index.html")):
    slug = f.parent.name
    paper = f"https://andradepsa.github.io/{repo}/articles/{slug}/"
    s = f.read_text(encoding="utf-8", errors="ignore")
    orig = s
    s = re.sub(r'href="https://d-fly\.pages\.dev/download\?[^"]*file=pdf[^"]*"',
               'href="article.pdf" download', s)
    s = re.sub(r'href="https://d-fly\.pages\.dev/download\?[^"]*file=tex[^"]*"',
               'href="article.tex" download', s)
    s = re.sub(r'https://d-fly\.pages\.dev/r/Dragonfly-[A-Za-z0-9]+', paper, s)
    n += 1
    if s != orig:
        f.write_text(s, encoding="utf-8"); changed += 1
print(f"{repo}: paginas={n} corrigidas={changed}")

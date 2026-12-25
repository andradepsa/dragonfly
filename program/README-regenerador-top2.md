# Regenerador de paginas, TOP 2

Quem fez: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25 20:00.

O regenerador e parte do TOP 2, gerador de pagina do paper. Nao e TOP novo.

Programas nesta pasta program/:
- regenerar_top2.py: regenera paginas antigas no padrao TOP 2 unico. Pagina ja nova data-top2 fica intacta, salvo link DOI cortado, ai corrige so o link.
- regenerar_botoes.py: botoes PDF/LaTeX diretos, codigo para a pagina do paper e link DOI cortado corrigido.

Erro corrigido 2026-12-25 20:00: os dois preservavam link DOI cortado pelo TOP 2 antigo, ex https://doi.org/10.1089/g com lr2.2018.2216 fora do link. Agora fix_doi_links junta o resto ao link, regra do TOP 2 corrigido, link inteiro para em espaco ou <. JSON, LaTeX, PDF, codigo e padrao intactos.

Teste local paper Game gacha-pity-systems: 3 DOI inteiros, 10.1371/journal.pone.0206767, 10.1089/glr2.2018.2216, 10.1089/glr2.2018.2243.

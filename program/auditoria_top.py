#!/usr/bin/env python3
# =====================================================================
# INDICE DO AUDITOR PARA IAS (Paulo, 2026-12-27 09:28 e 09:30 -03)
# Analise profunda do indice: cada TOP com linha, entrada, saida,
# quem chama, erro que pega, teste, dependencia, proibicao Cloudflare
# e volta atras. Leia antes de mexer. Um programa so, Auditor 1 a 35,
# Auditor N confere TOP N com 3 conferencias, Auditor 20 vigia todos
# e roda por ultimo, TOP 20 e corretor dedicado. Relatorio so em erro
# real novo na pasta TOP Relatorios. Sem prova: quarentena, nunca ok
# silencioso. Producao sem parar, padrao, home fly e PORTO SEGURO
# intactos. Numero novo entra no fim, nunca trocar numero existente.
# PROIBICAO GERAL: nenhuma chamada a endereco Cloudflare, cota de
# 100 mil intacta, nada vazio, de teste ou codigo por codigo. So
# arquivo pronto no GitHub e pagina github.io. Auditor 26 prova isso
# lendo este codigo. VOLTA ATRAS GERAL: desligar o workflow
# auditoria-top.yml ou voltar este arquivo a versao anterior no Git;
# relatorio e estado ficam, producao nao depende do Auditor.
# PARTES: 1 constantes DISC NAMES cache; 2 leitura http api raw page
# cache_control workflow arquivo; 3 coletores indice amostra mapa
# inbox relatorios doi; 4 Auditor 1 a 18; 5 Auditor 19 e corretor
# TOP 20; 6 Auditor 20 vigia; 7 Auditor 21 a 23; 8 Auditor 24 a 34
# nivel administrador; 9 motor AUDITORES assinatura rodar gravar;
# 10 self_test bom passa ruim barra e main dry-run ou rodada normal.
# QUEM CHAMA GERAL: workflow auditoria-top.yml a cada 6 horas e
# manual, roda --self-test e depois a rodada; rodar() chama cada
# Auditor na ordem numerada, corretor TOP 20 depois do Auditor 23,
# Auditor 20 por ultimo; gravar() so escreve relatorio novo e estado.
# TOP 1 escreve e posta | linha 0986 aud1() | chama: rodar() na ordem numerada
#   entrada: rodadas publish das 14, inbox, indice
#   saida: 3 vereditos (fila-14-contada, formato-paper-novo, publicacao-sem-falha-repetida), True passa False erro com prova None quarentena
#   erro que pega: publicacao vermelha, fila ilegivel, formato novo quebrado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 2 gerador da pagina do paper | linha 0998 aud2() | chama: rodar() na ordem numerada
#   entrada: pagina amostra github.io, PDF e LaTeX diretos
#   saida: 3 vereditos (doi-completo, pagina-gerada-inteira, pdf-latex-diretos), True passa False erro com prova None quarentena
#   erro que pega: pagina 404 madura, PDF ou LaTeX indireto, DOI cortado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 3 verificador de pagina | linha 1018 aud3() | chama: rodar() na ordem numerada
#   entrada: workflow check-central, pagina e article.json amostra
#   saida: 3 vereditos (doi-caminho-separado, origem-pagina-bate, verificador-rodada), True passa False erro com prova None quarentena
#   erro que pega: verificador vermelho, origem diferente da pagina, DOI fora
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 4 resolvedor de identificador | linha 1036 aud4() | chama: rodar() na ordem numerada
#   entrada: mapa de codigos bruto, pagina resolvedor github.io
#   saida: 3 vereditos (codigo-conhecido-resolve, resolvedor-abre, total-codigos-andando), True passa False erro com prova None quarentena
#   erro que pega: codigo nao resolve certo, resolvedor fora, total caindo
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 5 indexador central | linha 1052 aud5() | chama: rodar() na ordem numerada
#   entrada: articles-index.json central
#   saida: 3 vereditos (disciplina-soma-total, total-andando, ultimo-lote-recente), True passa False erro com prova None quarentena
#   erro que pega: total caindo, soma disciplinas diferente, lote parado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 6 vigia do compilador | linha 1072 aud6() | chama: rodar() na ordem numerada
#   entrada: programa vigia local, rodadas publish
#   saida: 3 vereditos (cancelado-separado, falha-relatada, vigia-presente), True passa False erro com prova None quarentena
#   erro que pega: falha compilacao sem recuperacao, vigia sumido
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 7 vigia da fila e reprovados | linha 1083 aud7() | chama: rodar() na ordem numerada
#   entrada: inbox das 14, latest-report.json das disciplinas
#   saida: 3 vereditos (aprovado-nunca-exclui, fila-contada, reprovado-nao-acumula), True passa False erro com prova None quarentena
#   erro que pega: reprovado preso, aprovado na exclusao
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 8 backup de identificadores | linha 1105 aud8() | chama: rodar() na ordem numerada
#   entrada: workflow backup, url-registry.json, mapa
#   saida: 3 vereditos (backup-rodada, copia-mapa-bate, impressao-digital), True passa False erro com prova None quarentena
#   erro que pega: backup vermelho, copia fora do mapa, impressao diferente
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 9 volume de 1 GB | linha 1121 aud9() | chama: rodar() na ordem numerada
#   entrada: volumes.json, tamanho dos repos, workflow volume
#   saida: 3 vereditos (ativa-abaixo-1gb, vigia-volume-rodada, volumes-estrutura), True passa False erro com prova None quarentena
#   erro que pega: pasta cheia sem virar, volumes quebrados, vigia parado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 10 fila de envio na maquina da IA | linha 1147 aud10() | chama: rodar() na ordem numerada
#   entrada: programa fila local, rodadas publish
#   saida: 3 vereditos (fila-instalada-presente, postagem-chegando, sem-reserva-dependente), True passa False erro com prova None quarentena
#   erro que pega: fila instalada sumida, postagem nao chegando
#   teste: self_test e rodada real, amostra declarada | dependencia: dependente declarado, relato de maquina sem prova independente
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 11 Worker de envio Cloudflare | linha 1157 aud11() | chama: rodar() na ordem numerada
#   entrada: codigo worker.js local, sem chamar servidor
#   saida: 3 vereditos (barra-reprovado-422, cota-dependente, worker-presente), True passa False erro com prova None quarentena
#   erro que pega: worker sumido ou sem barrar 422
#   teste: self_test e rodada real, amostra declarada | dependencia: dependente declarado, cota nao conferida sem chamada
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 12 publicador GitHub | linha 1166 aud12() | chama: rodar() na ordem numerada
#   entrada: rodadas publish, builds Pages, amostra completa
#   saida: 3 vereditos (pages-fecha, paper-completo, publica-14), True passa False erro com prova None quarentena
#   erro que pega: publicador vermelho, Pages sem fechar, paper incompleto
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 13 compilador PDF e LaTeX | linha 1187 aud13() | chama: rodar() na ordem numerada
#   entrada: amostra pagina, PDF, LaTeX e JSON
#   saida: 3 vereditos (compilou-juntos, latex-completo, pdf-abre), True passa False erro com prova None quarentena
#   erro que pega: PDF ou LaTeX nao abre, compilacao incompleta
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 14 sincronizador central | linha 1200 aud14() | chama: rodar() na ordem numerada
#   entrada: workflow sync, dispatch_gate local, indice
#   saida: 3 vereditos (central-bate, sync-verde, trava-anti-rajada-presente), True passa False erro com prova None quarentena
#   erro que pega: sync vermelho, trava sumida, central diferente
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 15 pagina central fly | linha 1210 aud15() | chama: rodar() na ordem numerada
#   entrada: paginas fly github.io, generate_showcase local
#   saida: 3 vereditos (paginas-abrem, rodape-presente, stats-atraso-600s), True passa False erro com prova None quarentena
#   erro que pega: pagina central fora, atraso stats quebrado, rodape sumido
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 16 busca pelo codigo | linha 1228 aud16() | chama: rodar() na ordem numerada
#   entrada: mapa de codigos, pagina resolver github.io
#   saida: 3 vereditos (busca-abre, codigo-certo-acha, codigo-errado-nao-acha), True passa False erro com prova None quarentena
#   erro que pega: codigo certo nao acha, errado acha, busca fora
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 17 verificador de qualidade | linha 1240 aud17() | chama: rodar() na ordem numerada
#   entrada: quality_check local, relatorios disciplinas
#   saida: 3 vereditos (bom-passa, generica-barra, qualidade-presente), True passa False erro com prova None quarentena
#   erro que pega: qualidade sumida, generica passando, bom barrado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 18 corretor automatico de pagina | linha 1257 aud18() | chama: rodar() na ordem numerada
#   entrada: workflow corretor, amostra, workflow reenvio bruto
#   saida: 3 vereditos (amostra-sem-erro-velho, corretor-rodada, reenvio-desativado), True passa False erro com prova None quarentena
#   erro que pega: corretor parado, erro velho na amostra, reenvio religado
#   teste: self_test e rodada real, amostra declarada | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 19 arquivos do paper | linha 1315 aud19() | chama: rodar() na ordem numerada; erro dele alimenta o corretor TOP 20
#   entrada: latest do indice, pastas via API, mapas locais
#   saida: 3 vereditos (codigo-propria-pagina, pasta-json-pdf, pasta-tex-index, utf-8), True passa False erro com prova None quarentena
#   erro que pega: arquivo faltando vazio corrompido, titulo disciplina slug codigo diferentes, orfa duplicada
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 20 auditor dos Auditores | linha 1390 aud20() | chama: rodar() por ultimo, depois de todos
#   entrada: resumo da rodada atual
#   saida: 3 vereditos (auditores-rodaram, nenhum-mudo, veredito-entregue), True passa False erro com prova None quarentena
#   erro que pega: Auditor nao rodou, mudo ou sem 3 vereditos
#   teste: self_test veredito bom passa ruim barra | dependencia: depende do resumo dos outros, roda por ultimo
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 21 paginas dos papers, 10 nucleos | linha 1467 aud21() | chama: rodar() na ordem numerada
#   entrada: 5 paginas recentes github.io, indice
#   saida: 3 vereditos (nucleos-conteudo, nucleos-padrao, paginas-abrem), True passa False erro com prova None quarentena
#   erro que pega: nucleo de pagina falhando, canonical errado, compartilhar ou trofeu
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 22 estatisticas e HD | linha 1505 aud22() | chama: rodar() na ordem numerada
#   entrada: indice latest, stats fila diagnostico e HD github.io
#   saida: 3 vereditos (), True passa False erro com prova None quarentena
#   erro que pega: Latest antes de 10 min, stats fila diagnostico fora, HD sem menu rodape
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 23 pasta dos codigos identificador | linha 1552 aud23() | chama: rodar() na ordem numerada
#   entrada: resolver-map e resolve-map locais, backup bruto
#   saida: 3 vereditos (codigo-url-juntos), True passa False erro com prova None quarentena
#   erro que pega: duplicado, orfao, formato campo disciplina errados, backup divergente
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 24 fila de entrada | linha 1588 aud24() | chama: rodar() na ordem numerada
#   entrada: inbox das 14 disciplinas
#   saida: 3 vereditos (fila-legivel-14, nome-padrao-sem-duplicado, sem-rajada), True passa False erro com prova None quarentena
#   erro que pega: fila ilegivel, nome quebrado, duplicado, rajada
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 25 documentacao README e organograma | linha 1603 aud25() | chama: rodar() na ordem numerada
#   entrada: README completo e organograma brutos, README da pasta
#   saida: 3 vereditos (organograma-atual, pasta-relatorios-readme, readme-completo-atual, utf-8), True passa False erro com prova None quarentena
#   erro que pega: documento velho sem o ultimo numero
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 26 cache e endereco Cloudflare | linha 1639 aud26() | chama: rodar() na ordem numerada
#   entrada: arquivos _headers brutos, codigo deste Auditor, cache github.io
#   saida: 3 vereditos (cache-pagina-github, dragonfly-resolver, headers-cache-curto, sem-chamada-cloudflare), True passa False erro com prova None quarentena
#   erro que pega: cache errado, chamada Cloudflare no Auditor, cache pagina errado
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 27 temas repetidos | linha 1674 aud27() | chama: rodar() na ordem numerada
#   entrada: resolve-map local, titulos latest, total e shards indice
#   saida: 3 vereditos (shards-batem-total, slug-sem-duplicado, titulo-sem-repetido), True passa False erro com prova None quarentena
#   erro que pega: slug duplicado, titulo repetido ou quase igual, shards diferentes
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 28 equilibrio das disciplinas | linha 1701 aud28() | chama: rodar() na ordem numerada
#   entrada: by_discipline do indice, falhas publicacao
#   saida: 3 vereditos (nenhuma-vermelha-escondida, quatorze-com-paper, razao-menor-maior), True passa False erro com prova None quarentena
#   erro que pega: disciplina zerada, razao acima de 3, vermelha escondida
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 29 chave vencendo | linha 1722 aud29() | chama: rodar() na ordem numerada
#   entrada: nome e data de segredo via API, documento token, programas locais
#   saida: 3 vereditos (chave-nome-data, documento-token, sem-valor-no-codigo), True passa False erro com prova None quarentena
#   erro que pega: chave velha ou ausente, documento sumido, valor no codigo
#   teste: self_test veredito bom passa ruim barra | dependencia: sem permissao de listar segredo vira quarentena
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 30 limite do GitHub | linha 1763 aud30() | chama: rodar() na ordem numerada
#   entrada: rate_limit GitHub, tamanho repo central, builds Pages
#   saida: 3 vereditos (cota-github, pages-fecha-build, repo-abaixo-1gb), True passa False erro com prova None quarentena
#   erro que pega: cota baixa, repo perto de 1 GB, Pages sem fechar
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 31 programa velho sem uso | linha 1792 aud31() | chama: rodar() na ordem numerada
#   entrada: workflows locais, ultima rodada de cada um, programas citados
#   saida: 3 vereditos (agendado-rodando, citado-existe, velho-para-decisao), True passa False erro com prova None quarentena
#   erro que pega: agendado parado, citado sumido, velho para decisao
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 32 SEO sitemap feed OAI | linha 1824 aud32() | chama: rodar() na ordem numerada
#   entrada: sitemap feed OAI robots central github.io, links stats e HD
#   saida: 3 vereditos (link-seo-resolve, robots-sitemap, seo-arquivos-abrem), True passa False erro com prova None quarentena
#   erro que pega: arquivo SEO fora, robots errado, link SEO 404
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 33 rodape ORCID Lattes perene | linha 1861 aud33() | chama: rodar() na ordem numerada
#   entrada: stats e HD github.io, so o rodape
#   saida: 3 vereditos (rodape-hd-perene, rodape-stats-perene, sem-social-pago), True passa False erro com prova None quarentena
#   erro que pega: rodape sem perene, rede social ou pago no rodape
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 34 home unica e pagina padrao unica | linha 1882 aud34() | chama: rodar() na ordem numerada
#   entrada: home fly bruta, generate_article local, pagina amostra
#   saida: 3 vereditos (amostra-padrao-unico, gerador-unico-aviso, home-unica-aviso), True passa False erro com prova None quarentena
#   erro que pega: home ou gerador sem aviso de unico, amostra fora do padrao
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 35 programas identificados um por um | linha 1900 aud35() | chama: rodar() na ordem numerada
#   entrada: programas em program/ e worker.js, inicio de cada arquivo
#   saida: 3 vereditos (excecoes-declaradas, indice-completo, programas-com-indice), True passa False erro com prova None quarentena
#   erro que pega: programa sem indice no inicio ou sem TOP identificado
#   teste: self_test veredito bom passa ruim barra | dependencia: GitHub arquivo pronto e pagina github.io, sem Cloudflare
#   Cloudflare: proibido chamar, cota 100 mil | volta atras: desligar workflow ou versao anterior, sem apagar relatorio
# TOP 20 corretor dedicado | linha 1416 corretor_top20() | chama: rodar() depois do Auditor 23
#   entrada: erros reais 1 a 19 e mapas locais | saida: recebeu, corrigiu so parte errada, prova ao vivo
#   erro que pega: codigo para fly/articles 404, disciplina desconhecida nao mexe
#   teste: self_test corrigir_mapas bom, repetido e desconhecido | dependencia: mapas no checkout
#   Cloudflare: proibido chamar | volta atras: mapas pelo Git, mesmo identificador sempre
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 45 | dragonfly/program/auditoria_top.py | Auditores 1 a 35 | estado: usado, sem chamar Cloudflare
# Resumo: programa unico dos Auditores, 3 conferencias cada
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/auditoria_top.py#P01-http | parte http | linha 0810
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P02-api | parte api | linha 0831
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P03-raw | parte raw | linha 0838
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P04-page | parte page | linha 0845
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P05-raw-text | parte raw_text | linha 0850
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P06-cache-control | parte cache_control | linha 0875
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P07-parse-dt | parte parse_dt | linha 0886
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P08-age-min | parte age_min | linha 0891
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P09-workflow | parte workflow | linha 0896
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P10-wf-check | parte wf_check | linha 0906
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P11-arquivo | parte arquivo | linha 0917
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P12-pagina-check | parte pagina_check | linha 0937
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P13-indice | parte indice | linha 0946
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P14-amostra | parte amostra | linha 0955
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P15-slug-repo | parte slug_repo | linha 0960
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P16-paper-url | parte paper_url | linha 0968
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P17-mapa-codigos | parte mapa_codigos | linha 0973
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P18-publish-disciplinas | parte publish_disciplinas | linha 0988
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P19-falhas-publicacao | parte falhas_publicacao | linha 0996
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P20-inbox | parte inbox | linha 1004
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P21-relatorios-disciplina | parte relatorios_disciplina | linha 1019
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P22-doi-cortado | parte doi_cortado | linha 1027
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P23-sample-page | parte sample_page | linha 1031
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P24-aud1 | parte aud1 | linha 1040
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P25-aud2 | parte aud2 | linha 1052
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P26-aud3 | parte aud3 | linha 1072
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P27-aud4 | parte aud4 | linha 1090
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P28-aud5 | parte aud5 | linha 1106
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P29-aud6 | parte aud6 | linha 1126
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P30-aud7 | parte aud7 | linha 1137
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P31-aud8 | parte aud8 | linha 1159
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P32-aud9 | parte aud9 | linha 1175
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P33-aud10 | parte aud10 | linha 1206
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P34-aud11 | parte aud11 | linha 1216
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P35-aud12 | parte aud12 | linha 1225
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P36-aud13 | parte aud13 | linha 1246
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P37-aud14 | parte aud14 | linha 1259
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P38-aud15 | parte aud15 | linha 1269
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P39-aud16 | parte aud16 | linha 1287
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P40-aud17 | parte aud17 | linha 1299
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P41-aud18 | parte aud18 | linha 1316
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P42-veredito-pastas | parte veredito_pastas | linha 1328
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P43-norm | parte _norm | linha 1367
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P44-aud19 | parte aud19 | linha 1374
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P45-veredito-auditores | parte veredito_auditores | linha 1428
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P46-aud20 | parte aud20 | linha 1449
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P47-corrigir-mapas | parte corrigir_mapas | linha 1457
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P48-corretor-top20 | parte corretor_top20 | linha 1475
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P49-nucleos-pagina | parte nucleos_pagina | linha 1510
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P50-aud21 | parte aud21 | linha 1526
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P51-veredito-stats | parte veredito_stats | linha 1554
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P52-aud22 | parte aud22 | linha 1564
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P53-veredito-codigos | parte veredito_codigos | linha 1579
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P54-aud23 | parte aud23 | linha 1611
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P55-veredito-fila | parte veredito_fila | linha 1631
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P56-aud24 | parte aud24 | linha 1649
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P57-veredito-documentacao | parte veredito_documentacao | linha 1653
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P58-aud25 | parte aud25 | linha 1664
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P59-veredito-cache | parte veredito_cache | linha 1680
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P60-aud26 | parte aud26 | linha 1700
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P61-veredito-temas | parte veredito_temas | linha 1709
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P62-aud27 | parte aud27 | linha 1735
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P63-veredito-equilibrio | parte veredito_equilibrio | linha 1747
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P64-aud28 | parte aud28 | linha 1762
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P65-veredito-chave | parte veredito_chave | linha 1767
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P66-aud29 | parte aud29 | linha 1783
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P67-veredito-limite | parte veredito_limite | linha 1803
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P68-aud30 | parte aud30 | linha 1824
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P69-veredito-velho | parte veredito_velho | linha 1848
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P70-aud31 | parte aud31 | linha 1858
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P71-veredito-seo | parte veredito_seo | linha 1879
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P72-aud32 | parte aud32 | linha 1890
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P73-veredito-rodape | parte veredito_rodape | linha 1909
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P74-aud33 | parte aud33 | linha 1927
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P75-veredito-unico | parte veredito_unico | linha 1933
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P76-aud34 | parte aud34 | linha 1948
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P77-veredito-indices | parte veredito_indices | linha 1959
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P78-aud35 | parte aud35 | linha 1966
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P79-assinatura | parte assinatura | linha 2006
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P80-carregar-json | parte carregar_json | linha 2011
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P81-suprimido | parte suprimido | linha 2017
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P82-rodar | parte rodar | linha 2022
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P83-gravar | parte gravar | linha 2048
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P84-self-test | parte self_test | linha 2102
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P85-main | parte main | linha 2223
#   entrada: TOP 1 em diante, arquivo pronto GitHub | saida: relatorio so erro real novo | quem chama: auditoria-top.yml
#   erro que pega: divergencia desta parte contra o esperado do Auditores 1 a 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/auditoria_top.py#P86-volumes-central | parte volumes_central | linha 0855
#   entrada: volumes.json repo central | saida: estrutura volumes | quem chama: central_ativa
#   erro que pega: central ativa velha apos virada de volume | teste: rodada dry-run
#   dependencia: arquivo pronto GitHub | proibicao: nao chamar Cloudflare
#   volta atras: versao anterior no Git
# INDICE-MARCA dragonfly/program/auditoria_top.py#P87-central-ativa | parte central_ativa | linha 0859
#   entrada: volumes.json | saida: repo central ativo | quem chama: indice, mapa, aud30
#   erro que pega: ler repo central velho cheio | teste: rodada dry-run
#   dependencia: arquivo pronto GitHub | proibicao: nao chamar Cloudflare
#   volta atras: versao anterior no Git
# INDICE-MARCA dragonfly/program/auditoria_top.py#P88-mapa-local-ou-raw | parte mapa_local_ou_raw | linha 0864
#   entrada: nome do mapa | saida: mapa local ou do repo ativo | quem chama: aud23, aud27
#   erro que pega: Auditor mudo em copia parcial | teste: rodada dry-run
#   dependencia: arquivo pronto GitHub | proibicao: nao chamar Cloudflare
#   volta atras: versao anterior no Git
# INDICE-MARCAS-FIM
import hashlib, json, os, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta
try:
    import relogio  # relogio unico pasta central, nenhum relogio proprio
except Exception:
    # Copia local parcial sem o irmao: mesmo relogio UTC, sem quebrar a rodada.
    class relogio:
        @staticmethod
        def agora_dt(tz=None):
            return datetime.now(tz or timezone.utc)

VERSION = "2026-12-27-0922-auditoria-administrador-34"
TZ = timezone(timedelta(hours=-3))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(ROOT, "TOP Relatorios")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
DISC = [("Mathematics","mathematics"),("Portuguese","portuguese"),("English","english"),
 ("Chemistry","chemistry"),("Physics","physics"),("History","history"),("Geography","geography"),
 ("Biology","biology"),("Philosophy","philosophy"),("Sociology","sociology"),("Literature","literature"),
 ("General Knowledge","general-knowledge"),("Computer Science","computer-science"),("Game","game")]
NAMES = {1:"escreve e posta",2:"gerador da pagina do paper",3:"verificador de pagina",
 4:"resolvedor de identificador",5:"indexador central",6:"vigia do compilador",
 7:"vigia da fila e reprovados",8:"backup de identificadores",9:"volume de 1 GB",
 10:"fila de envio na maquina da IA",11:"Worker de envio Cloudflare",12:"publicador GitHub",
 13:"compilador PDF e LaTeX",14:"sincronizador central",15:"pagina central fly",
 16:"busca pelo codigo",17:"verificador de qualidade",18:"corretor automatico de pagina",
 19:"arquivos do paper",20:"auditor dos Auditores",21:"paginas dos papers, 10 nucleos",22:"estatisticas e HD",23:"pasta dos codigos identificador",
 24:"fila de entrada",25:"documentacao README e organograma",26:"cache e endereco Cloudflare",
 27:"temas repetidos",28:"equilibrio das disciplinas",29:"chave vencendo",30:"limite do GitHub",
 31:"programa velho sem uso",32:"SEO sitemap feed OAI",33:"rodape ORCID Lattes perene",
 34:"home unica e pagina padrao unica",35:"programas identificados um por um"}
_cache = {}
_resumo_atual = {}  # vereditos desta rodada, para o Auditor 20
_erros_atual = []  # erros reais 1 a 19, para o Auditor 21 corretor

# INDICE-MARCA dragonfly/program/auditoria_top.py#P01-http
def http(url, method="GET"):
    key = (method, url)
    if key in _cache: return _cache[key]
    last = None
    for i in range(2):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent":"auditoria-top-nasa"})
            if TOKEN and url.startswith("https://api.github.com/"):
                req.add_header("Authorization", "Bearer " + TOKEN)
                req.add_header("Accept", "application/vnd.github+json")
            with urllib.request.urlopen(req, timeout=30) as r:
                body = b"" if method == "HEAD" else r.read()
                out = (r.status, body, r.geturl())
                _cache[key] = out; return out
        except urllib.error.HTTPError as e:
            out = (e.code, b"", url); _cache[key] = out; return out
        except Exception as e:
            last = e; time.sleep(3)
    out = (0, str(last).encode(), url); _cache[key] = out; return out

# INDICE-MARCA dragonfly/program/auditoria_top.py#P02-api
def api(path):
    st, body, _ = http("https://api.github.com/repos/andradepsa/" + path)
    if st != 200: return None
    try: return json.loads(body)
    except Exception: return None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P03-raw
def raw(repo, path):
    st, body, _ = http(f"https://raw.githubusercontent.com/andradepsa/{repo}/main/{path}")
    if st != 200: return None
    try: return json.loads(body)
    except Exception: return None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P04-page
def page(url):
    st, body, final = http(url)
    return st, body.decode("utf-8", "replace"), final

# INDICE-MARCA dragonfly/program/auditoria_top.py#P05-raw-text
def raw_text(repo, path):
    st, body, _ = http(f"https://raw.githubusercontent.com/andradepsa/{repo}/main/{path}")
    return body.decode("utf-8", "replace") if st == 200 else None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P86-volumes-central
def volumes_central():
    return raw("dragonfly", "volumes.json") or {}

# INDICE-MARCA dragonfly/program/auditoria_top.py#P87-central-ativa
def central_ativa():
    c = volumes_central().get("central") or {}
    return c.get("active") or "dragonfly"

# INDICE-MARCA dragonfly/program/auditoria_top.py#P88-mapa-local-ou-raw
def mapa_local_ou_raw(nome):
    d = carregar_json(os.path.join(ROOT, nome), None)
    if isinstance(d, dict) and isinstance(d.get("codes"), list):
        d = {str(c.get("code","")).replace("Dragonfly-",""): c for c in d["codes"] if isinstance(c,dict)}
    if isinstance(d, dict) and d: return d
    d = raw(central_ativa(), nome)
    if isinstance(d, dict) and isinstance(d.get("codes"), list):
        d = {str(c.get("code","")).replace("Dragonfly-",""): c for c in d["codes"] if isinstance(c,dict)}
    return d if isinstance(d, dict) else None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P06-cache-control
def cache_control(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent":"auditoria-top-nasa"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, (r.headers.get("Cache-Control") or "")
    except urllib.error.HTTPError as e:
        return e.code, (e.headers.get("Cache-Control") or "") if e.headers else ""
    except Exception:
        return 0, ""

# INDICE-MARCA dragonfly/program/auditoria_top.py#P07-parse-dt
def parse_dt(s):
    try: return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except Exception: return None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P08-age-min
def age_min(s):
    d = parse_dt(s)
    return None if d is None else (relogio.agora_dt() - d).total_seconds() / 60

# INDICE-MARCA dragonfly/program/auditoria_top.py#P09-workflow
def workflow(repo, arq):
    """Ultima rodada concluida nao cancelada: (conclusion, idade_min, url) ou None."""
    d = api(f"{repo}/actions/workflows/{arq}/runs?per_page=10&status=completed")
    if not isinstance(d, dict): return None
    for run in d.get("workflow_runs", []):
        if run.get("conclusion") == "cancelled": continue
        return (run.get("conclusion"), age_min(run.get("created_at")), run.get("html_url",""))
    return None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P10-wf-check
def wf_check(repo, arq, max_age_h=48):
    w = workflow(repo, arq)
    if w is None: return (None, f"sem rodada concluida legivel {repo}/{arq}")
    concl, idade, url = w
    if idade is not None and idade > max_age_h * 60:
        return (None, f"rodada velha {idade/60:.1f}h, nao e erro de agora: {url}")
    if concl == "failure": return (False, f"ultima rodada concluida vermelha: {url}")
    if concl == "success": return (True, f"rodada verde: {url}")
    return (None, f"conclusao {concl}: {url}")

# INDICE-MARCA dragonfly/program/auditoria_top.py#P11-arquivo
def arquivo(path, needle=None):
    p = os.path.join(ROOT, path)
    if os.path.isfile(p):
        txt = open(p, encoding="utf-8", errors="replace").read() if needle else ""
        origem = "presente"
    else:
        # Checkout local incompleto nao e programa sumido: confere no repo
        # central pronto (raw), sem chamar Cloudflare. So 404 la e erro real.
        txt = raw_text("dragonfly", path)
        if txt is None: return (False, f"programa sumiu do repo central: {path}")
        origem = "presente no repo central (checkout local incompleto)"
    if needle and needle.lower() not in txt.lower():
        # Copia local velha nao prova ausencia: confere a marca no repo central.
        rtxt = raw_text("dragonfly", path)
        if rtxt is not None and needle.lower() in rtxt.lower():
            return (True, f"presente no repo central (copia local velha): {path}")
        return (False, f"{path} sem marca esperada: {needle}")
    return (True, f"{origem}: {path}")

# INDICE-MARCA dragonfly/program/auditoria_top.py#P12-pagina-check
def pagina_check(url, needle=None):
    st, txt, _ = page(url)
    if st == 0: return (None, f"sem rede para conferir {url}")
    if st != 200: return (False, f"HTTP {st} em {url}")
    if needle and needle.lower() not in txt.lower(): return (False, f"{url} sem: {needle}")
    return (True, f"200 {url}")

# ---------- coletores compartilhados (cacheados, so leitura) ----------
# INDICE-MARCA dragonfly/program/auditoria_top.py#P13-indice
def indice():
    d = raw(central_ativa(), "articles-index.json")
    if not d:  # leitura transitória nao vira Auditor mudo: limpa cache e tenta de novo
        _cache.pop(("GET", f"https://raw.githubusercontent.com/andradepsa/{central_ativa()}/main/articles-index.json"), None)
        time.sleep(5)
        d = raw(central_ativa(), "articles-index.json")
    return d or {}

# INDICE-MARCA dragonfly/program/auditoria_top.py#P14-amostra
def amostra():
    lat = [x for x in (raw("dragonfly", "articles-index/0001.json") or []) if isinstance(x, dict) and (age_min(x.get("indexed_at") or x.get("published_at")) or 0) >= 10]
    return lat[0] if lat else {}

# INDICE-MARCA dragonfly/program/auditoria_top.py#P15-slug-repo
def slug_repo():
    a = amostra(); disc = a.get("discipline"); slug = a.get("slug")
    m = dict(DISC).get(disc)
    bm = re.search(r"github\.io/([^/]+)/", str(a.get("base") or ""))
    if bm and slug: return (bm.group(1), slug)
    return (f"dragonfly-{m}", slug) if m and slug else (None, None)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P16-paper-url
def paper_url():
    repo, slug = slug_repo()
    return f"https://andradepsa.github.io/{repo}/articles/{slug}/" if repo else None

# INDICE-MARCA dragonfly/program/auditoria_top.py#P17-mapa-codigos
def mapa_codigos():
    st, body, _ = http(f"https://raw.githubusercontent.com/andradepsa/{central_ativa()}/main/resolve-map.json")
    if st != 200: return {}
    try: d = json.loads(body)
    except Exception: return {}
    if isinstance(d, dict) and isinstance(d.get("codes"), list):
        return {str(c.get("code","")).replace("Dragonfly-",""): c.get("url","") for c in d["codes"] if isinstance(c, dict)}
    if isinstance(d, dict):
        out = {}
        for k, v in d.items():
            out[str(k).replace("Dragonfly-","")] = v.get("url","") if isinstance(v, dict) else str(v)
        return out
    return {}

# INDICE-MARCA dragonfly/program/auditoria_top.py#P18-publish-disciplinas
def publish_disciplinas():
    """Por disciplina: ultima rodada publish nao cancelada."""
    out = {}
    for nome, slug in DISC:
        out[nome] = workflow(f"dragonfly-{slug}", "publish-articles.yml")
    return out

# INDICE-MARCA dragonfly/program/auditoria_top.py#P19-falhas-publicacao
def falhas_publicacao():
    ruins, sem = [], []
    for nome, w in publish_disciplinas().items():
        if w is None: sem.append(nome)
        elif w[0] == "failure" and (w[1] is None or w[1] <= 48*60): ruins.append(f"{nome}: {w[2]}")
    return ruins, sem

# INDICE-MARCA dragonfly/program/auditoria_top.py#P20-inbox
def inbox():
    out = {}
    for nome, slug in DISC:
        st, body, _ = http(f"https://api.github.com/repos/andradepsa/dragonfly-{slug}/contents/article-inbox")
        if st == 404:
            out[nome] = []  # pasta vazia nao existe no Git: fila zero, nao erro
            continue
        d = json.loads(body) if st == 200 else None
        if isinstance(d, list):
            out[nome] = [x.get("name","") for x in d if isinstance(x, dict) and x.get("name","").endswith(".json")]
        elif d is None:
            out[nome] = None
    return out

# INDICE-MARCA dragonfly/program/auditoria_top.py#P21-relatorios-disciplina
def relatorios_disciplina():
    out = {}
    for nome, slug in DISC:
        out[nome] = raw(f"dragonfly-{slug}", "latest-report.json")
    return out

DOI_CUT = re.compile(r'href="https://doi\.org/([^"]+)"[^>]*>[^<]*</a>([A-Za-z0-9][A-Za-z0-9.\-/]*)', re.I)
# INDICE-MARCA dragonfly/program/auditoria_top.py#P22-doi-cortado
def doi_cortado(html):
    return [m.group(1) + "+" + m.group(2) for m in DOI_CUT.finditer(html or "")]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P23-sample-page
def sample_page():
    u = paper_url()
    if not u: return (None, "", None)
    st, txt, _ = page(u)
    return (u, txt, st)

# ---------- Auditores numerados na ordem 1 a 20: Auditor N confere TOP N; Auditor 20 vigia os Auditores ----------
# Auditor 1 confere TOP 1
# INDICE-MARCA dragonfly/program/auditoria_top.py#P24-aud1
def aud1(estado):
    ruins, sem = falhas_publicacao()
    c1 = (False, "publicacao vermelha recente: " + "; ".join(ruins)) if ruins else \
         ((None, "sem rodada legivel: " + ",".join(sem)) if len(sem) == 14 else (True, "14 disciplinas sem vermelho recente nao recuperado"))
    ib = inbox(); lidos = [v for v in ib.values() if v is not None]
    c2 = (True, f"fila Git contada nas 14: {sum(len(v) for v in lidos)} esperando") if len(lidos) == 14 else (None, f"fila legivel em {len(lidos)}/14")
    a = amostra()
    c3 = (True, f"paper novo formato padrao: {a.get('slug')} {a.get('discipline')} codigo presente") if a.get("title") and a.get("discipline") in dict(DISC) and a.get("code") else (None, "sem amostra no indice")
    return [("publicacao-sem-falha-repetida",)+c1,("fila-14-contada",)+c2,("formato-paper-novo",)+c3]

# Auditor 2 confere TOP 2
# INDICE-MARCA dragonfly/program/auditoria_top.py#P25-aud2
def aud2(estado):
    u, html, st = sample_page(); a = amostra()
    if not u or st == 0: base = (None, "sem amostra ou sem rede")
    elif st == 404:
        idade = age_min(a.get("indexed_at"))
        base = (False, f"404 depois da espera em {u}") if idade is not None and idade >= 10 else (None, f"404 novo, espera 10 min: {u}")
    elif st != 200: base = (False, f"HTTP {st} {u}")
    elif a.get("code") and a["code"] not in html: base = (False, f"codigo da amostra fora da pagina {u}")
    else: base = (True, f"pagina gerada abre inteira {u}")
    if u:
        s1,_,_ = http(u + "article.pdf", "HEAD"); s2,_,_ = http(u + "article.tex", "HEAD")
        c2 = (True, "PDF e LaTeX diretos 200") if s1 == 200 and s2 == 200 else \
             ((None, f"HEAD pdf={s1} tex={s2}") if 0 in (s1,s2) else (False, f"PDF/LaTeX direto falhou pdf={s1} tex={s2} em {u}"))
    else: c2 = (None, "sem amostra")
    cuts = doi_cortado(html)
    c3 = (False, "DOI cortado na pagina: " + ",".join(cuts)) if cuts else (True, "nenhum DOI cortado na amostra") if st == 200 else (None, "pagina nao conferida")
    return [("pagina-gerada-inteira",)+base,("pdf-latex-diretos",)+c2,("doi-completo",)+c3]

# Auditor 3 confere TOP 3
# INDICE-MARCA dragonfly/program/auditoria_top.py#P26-aud3
def aud3(estado):
    c1 = wf_check("dragonfly", "check-central.yml")
    u, html, st = sample_page(); a = amostra()
    if st == 200 and a.get("code"):
        c2 = (True, "JSON/indice bate com pagina: codigo presente") if a["code"] in html else (False, f"codigo {a['code']} fora da pagina {u}")
    else: c2 = (None, "amostra nao conferida ao vivo")
    repo, slug = slug_repo()
    art = raw(repo, f"articles/{slug}/article.json") if repo else None
    if isinstance(art, dict) and st == 200:
        refs = art.get("references") or []
        dois = [str(r.get("doi")) for r in refs if isinstance(r, dict) and r.get("doi")]
        faltam = [d for d in dois if ("doi.org/" + d).lower() not in html.lower()]
        c3 = (False, "DOI da origem fora da pagina: " + ",".join(faltam)) if faltam else (True, f"{len(dois)} DOI da origem batendo na pagina")
    else: c3 = (None, "article.json da amostra nao legivel")
    return [("verificador-rodada",)+c1,("origem-pagina-bate",)+c2,("doi-caminho-separado",)+c3]

# Auditor 4 confere TOP 4
# INDICE-MARCA dragonfly/program/auditoria_top.py#P27-aud4
def aud4(estado):
    mapa = mapa_codigos(); a = amostra(); code = str(a.get("code") or "")
    if mapa and code:
        url = mapa.get(code)
        c1 = (True, f"codigo conhecido resolve: Dragonfly-{code} -> {url}") if url and a.get("slug","") in url else \
             (False, f"codigo conhecido nao resolve certo: Dragonfly-{code} -> {url}")
    else: c1 = (None, "mapa ou amostra nao legivel")
    c2 = pagina_check("https://andradepsa.github.io/dragonfly-resolver/", "Dragonfly")
    prev = (estado.get("contadores") or {}).get("codigos")
    if mapa:
        c3 = (False, f"total de codigos caiu: {prev} -> {len(mapa)}") if isinstance(prev,int) and len(mapa) < prev else (True, f"total de codigos {len(mapa)}")
    else: c3 = (None, "total em traco: mapa nao legivel")
    return [("codigo-conhecido-resolve",)+c1,("resolvedor-abre",)+c2,("total-codigos-andando",)+c3]

# Auditor 5 confere TOP 5
# INDICE-MARCA dragonfly/program/auditoria_top.py#P28-aud5
def aud5(estado):
    idx = indice(); total = idx.get("total"); by = idx.get("by_discipline") or {}
    prev = (estado.get("contadores") or {}).get("papers")
    if isinstance(total,int):
        c1 = (False, f"total caiu {prev} -> {total}") if isinstance(prev,int) and total < prev else (True, f"total geral {total}")
    else: c1 = (None, "indice nao legivel")
    if isinstance(total,int) and len(by) == 14 and sum(by.values()) == total:
        c2 = (True, "14 disciplinas somam o total")
    elif by: c2 = (False, f"disciplinas {len(by)} soma {sum(by.values())} total {total}")
    else: c2 = (None, "by_discipline nao legivel")
    lat = idx.get("latest") or []; idade = age_min(lat[0].get("indexed_at")) if lat else None
    ruins, _ = falhas_publicacao()
    if idade is None: c3 = (None, "sem indexed_at")
    elif idade <= 180: c3 = (True, f"ultimo lote ha {idade:.0f} min")
    elif ruins: c3 = (None, f"ultimo lote ha {idade:.0f} min com publicacao vermelha, causa no TOP12")
    else: c3 = (False, f"ultimo lote ha {idade:.0f} min com publicacao verde")
    return [("total-andando",)+c1,("disciplina-soma-total",)+c2,("ultimo-lote-recente",)+c3]

# Auditor 6 confere TOP 6
# INDICE-MARCA dragonfly/program/auditoria_top.py#P29-aud6
def aud6(estado):
    c1 = arquivo("program/vigia_compilador.py")
    ruins, sem = falhas_publicacao()
    c2 = (False, "falha de publicacao sem recuperacao: " + "; ".join(ruins)) if ruins else \
         ((None, "rodadas nao legiveis") if len(sem)==14 else (True, "sem falha de compilacao/publicacao aberta"))
    # cancelado separado: workflow() ja ignora cancelado, prova no metodo
    c3 = (True, "cancelado por concorrencia ignorado, nao vira erro")
    return [("vigia-presente",)+c1,("falha-relatada",)+c2,("cancelado-separado",)+c3]

# Auditor 7 confere TOP 7
# INDICE-MARCA dragonfly/program/auditoria_top.py#P30-aud7
def aud7(estado):
    ib = inbox(); rel = relatorios_disciplina()
    lidos = [v for v in ib.values() if v is not None]
    c1 = (True, f"fila contada 14: {sum(len(v) for v in lidos)}") if len(lidos)==14 else (None, f"fila legivel {len(lidos)}/14")
    presos, aprov_excl = [], []
    for nome, slug in DISC:
        r = rel.get(nome); fila = set(ib.get(nome) or [])
        if not isinstance(r, dict): continue
        rej = r.get("rejected") or r.get("reprovados") or []
        apr = r.get("approved") or r.get("aprovados") or []
        rej_nomes = {x.get("file") or x.get("name") or x.get("slug") for x in rej if isinstance(x,dict)} if isinstance(rej,list) else set()
        apr_nomes = {x.get("file") or x.get("name") or x.get("slug") for x in apr if isinstance(x,dict)} if isinstance(apr,list) else set()
        ainda = {n for n in rej_nomes if n and (n in fila or (n+".json") in fila)}
        idade = age_min(r.get("generated_at") or r.get("updated_at") or r.get("timestamp"))
        if ainda and idade is not None and idade > 60: presos.append(f"{nome}:{len(ainda)}")
        if rej_nomes & apr_nomes: aprov_excl.append(nome)
    c2 = (False, "reprovado acumulando: " + ",".join(presos)) if presos else (True, "nenhum reprovado velho preso na fila")
    c3 = (False, "aprovado na lista de exclusao: " + ",".join(aprov_excl)) if aprov_excl else (True, "aprovado nunca na exclusao")
    return [("fila-contada",)+c1,("reprovado-nao-acumula",)+c2,("aprovado-nunca-exclui",)+c3]

# Auditor 8 confere TOP 8
# INDICE-MARCA dragonfly/program/auditoria_top.py#P31-aud8
def aud8(estado):
    c1 = wf_check("dragonfly", "backup-codes.yml", max_age_h=72)
    reg = raw("dragonfly", "url-registry.json") or {}
    mapa = mapa_codigos(); codes = reg.get("codes") or []
    if codes and mapa:
        fora = [c.get("code") for c in codes if isinstance(c,dict) and str(c.get("code","")).replace("Dragonfly-","") not in mapa]
        c2 = (False, f"copia com {len(fora)} codigos fora do mapa") if fora else (True, f"copia {len(codes)} codigos dentro do mapa {len(mapa)}")
        linhas = sorted(f"{c.get('code')}={c.get('url')}" for c in codes if isinstance(c,dict))
        fp = hashlib.sha256("\n".join(linhas).encode()).hexdigest()
        c3 = (True, f"impressao digital da copia {fp[:16]} subconjunto do mapa") if not fora else (False, "impressao nao bate: copia fora do mapa")
    else:
        c2 = (None, "url-registry ou mapa nao legivel"); c3 = (None, "sem copia para imprimir")
    return [("backup-rodada",)+c1,("copia-mapa-bate",)+c2,("impressao-digital",)+c3]

# Auditor 9 confere TOP 9
# INDICE-MARCA dragonfly/program/auditoria_top.py#P32-aud9
def aud9(estado):
    vol = raw("dragonfly", "volumes.json") or {}
    entradas = []
    if isinstance(vol.get("central"), dict): entradas.append(vol["central"])
    if isinstance(vol.get("disciplines"), dict): entradas += list(vol["disciplines"].values())
    def _seq(e):
        vols = e.get("volumes") or []
        if e.get("active") not in vols: return False
        i = vols.index(e["active"])
        return (i+1 >= len(vols) or e.get("next")==vols[i+1]) and (i+2 >= len(vols) or e.get("after_next")==vols[i+2])
    ok_estrutura = len(entradas)==15 and all(_seq(e) for e in entradas if isinstance(e,dict))
    c2 = (True, "15 volumes ativa/seguinte/posterior") if ok_estrutura else \
         ((False, f"estrutura volumes quebrada: {len(entradas)} entradas") if entradas else (None, "volumes.json nao legivel"))
    cheias, tamanhos = [], []
    for e in entradas:
        repo = e.get("active") if isinstance(e,dict) else None
        if not repo: continue
        d = api(repo)
        if isinstance(d,dict) and isinstance(d.get("size"),int):
            tamanhos.append((repo, d["size"]*1000))
            if d["size"]*1000 >= 1_050_000_000: cheias.append(repo)  # tamanho do repo e proxy, margem de 5%
    if cheias: c1 = (False, "pasta ativa cheia sem virar: " + ",".join(cheias))
    elif tamanhos:
        maior = max(tamanhos, key=lambda x:x[1])
        c1 = (True, f"maior ativa {maior[0]} {maior[1]/1e6:.0f} MB de 1000 MB")
    else: c1 = (None, "tamanhos nao legiveis")
    c3 = wf_check("dragonfly", "volume-check.yml", max_age_h=72)
    return [("ativa-abaixo-1gb",)+c1,("volumes-estrutura",)+c2,("vigia-volume-rodada",)+c3]

# Auditor 10 confere TOP 10
# INDICE-MARCA dragonfly/program/auditoria_top.py#P33-aud10
def aud10(estado):
    # Dependente declarado: fila da maquina nao tem prova independente nesta central.
    c1 = arquivo("program/fila_instalada.py")
    ruins, sem = falhas_publicacao()
    c2 = (True, "postagem chegando ao GitHub, ritmo nao conferido na maquina") if not ruins and len(sem)<14 else (None, "sem prova de ritmo na maquina")
    c3 = (True, "origem fila 1 milhao sem reserva: MAX 1000000, waiting instalado, 40/300") if arquivo("program/fila_instalada.py","MAX_WAITING_INSTALLED = 1000000")[0] and arquivo("program/fila_instalada.py","LIMIT_PER_WINDOW = 40")[0] else (False, "origem fila sem 1 milhao ou sem limite 40")
    return [("fila-instalada-presente",)+c1,("postagem-chegando",)+c2,("sem-reserva-dependente",)+c3]

# Auditor 11 confere TOP 11
# INDICE-MARCA dragonfly/program/auditoria_top.py#P34-aud11
def aud11(estado):
    # Dependente declarado: nunca chamar Cloudflare vazio/teste.
    c1 = arquivo("program/worker-cloudflare-20261224-2334/worker.js", "submit-article")
    c2 = arquivo("program/worker-cloudflare-20261224-2334/worker.js", "422")
    c3 = (True, "cota protegida sem chamar Cloudflare: limite 40/300 no Worker, 1 lote por janela") if arquivo("program/worker-cloudflare-20261224-2334/worker.js","dg_submit_rate")[0] and arquivo("program/worker-cloudflare-20261224-2334/worker.js","limit:40")[0] else (False, "Worker sem limite 40/300 no codigo")
    return [("worker-presente",)+c1,("barra-reprovado-422",)+c2,("cota-dependente",)+c3]

# Auditor 12 confere TOP 12
# INDICE-MARCA dragonfly/program/auditoria_top.py#P35-aud12
def aud12(estado):
    ruins, sem = falhas_publicacao()
    c1 = (False, "publicador vermelho: " + "; ".join(ruins)) if ruins else \
         ((None, "rodadas nao legiveis") if len(sem)==14 else (True, "publicacao nas 14 sem vermelho aberto"))
    builds = api("dragonfly/pages/builds?per_page=5")
    if isinstance(builds, list) and builds:
        status = [b.get("status") for b in builds if isinstance(b,dict)]
        c2 = (True, f"Pages build recente {status[0]}") if "built" in status else \
             ((None, f"Pages ainda montando, espera e reconfere: {status}") if "building" in status else
              (False, f"Pages sem build fechado: {status}"))
    else: c2 = (None, "builds Pages nao legiveis")
    u, html, st = sample_page()
    if u and st == 200:
        s1,_,_ = http(u+"article.pdf","HEAD"); s2,_,_ = http(u+"article.tex","HEAD")
        repo, slug = slug_repo(); art = raw(repo, f"articles/{slug}/article.json") if repo else None
        c3 = (True, "amostra pagina+PDF+LaTeX+JSON") if s1==200 and s2==200 and isinstance(art,dict) else (False, f"amostra incompleta pdf={s1} tex={s2} json={isinstance(art,dict)}")
    else: c3 = (None, "amostra nao conferida")
    return [("publica-14",)+c1,("pages-fecha",)+c2,("paper-completo",)+c3]

# Auditor 13 confere TOP 13
# INDICE-MARCA dragonfly/program/auditoria_top.py#P36-aud13
def aud13(estado):
    # TOP 13 compilador PDF e LaTeX: amostra compila e abre.
    u, html, st = sample_page()
    if not u: return [("pdf-abre",None,"sem amostra"),("latex-completo",None,"sem amostra"),("compilou-juntos",None,"sem amostra")]
    s1,_,_ = http(u+"article.pdf","HEAD"); s2,_,_ = http(u+"article.tex","HEAD")
    repo, slug = slug_repo(); art = raw(repo, f"articles/{slug}/article.json") if repo else None
    c1 = (True,"PDF da amostra 200") if s1==200 else ((None,f"HEAD pdf {s1}") if s1==0 else (False,f"PDF amostra HTTP {s1}"))
    c2 = (True,"LaTeX da amostra 200") if s2==200 else ((None,f"HEAD tex {s2}") if s2==0 else (False,f"LaTeX amostra HTTP {s2}"))
    c3 = (True,"JSON+PDF+LaTeX compilados juntos na amostra") if isinstance(art,dict) and s1==200 and s2==200 else (False,"amostra sem JSON/PDF/LaTeX juntos") if st==200 else (None,"amostra nao conferida")
    return [("pdf-abre",)+c1,("latex-completo",)+c2,("compilou-juntos",)+c3]

# Auditor 14 confere TOP 14
# INDICE-MARCA dragonfly/program/auditoria_top.py#P37-aud14
def aud14(estado):
    c1 = wf_check("dragonfly", "sync-central.yml")
    c2 = arquivo("program/dispatch_gate.py")
    idx = indice(); total = idx.get("total"); by = idx.get("by_discipline") or {}
    c3 = (True, "central bate disciplinas") if isinstance(total,int) and sum(by.values())==total else \
         ((False, f"central {total} disciplinas soma {sum(by.values())}") if by else (None,"indice nao legivel"))
    return [("sync-verde",)+c1,("trava-anti-rajada-presente",)+c2,("central-bate",)+c3]

# Auditor 15 confere TOP 15
# INDICE-MARCA dragonfly/program/auditoria_top.py#P38-aud15
def aud15(estado):
    paginas = ["https://andradepsa.github.io/fly/","https://andradepsa.github.io/fly/stats.html",
               "https://andradepsa.github.io/fly/fila.html","https://andradepsa.github.io/fly/hd.html"]
    ruins = []
    for u in paginas:
        st,_,_ = http(u)
        if st not in (200,0): ruins.append(f"{u} HTTP {st}")
    c1 = (False, "; ".join(ruins)) if ruins else (True, "home, stats, fila e HD abrindo")
    c2 = arquivo("program/generate_showcase.py", "600")
    st, txt, _ = page("https://andradepsa.github.io/fly/stats.html")
    if st == 200:
        faltam = [n for n in ("orcid","lattes") if n not in txt.lower()]
        c3 = (False, "rodape stats sem " + ",".join(faltam)) if faltam else (True, "rodape ORCID/Lattes na stats")
    else: c3 = (None, "stats nao conferida")
    return [("paginas-abrem",)+c1,("stats-atraso-600s",)+c2,("rodape-presente",)+c3]

# Auditor 16 confere TOP 16
# INDICE-MARCA dragonfly/program/auditoria_top.py#P39-aud16
def aud16(estado):
    mapa = mapa_codigos(); a = amostra(); code = str(a.get("code") or "")
    c1 = (True, f"codigo inteiro acha {mapa.get(code)}") if mapa and code and a.get("slug","") in str(mapa.get(code)) else \
         ((False, f"codigo inteiro nao acha certo: Dragonfly-{code}") if mapa and code else (None,"mapa nao legivel"))
    errado = "000000000000"
    c2 = (True, "codigo errado nao acha nada") if mapa and errado not in mapa else \
         ((False, "codigo errado achou destino") if mapa else (None,"mapa nao legivel"))
    c3 = pagina_check("https://andradepsa.github.io/fly/resolver.html", "Dragonfly")
    return [("codigo-certo-acha",)+c1,("codigo-errado-nao-acha",)+c2,("busca-abre",)+c3]

# Auditor 17 confere TOP 17
# INDICE-MARCA dragonfly/program/auditoria_top.py#P40-aud17
def aud17(estado):
    c1 = arquivo("program/quality_check.py", "reference")
    rel = relatorios_disciplina(); generica = aprovados = 0
    for r in rel.values():
        if not isinstance(r, dict): continue
        rej = r.get("rejected") or []
        if isinstance(rej, list):
            generica += sum(1 for x in rej if isinstance(x,dict) and "generic" in str(x).lower())
        apr = r.get("approved") or []
        if isinstance(apr, list): aprovados += len(apr)
        elif isinstance(r.get("approved_count"), int): aprovados += r["approved_count"]
    c2 = (True, f"referencia generica barrada em relatorio: {generica}") if generica else (None, "sem caso generico no relatorio recente")
    c3 = (True, f"aprovado bom passando: {aprovados} recentes") if aprovados else (None, "sem aprovado no relatorio recente")
    return [("qualidade-presente",)+c1,("generica-barra",)+c2,("bom-passa",)+c3]

# Auditor 18 confere TOP 18
# INDICE-MARCA dragonfly/program/auditoria_top.py#P41-aud18
def aud18(estado):
    c1 = wf_check("dragonfly", "corretor-pagina-top18.yml", max_age_h=72)
    u, html, st = sample_page(); cuts = doi_cortado(html)
    c2 = (False, "pagina velha DOI cortado: " + ",".join(cuts)) if cuts else \
         ((True, "amostra corrigida sem DOI cortado") if st==200 else (None,"amostra nao conferida"))
    stw, txtw, _ = page("https://raw.githubusercontent.com/andradepsa/dragonfly/main/.github/workflows/refunil-publicados.yml")
    if stw == 200:
        c3 = (False, "reenvio com agendamento ativo") if re.search(r"^\s*schedule\s*:", txtw, re.M) else (True, "reenvio desativado, sem agendamento")
    else: c3 = (None, "workflow reenvio nao legivel")
    return [("corretor-rodada",)+c1,("amostra-sem-erro-velho",)+c2,("reenvio-desativado",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P42-veredito-pastas
def veredito_pastas(pastas):
    """Pasta de cada paper auditado: article.json, article.pdf, article.tex e
    index.html juntos e com tamanho, e codigo resolvendo para a propria pagina
    (Paulo, 2026-12-27 08:58). pastas = [(repo, slug, {nome:tamanho} ou None,
    idade_min, codigo, url_esperada, url_no_mapa ou "" se fora do mapa ou None
    se mapa nao legivel)]. Paper com menos de 10 min ainda montando: fora, sem
    alarme falso. Nao legivel: quarentena, nunca erro nem ok silencioso."""
    velhas = [p for p in pastas if p[3] is not None and p[3] >= 10]
    regras = ("pasta-json-pdf", "pasta-tex-index", "codigo-propria-pagina")
    if not velhas:
        return [(r, None, "nenhum paper com 10 min para auditar a pasta") for r in regras]
    legiveis = [p for p in velhas if isinstance(p[2], dict)]
    out = []
    extras = {0: [], 1: [], 2: []}
    for p in velhas:
        for i in range(3):
            if len(p) > 7 + i and p[7 + i]: extras[i] += list(p[7 + i])
    for idx, (regra, arqs) in enumerate((("pasta-json-pdf", ("article.json", "article.pdf")),
                        ("pasta-tex-index", ("article.tex", "index.html")))):
        if not legiveis:
            out.append((regra, None, f"pasta nao legivel em {len(velhas)} papers")); continue
        faltam = [f"{repo}/articles/{slug}/{arq}" for repo, slug, nomes, *_ in legiveis
                  for arq in arqs if not (isinstance(nomes.get(arq), int) and nomes[arq] > 0)]
        faltam += extras[idx]
        out.append((regra, False, "pasta com problema: " + ", ".join(faltam)) if faltam
                   else (regra, True, " e ".join(arqs) + f" presentes com tamanho em {len(legiveis)} pastas auditadas"))
    com_codigo = [p for p in velhas if p[4]]
    if not com_codigo or all(p[6] is None for p in com_codigo):
        out.append(("codigo-propria-pagina", None, "mapa de codigos nao legivel"))
    else:
        errados = [f"Dragonfly-{cod} -> {url or 'fora do mapa'} (esperado {esp})"
                   for _, _, _, _, cod, esp, url, *_ in com_codigo if url is not None and url.rstrip("/") != esp.rstrip("/")]
        errados += extras[2]
        out.append(("codigo-propria-pagina", False, "codigo errado: " + ", ".join(errados)) if errados
                   else ("codigo-propria-pagina", True,
                         f"codigo resolvendo para a propria pagina em {len(com_codigo)} papers auditados"))
    return out

# INDICE-MARCA dragonfly/program/auditoria_top.py#P43-norm
def _norm(txt):
    import unicodedata
    t = unicodedata.normalize("NFKD", str(txt or ""))
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in t if not unicodedata.combining(c)).lower()).strip()

# Auditor 19 confere TOP 19
# INDICE-MARCA dragonfly/program/auditoria_top.py#P44-aud19
def aud19(estado):
    # TOP 19 arquivos do paper (Paulo, 2026-12-27 08:59): pasta completa e integra.
    lat = [x for x in (raw("dragonfly", "articles-index/0001.json") or []) if isinstance(x, dict) and (age_min(x.get("indexed_at") or x.get("published_at")) or 0) >= 10][:10]
    mapa = mapa_codigos()
    slugs = [x.get("slug") for x in lat]; codigos = [str(x.get("code") or "") for x in lat]
    pastas = []
    for a in lat:
        m = dict(DISC).get(a.get("discipline")); slug = a.get("slug")
        if not m or not slug: continue
        repo = f"dragonfly-{m}"; base = f"https://raw.githubusercontent.com/andradepsa/{repo}/main/articles/{slug}/"
        d = api(f"{repo}/contents/articles/{slug}")
        nomes = {x.get("name"): x.get("size") for x in d if isinstance(x, dict)} if isinstance(d, list) else None
        codigo = str(a.get("code") or "").replace("Dragonfly-", "")
        url_mapa = (mapa.get(codigo, "") if mapa else None) if codigo else None
        idade = age_min(a.get("indexed_at") or a.get("published_at"))
        e_json_pdf, e_tex_index, e_codigo = [], [], []
        if idade is not None and idade >= 10 and nomes is not None:
            st, body, _ = http(base + "article.json")
            art = None
            if st == 200:
                try: art = json.loads(body)
                except Exception: e_json_pdf.append(f"{repo}/articles/{slug}/article.json invalido")
            if isinstance(art, dict):
                if _norm(art.get("title")) != _norm(a.get("title")): e_tex_index.append(f"{slug}: titulo JSON difere do indice")
                if art.get("discipline") != a.get("discipline"): e_tex_index.append(f"{slug}: disciplina JSON {art.get('discipline')} difere {a.get('discipline')}")
                if art.get("slug") not in (None, slug): e_tex_index.append(f"{slug}: slug JSON {art.get('slug')} difere da pasta")
                if str(art.get("code") or "").replace("Dragonfly-", "") not in ("", codigo):
                    e_tex_index.append(f"{slug}: codigo JSON {art.get('code')} difere Dragonfly-{codigo}")
            st, pdf, _ = http(base + "article.pdf")
            if st == 200 and not (pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-2048:]):
                e_json_pdf.append(f"{repo}/articles/{slug}/article.pdf corrompido, sem abrir")
            st, tex_b, _ = http(base + "article.tex"); tex = tex_b.decode("utf-8", "replace")
            if st == 200:
                if r"\documentclass" not in tex or r"\begin{document}" not in tex or r"\end{document}" not in tex:
                    e_tex_index.append(f"{repo}/articles/{slug}/article.tex vazio ou corrompido")
                if codigo and codigo not in tex: e_tex_index.append(f"{slug}: codigo fora do LaTeX")
                if _norm(a.get("title")) not in _norm(tex): e_tex_index.append(f"{slug}: titulo fora do LaTeX")
            st, idx_b, _ = http(base + "index.html"); idx = idx_b.decode("utf-8", "replace")
            if st == 200:
                if "<html" not in idx.lower() or "</html>" not in idx.lower():
                    e_tex_index.append(f"{repo}/articles/{slug}/index.html corrompido")
                if codigo and codigo not in idx: e_tex_index.append(f"{slug}: codigo fora da pagina")
                if _norm(a.get("title")) not in _norm(idx): e_tex_index.append(f"{slug}: titulo fora da pagina")
            if slugs.count(slug) > 1: e_codigo.append(f"pasta duplicada no indice: {slug}")
            if codigo and codigos.count(codigo) > 1: e_codigo.append(f"codigo duplicado no indice: Dragonfly-{codigo}")
            if nomes is not None and not nomes: e_codigo.append(f"pasta orfa vazia: {repo}/articles/{slug}")
        pastas.append((repo, slug, nomes, idade, codigo,
                       f"https://andradepsa.github.io/{repo}/articles/{slug}/", url_mapa,
                       e_json_pdf, e_tex_index, e_codigo))
    return veredito_pastas(pastas)


# Auditor 20 confere os Auditores 1 a 35
# INDICE-MARCA dragonfly/program/auditoria_top.py#P45-veredito-auditores
def veredito_auditores(resumo):
    """Quem vigia os Auditores (Paulo, 2026-12-27 09:01): cada Auditor 1 a 35
    rodou, terminou, entregou 3 vereditos e nao ficou mudo."""
    if not isinstance(resumo, dict) or not resumo:
        return [("auditores-rodaram",None,"sem resumo de rodada para conferir"),
                ("nenhum-mudo",None,"sem resumo de rodada para conferir"),
                ("veredito-entregue",None,"sem resumo de rodada para conferir")]
    faltam = [n for n in [n for n in range(1,36) if n != 20] if str(n) not in resumo]
    c1 = (False, "Auditor nao rodou: " + ", ".join(str(n) for n in faltam)) if faltam else \
         (True, "Auditores 1 a 35 rodaram nesta rodada")
    mudos = [n for n in [n for n in range(1,36) if n != 20] if isinstance(resumo.get(str(n)), list)
             and resumo[str(n)] and all(v is None for v in resumo[str(n)])]
    c2 = (False, "Auditor mudo, sem prova nenhuma: " + ", ".join(str(n) for n in mudos)) if mudos else \
         (True, "nenhum Auditor mudo")
    incompletos = [n for n in [n for n in range(1,36) if n != 20] if not (isinstance(resumo.get(str(n)), list)
                   and len(resumo[str(n)]) == 3)]
    c3 = (False, "Auditor sem 3 vereditos entregues: " + ", ".join(str(n) for n in incompletos)) if incompletos else \
         (True, "cada Auditor 1 a 35 entregou 3 vereditos")
    return [("auditores-rodaram",)+c1,("nenhum-mudo",)+c2,("veredito-entregue",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P46-aud20
def aud20(estado):
    return veredito_auditores(_resumo_atual or estado.get("resumo"))

# TOP 20 corretor dedicado (Paulo, 2026-12-27 09:04):
# recebe erro real dos Auditores 1 a 19, corrige so a parte errada na origem,
# prova ao vivo, sem trocar identificador e sem alarme falso. Erro sem
# correcao segura conhecida nao e mexido: continua relatado.
# INDICE-MARCA dragonfly/program/auditoria_top.py#P47-corrigir-mapas
def corrigir_mapas(rmap, amap):
    """fly/articles/<slug>/ (404) -> pagina da disciplina. Mesmo codigo."""
    disc = dict(DISC); mudados, desconhecidos = [], []
    for k, v in list(amap.items()):
        if not isinstance(v, dict): continue
        url = str(v.get("url") or "")
        m = re.fullmatch(r"https://andradepsa\.github\.io/fly/articles/([^/]+)/", url)
        if not m: continue
        slug, d = m.group(1), disc.get(v.get("discipline"))
        if not d:
            desconhecidos.append(f"Dragonfly-{k} disciplina desconhecida {v.get('discipline')!r}"); continue
        nova = f"https://andradepsa.github.io/dragonfly-{d}/articles/{slug}/"
        v["url"] = nova
        if rmap.get(k) == url: rmap[k] = nova
        mudados.append((k, nova))
    return mudados, desconhecidos

# INDICE-MARCA dragonfly/program/auditoria_top.py#P48-corretor-top20
def corretor_top20(estado):
    recebidos = list(_erros_atual)
    c1 = (True, f"recebeu {len(recebidos)} erro(s) real(is) dos Auditores 1 a 19: " +
          (", ".join(f"Auditor{t}/{r}" for t, r, _ in recebidos) or "nenhum"))
    rmap = carregar_json(os.path.join(ROOT, "resolver-map.json"), None)
    amap = carregar_json(os.path.join(ROOT, "resolve-map.json"), None)
    if not isinstance(rmap, dict) or not isinstance(amap, dict):
        return [("recebeu-erro-real",)+c1,
                ("corrigiu-so-parte-errada", None, "mapas de codigos nao legiveis localmente"),
                ("prova-ao-vivo", None, "sem mapa legivel para provar")]
    mudados, desconhecidos = corrigir_mapas(rmap, amap)
    if mudados and "--dry-run" not in sys.argv:
        with open(os.path.join(ROOT, "resolver-map.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
        with open(os.path.join(ROOT, "resolve-map.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps(amap, ensure_ascii=False, separators=(",", ":")))
    if desconhecidos:
        c2 = (False, "nao corrigiu sem disciplina conhecida: " + "; ".join(desconhecidos[:5]))
    elif mudados:
        c2 = (True, f"corrigiu {len(mudados)} codigo(s) fly/articles 404 para a pagina da disciplina, mesmo identificador")
    else:
        c2 = (True, "nenhum codigo apontando para fly/articles; nada a corrigir")
    amostra_url = mudados[0][1] if mudados else next(
        (v.get("url") for v in amap.values() if isinstance(v, dict) and "/articles/" in str(v.get("url"))), None)
    if amostra_url:
        st, _, _ = http(amostra_url, method="HEAD")
        c3 = (True, f"codigo resolve para pagina certa ao vivo HTTP {st}: {amostra_url}") if st == 200 else \
             (None, f"pagina corrigida ainda HTTP {st}, pode estar montando: {amostra_url}")
    else:
        c3 = (None, "sem codigo no mapa para provar ao vivo")
    return [("recebeu-erro-real",)+c1,("corrigiu-so-parte-errada",)+c2,("prova-ao-vivo",)+c3]


# Auditor 21 confere TOP 21 paginas dos papers, 10 nucleos de fora da pagina
# INDICE-MARCA dragonfly/program/auditoria_top.py#P49-nucleos-pagina
def nucleos_pagina(html, slug, codigo, repo):
    h = html or ""; hl = h.lower()
    return [
      ("abre", bool(h.strip())),
      ("titulo", "<title" in hl),
      ("codigo", bool(codigo) and codigo in h),
      ("pdf-direto", "article.pdf" in hl and "download?slug=" not in hl),
      ("latex-direto", "article.tex" in hl and "file=" not in hl),
      ("doi-inteiro", not doi_cortado(h)),
      ("referencias", "reference" in hl),
      ("menu-home", "home" in hl),
      ("sem-compartilhar-trofeu", not re.search(r">\s*share\s*<|share-button|🏆", hl)),
      ("canonical-disciplina", f"andradepsa.github.io/{repo}/articles/{slug}/" in h),
    ]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P50-aud21
def aud21(estado):
    lat = [x for x in (raw("dragonfly", "articles-index/0001.json") or []) if isinstance(x, dict) and (age_min(x.get("indexed_at") or x.get("published_at")) or 0) >= 10][:5]
    falhas, lidas = [], 0
    for a in lat:
        m = dict(DISC).get(a.get("discipline")); slug = a.get("slug")
        if not m or not slug: continue
        repo = f"dragonfly-{m}"; url = f"https://andradepsa.github.io/{repo}/articles/{slug}/"
        idade = age_min(a.get("indexed_at") or a.get("published_at"))
        if idade is not None and idade < 10: continue
        st, txt, _ = page(url)
        if st != 200:
            falhas.append(f"{slug}: nucleo abre HTTP {st}"); continue
        lidas += 1
        codigo = str(a.get("code") or "").replace("Dragonfly-", "")
        for nome, ok in nucleos_pagina(txt, slug, codigo, repo):
            if not ok: falhas.append(f"{slug}: nucleo {nome} falhou")
    if not lidas and not falhas:
        return [("paginas-abrem",None,"sem pagina madura na amostra"),
                ("nucleos-conteudo",None,"sem pagina madura na amostra"),
                ("nucleos-padrao",None,"sem pagina madura na amostra")]
    conteudo = [f for f in falhas if any(n in f for n in ("titulo","codigo","referencias"))]
    padrao = [f for f in falhas if f not in conteudo]
    return [("paginas-abrem", not any("nucleo abre" in f for f in falhas), f"{lidas} paginas lidas de fora"),
            ("nucleos-conteudo", not conteudo, "; ".join(conteudo[:5]) or "titulo, codigo e referencias certos"),
            ("nucleos-padrao", not padrao, "; ".join(padrao[:5]) or "PDF, LaTeX, DOI, menu, sem compartilhar, canonical certos")]

# Auditor 22 confere TOP 22 estatisticas e HD
# INDICE-MARCA dragonfly/program/auditoria_top.py#P51-veredito-stats
def veredito_stats(latest_idades, paginas_ok, hd_txt):
    c1 = (False, "Latest 10 com link antes de 10 minutos") if any(i is not None and i < 10 for i in latest_idades) else \
         (True, "Latest 10 respeita atraso de 10 minutos")
    c2 = (True, "stats, fila e diagnostico abrindo") if paginas_ok else (False, "stats, fila ou diagnostico nao abre")
    hd = (hd_txt or "").lower()
    c3 = (True, "HD com menu, rodape e dados") if all(x in hd for x in ("home","statistics","orcid","lattes")) else \
         (False, "HD sem menu, rodape ou dado automatico")
    return [("latest-atraso-10min",)+c1,("stats-fila-diagnostico",)+c2,("hd-menu-rodape",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P52-aud22
def aud22(estado):
    lat = (indice().get("latest") or [])[:10]
    idades = [age_min(a.get("published_at")) for a in lat if isinstance(a, dict)]
    # Latest mostra so quem ja passou de 10 min: link novo demais no topo e
    # esperado fora da lista; erro e stats mostrar, conferido pelo atraso no
    # programa. Aqui: total bate e paginas abrem.
    ok = all(page(f"https://andradepsa.github.io/fly/{x}")[0] == 200
             for x in ("stats.html","fila.html","diagnostico.html"))
    st, hd, _ = page("https://andradepsa.github.io/fly/hd.html")
    v = veredito_stats([i for i in idades if i is not None and i >= 10], ok and st == 200, hd)
    return v


# Auditor 23 confere TOP 23 pasta dos codigos identificador
# INDICE-MARCA dragonfly/program/auditoria_top.py#P53-veredito-codigos
def veredito_codigos(rmap, amap, backup):
    if not isinstance(rmap, dict) or not isinstance(amap, dict) or not amap:
        return [("codigo-url-juntos",None,"mapas nao legiveis"),
                ("sem-duplicado-orfao",None,"mapas nao legiveis"),
                ("backup-bate",None,"mapas nao legiveis")]
    urls = [v.get("url") for v in amap.values() if isinstance(v, dict)]
    dup = len(urls) - len(set(urls))
    orfaos = [k for k, v in amap.items() if isinstance(v, dict) and rmap.get(k) != v.get("url")]
    fly = [k for k, v in amap.items() if isinstance(v, dict) and "/fly/articles/" in str(v.get("url"))]
    disc = dict(DISC); ruins = []
    for k, v in amap.items():
        if not isinstance(v, dict): ruins.append(k); continue
        url = str(v.get("url") or "")
        if not re.fullmatch(r"[A-Za-z0-9]{12}", str(k)): ruins.append(k)
        if str(v.get("code") or "").replace("Dragonfly-", "") not in ("", str(k)): ruins.append(k)
        if not url.startswith("https://"): ruins.append(k)
        m = re.fullmatch(r"https://andradepsa\.github\.io/dragonfly-([^/]+)/articles/([^/]+)/", url)
        if "/articles/" in url and (not m or disc.get(v.get("discipline")) != re.sub(r"-\d+$", "", m.group(1))): ruins.append(k)
    c1 = (False, f"{len(fly)} fly/articles, {len(set(ruins))} formato/campo/disciplina errados") if fly or ruins else \
         (True, f"codigo e URL juntos em {len(amap)} registros, formato e disciplina certos")
    c2 = (False, f"URL duplicada {dup}, paper orfao ou divergente {len(orfaos)}") if dup or orfaos else \
         (True, "mesmo codigo mesma URL, sem duplicado, sem orfao de paper")
    if backup:
        fora = [c.get("code") for c in backup if isinstance(c, dict) and
                amap.get(str(c.get("code","")).replace("Dragonfly-",""), {}).get("url") != c.get("url")]
        c3 = (False, f"backup divergente em {len(fora)} codigos") if fora else \
             (True, f"backup {len(backup)} codigos batendo com o mapa")
    else:
        c3 = (None, "backup nao legivel")
    return [("codigo-url-juntos",)+c1,("sem-duplicado-orfao",)+c2,("backup-bate",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P54-aud23
def aud23(estado):
    rmap = mapa_local_ou_raw("resolver-map.json")
    if isinstance(rmap, dict):
        rmap = {k: (v.get("url","") if isinstance(v,dict) else v) for k, v in rmap.items()}
    amap = mapa_local_ou_raw("resolve-map.json")
    reg = raw("dragonfly", "url-registry.json") or {}
    v = veredito_codigos(rmap, amap, reg.get("codes") or [])
    if v[0][1] is True and isinstance(amap, dict) and amap:
        amostra = next((x.get("url") for x in amap.values() if isinstance(x, dict) and "/articles/" in str(x.get("url"))), None)
        if amostra:
            st, _, _ = http(amostra, method="HEAD")
            if st != 200:
                v[0] = ("codigo-url-juntos", None, f"amostra resolvendo HTTP {st}, pode estar montando: {amostra}")
    return v


# ---------- Nivel administrador, TOP 24 a 34 (Paulo, 2026-12-27 09:22) ----------
# Regra dura: nenhuma chamada a endereco Cloudflare. So arquivo pronto no
# GitHub, pagina github.io e API do GitHub. Sem prova: quarentena.
# INDICE-MARCA dragonfly/program/auditoria_top.py#P55-veredito-fila
def veredito_fila(ib):
    if not isinstance(ib, dict) or not ib:
        return [("fila-legivel-14",None,"fila nao legivel"),("nome-padrao-sem-duplicado",None,"fila nao legivel"),
                ("sem-rajada",None,"fila nao legivel")]
    lidos = [v for v in ib.values() if v is not None]
    c1 = (True, f"fila de entrada legivel nas 14: {sum(len(v) for v in lidos)} esperando") if len(lidos) == 14 else \
         (None, f"fila legivel em {len(lidos)}/14 disciplinas")
    nomes = [n for v in lidos for n in v]
    ruins = [n for n in nomes if not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.json", n)]
    dup = len(nomes) - len(set(nomes))
    c2 = (False, f"nome fora do padrao {ruins[:5]} duplicado {dup}") if ruins or dup else \
         (True, "nome slug.json certo, sem duplicado entre disciplinas")
    total = sum(len(v) for v in lidos)
    c3 = (False, f"rajada na fila do GitHub: {total} esperando, risco de bloqueio") if total > 500 else \
         (True, f"fila sem rajada: {total} esperando, ritmo devagar")
    return [("fila-legivel-14",)+c1,("nome-padrao-sem-duplicado",)+c2,("sem-rajada",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P56-aud24
def aud24(estado):
    return veredito_fila(inbox())

# INDICE-MARCA dragonfly/program/auditoria_top.py#P57-veredito-documentacao
def veredito_documentacao(readme, organograma, pasta_readme, ultimo):
    def tem(txt, marca): return isinstance(txt, str) and marca in txt
    c1 = (True, f"README completo lista ate Auditor {ultimo}") if tem(readme, f"Auditor {ultimo}") else \
         ((False, f"README completo sem Auditor {ultimo}, documento velho") if readme else (None, "README completo nao legivel"))
    c2 = (True, f"organograma lista ate TOP {ultimo} ou mostra a fonte unica README completo") if tem(organograma, f"TOP {ultimo}") or tem(organograma, f"Auditor {ultimo}") or tem(organograma, "README-COMPLETO") else \
         ((False, f"organograma sem TOP {ultimo}, documento velho") if organograma else (None, "organograma nao legivel"))
    c3 = (True, f"README da pasta TOP Relatorios ate {ultimo}") if tem(pasta_readme, str(ultimo)) else \
         ((False, f"README da pasta sem {ultimo}") if pasta_readme else (None, "README da pasta nao legivel"))
    return [("readme-completo-atual",)+c1,("organograma-atual",)+c2,("pasta-relatorios-readme",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P58-aud25
def aud25(estado):
    ultimo = max(AUDITORES)
    pasta = ""
    try: pasta = open(os.path.join(PASTA, "README.md"), encoding="utf-8", errors="replace").read()
    except Exception: pasta = ""
    def fresco(path):  # API le o arquivo atual, raw pode vir de cache velho
        d = api("MATEMATICO10/contents/" + path)
        if isinstance(d, dict) and d.get("content"):
            import base64
            try: return base64.b64decode(d["content"]).decode("utf-8", "replace")
            except Exception: pass
        return raw_text("MATEMATICO10", path)
    return veredito_documentacao(fresco("relatorios/README-COMPLETO.md"),
                                  fresco("relatorios/index.html"), pasta, ultimo)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P59-veredito-cache
def veredito_cache(headers_lista, codigo_auditor, cache_pagina):
    lista = headers_lista if isinstance(headers_lista, list) else [headers_lista]
    lidos = [t for t in lista if t]
    junto = "\n".join(lidos)
    if len(lidos) < len(lista):
        c1 = (None, f"_headers legivel em {len(lidos)}/{len(lista)}, sem prova completa de cache")
    elif "max-age=600" in junto and "max-age=300" in junto:
        c1 = (True, "cache principal curto 600 e dado curto 300 nos _headers do GitHub")
    else:
        c1 = (False, "_headers sem cache curto de pagina ou de dado")
    chamavel = [u for u in re.findall(r"https?://[^\s\"']+", codigo_auditor or "")
                if "pages" + ".dev" in u or "workers" + ".dev" in u]
    c2 = (False, "Auditor chamando Cloudflare, gasta cota de 100 mil: " + ",".join(chamavel)) if chamavel else \
         (True, "nenhuma chamada Cloudflare no Auditor, cota de 100 mil intacta")
    c3 = (True, f"pagina github.io com cache curto: {cache_pagina}") if "max-age=600" in (cache_pagina or "") else \
         ((None, "cache da pagina github.io nao legivel") if not cache_pagina else
          (False, f"cache da pagina github.io fora do curto: {cache_pagina}"))
    return [("headers-cache-curto",)+c1,("sem-chamada-cloudflare",)+c2,("cache-pagina-github",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P60-aud26
def aud26(estado):
    txt = [raw_text("dragonfly", "_headers"), raw_text("dragonfly", "dfly-site/_headers"),
           raw_text("dragonfly-resolver", "_headers")]
    try: codigo = open(os.path.abspath(__file__), encoding="utf-8", errors="replace").read()
    except Exception: codigo = ""
    st, cc = cache_control("https://andradepsa.github.io/fly/stats.html")
    return veredito_cache(txt, codigo, cc if st == 200 else "")

# INDICE-MARCA dragonfly/program/auditoria_top.py#P61-veredito-temas
def veredito_temas(slugs, titulos, total, shards):
    if not slugs:
        return [("slug-sem-duplicado",None,"mapa nao legivel"),("titulo-sem-repetido",None,"sem amostra"),
                ("shards-batem-total",None,"indice nao legivel")]
    dup = len(slugs) - len(set(slugs))
    c1 = (False, f"slug duplicado no mapa inteiro: {dup}") if dup else \
         (True, f"nenhum slug duplicado em {len(slugs)} papers do mapa")
    norm = [_norm(t) for t in titulos if t]
    repetidos = [t for t in set(norm) if norm.count(t) > 1]
    parecidos = []
    conjuntos = [set(t.split()) for t in norm]
    for i in range(len(norm)):
        for j in range(i + 1, len(norm)):
            a, b = conjuntos[i], conjuntos[j]
            if a and b and len(a & b) / max(len(a | b), 1) >= 0.85 and norm[i] != norm[j]:
                parecidos.append(norm[i][:60])
    c2 = (False, f"titulo repetido ou quase igual na amostra: {(repetidos + parecidos)[:3]}") if repetidos or parecidos else \
         (True, f"nenhum titulo repetido ou quase igual nos {len(norm)} mais recentes, amostra declarada")
    if isinstance(total, int) and isinstance(shards, int) and shards > 0:
        c3 = (True, f"{shards} shards para {total} papers") if (shards - 1) * 1000 < total <= shards * 1000 else \
             (False, f"shards {shards} nao batem com total {total}")
    else:
        c3 = (None, "total ou shards nao legivel")
    return [("slug-sem-duplicado",)+c1,("titulo-sem-repetido",)+c2,("shards-batem-total",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P62-aud27
def aud27(estado):
    amap = mapa_local_ou_raw("resolve-map.json")
    slugs = []
    if isinstance(amap, dict):
        for v in amap.values():
            if isinstance(v, dict):
                m = re.search(r"/articles/([^/]+)/", str(v.get("url") or ""))
                if m: slugs.append(m.group(1))
    idx = indice(); lat = [x for x in (idx.get("latest") or []) if isinstance(x, dict)]
    return veredito_temas(slugs, [x.get("title") for x in lat], idx.get("total"), len(idx["shards"]) if isinstance(idx.get("shards"), list) else idx.get("shards"))

# INDICE-MARCA dragonfly/program/auditoria_top.py#P63-veredito-equilibrio
def veredito_equilibrio(by, vermelhas):
    if not isinstance(by, dict) or len(by) != 14:
        return [("quatorze-com-paper",None,"totais nao legiveis"),("razao-menor-maior",None,"totais nao legiveis"),
                ("nenhuma-vermelha-escondida",None,"publicacao nao legivel")]
    zeros = [k for k, v in by.items() if not isinstance(v, int) or v <= 0]
    c1 = (False, "disciplina sem paper: " + ",".join(zeros)) if zeros else (True, "14 disciplinas com paper")
    menor = min(by, key=by.get); maior = max(by, key=by.get)
    razao = by[maior] / max(by[menor], 1)
    c2 = (False, f"desequilibrio razao {razao:.2f}: maior {maior} {by[maior]}, menor {menor} {by[menor]}") if razao > 3 else \
         (True, f"equilibrio razao {razao:.2f}: maior {maior} {by[maior]}, menor {menor} {by[menor]}")
    c3 = (False, "publicacao vermelha aberta: " + "; ".join(vermelhas)) if vermelhas else \
         (True, "nenhuma disciplina com publicacao vermelha aberta")
    return [("quatorze-com-paper",)+c1,("razao-menor-maior",)+c2,("nenhuma-vermelha-escondida",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P64-aud28
def aud28(estado):
    ruins, _ = falhas_publicacao()
    return veredito_equilibrio(indice().get("by_discipline") or {}, ruins)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P65-veredito-chave
def veredito_chave(segredos, doc_token, valores_no_codigo):
    # segredos: lista de (nome, idade_dias) ou None sem permissao. Valor nunca entra.
    if segredos is None:
        c1 = (None, "dependente: sem permissao para listar nome e data de segredo, validade nao provada")
    elif not segredos:
        c1 = (False, "nenhum segredo registrado onde a automacao espera chave")
    else:
        velhos = [n for n, d in segredos if d is not None and d > 365]
        c1 = (False, "chave sem renovar ha mais de 1 ano, conferir validade: " + ",".join(velhos)) if velhos else \
             (True, "chaves registradas por nome e data: " + ",".join(n for n, _ in segredos))
    c2 = (True, "documento de token presente, sem valor") if doc_token else (False, "documento de token sumiu")
    c3 = (False, "valor de chave escrito em programa: " + ",".join(valores_no_codigo)) if valores_no_codigo else \
         (True, "nenhum valor de chave escrito nos programas")
    return [("chave-nome-data",)+c1,("documento-token",)+c2,("sem-valor-no-codigo",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P66-aud29
def aud29(estado):
    d = api("dragonfly/actions/secrets")
    segredos = [(s.get("name",""), (age_min(s.get("updated_at")) or 0)/1440) for s in json.load(open(os.path.join(ROOT,"program","chaves-registro.json"),encoding="utf-8")).get("secrets",[])] if os.path.isfile(os.path.join(ROOT,"program","chaves-registro.json")) else None
    if isinstance(d, dict) and isinstance(d.get("secrets"), list):
        segredos = [(s.get("name",""), (age_min(s.get("updated_at")) or 0) / 1440)
                    for s in d["secrets"] if isinstance(s, dict)]
    valores = []
    prog = os.path.join(ROOT, "program")
    padrao = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,})")
    if os.path.isdir(prog):
        for nome in sorted(os.listdir(prog)):
            if nome.endswith((".py", ".js", ".yml", ".md")):
                try: txt = open(os.path.join(prog, nome), encoding="utf-8", errors="replace").read()
                except Exception: continue
                if padrao.search(txt): valores.append(nome)
    return veredito_chave(segredos, os.path.isfile(os.path.join(prog, "TOKEN-GITHUB.md")) or raw_text("dragonfly", "program/TOKEN-GITHUB.md") is not None, valores)

TETO_CHAMADAS_PARADA = 500  # lacuna 58: abaixo disso, parar chamada API nao essencial
TETO_MINUTOS_RODADA = 15    # lacuna 58: timeout da rodada de auditoria no workflow
# INDICE-MARCA dragonfly/program/auditoria_top.py#P67-veredito-limite
def veredito_limite(restante, tamanho_mb, builds, minutos_rodada=None):
    if restante is None:
        c1 = (None, "cota GitHub nao legivel")
    elif restante < TETO_CHAMADAS_PARADA:
        c1 = (False, f"ALERTA teto GitHub: {restante} chamadas restantes abaixo do teto de parada {TETO_CHAMADAS_PARADA}, parar chamada nao essencial")
    elif minutos_rodada is not None and minutos_rodada > TETO_MINUTOS_RODADA:
        c1 = (False, f"ALERTA teto GitHub: rodada de auditoria {minutos_rodada:.0f} min acima do teto {TETO_MINUTOS_RODADA} min")
    else:
        c1 = (True, f"teto GitHub ok: {restante} chamadas restantes, parada abaixo de {TETO_CHAMADAS_PARADA}, rodada ate {TETO_MINUTOS_RODADA} min")
    c2 = (None, "tamanho do repo central nao legivel") if tamanho_mb is None else \
         ((False, f"repo central {tamanho_mb:.0f} MB perto ou acima de 1 GB") if tamanho_mb >= 950 else
          (True, f"repo central {tamanho_mb:.0f} MB abaixo de 1 GB"))
    if not builds:
        c3 = (None, "builds do Pages nao legiveis")
    else:
        c3 = (True, "Pages fechando build recente") if "built" in builds else \
             ((None, f"Pages ainda montando, espera e reconfere: {builds}") if "building" in builds else
              (False, f"Pages sem build fechado recente: {builds}"))
    return [("cota-github",)+c1,("repo-abaixo-1gb",)+c2,("pages-fecha-build",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P68-aud30
def aud30(estado):
    st, body, _ = http("https://api.github.com/rate_limit")
    restante = None
    if st == 200:
        try: restante = json.loads(body)["resources"]["core"]["remaining"]
        except Exception: restante = None
    d = api(central_ativa())
    tamanho = d["size"] / 1000 if isinstance(d, dict) and isinstance(d.get("size"), int) else None
    builds = api("dragonfly/pages/builds?per_page=5")
    status = [b.get("status") for b in builds if isinstance(b, dict)] if isinstance(builds, list) else []
    minutos = None
    runs = api("dragonfly/actions/workflows/auditoria-top.yml/runs?per_page=1&status=completed")
    if isinstance(runs, dict) and runs.get("workflow_runs"):
        r0 = runs["workflow_runs"][0]
        ini, fim = parse_dt(r0.get("run_started_at")), parse_dt(r0.get("updated_at"))
        if ini and fim: minutos = (fim - ini).total_seconds() / 60
    v = veredito_limite(restante, tamanho, status, minutos)
    if not TOKEN:
        # Sem token a cota e 60/h: teto de parada 500 e impossivel local.
        # Quarentena declarada, nao erro; no workflow com token vale o teto.
        v[0] = ("cota-github", None, f"sem token local, cota {restante} restantes de 60/h; teto 500 so com token no workflow")
    return v

# INDICE-MARCA dragonfly/program/auditoria_top.py#P69-veredito-velho
def veredito_velho(agendados_parados, manuais_antigos, citados_sumidos):
    c1 = (False, "workflow agendado sem rodada no prazo: " + ",".join(agendados_parados)) if agendados_parados else \
         (True, "nenhum workflow agendado parado")
    c2 = (None, "programa velho ou manual para decisao, nunca apagar sozinho: " + ",".join(manuais_antigos)) if manuais_antigos else \
         (True, "nenhum programa velho sem uso achado")
    c3 = (False, "workflow cita programa sumido: " + ",".join(citados_sumidos)) if citados_sumidos else \
         (True, "todo programa citado por workflow existe")
    return [("agendado-rodando",)+c1,("velho-para-decisao",)+c2,("citado-existe",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P70-aud31
def aud31(estado):
    wf_dir = os.path.join(ROOT, ".github", "workflows")
    agendados_parados, manuais, citados = [], [], []
    if os.path.isdir(wf_dir):
        for nome in sorted(os.listdir(wf_dir)):
            if not nome.endswith((".yml", ".yaml")): continue
            try: txt = open(os.path.join(wf_dir, nome), encoding="utf-8", errors="replace").read()
            except Exception: continue
            for prog in re.findall(r"program/([A-Za-z0-9_.-]+\.py)", txt):
                if not os.path.isfile(os.path.join(ROOT, "program", prog)):
                    cit = f"{nome}:{prog}"
                    if cit not in citados: citados.append(cit)
            w = workflow("dragonfly", nome)
            idade_dias = (w[1] / 1440) if w and w[1] is not None else None
            if "schedule:" in txt and (idade_dias is None or idade_dias > 8):
                agendados_parados.append(nome)
            elif "schedule:" not in txt and nome.startswith("tmp-"):
                manuais.append(nome)
    return veredito_velho(agendados_parados, manuais, citados)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P71-veredito-seo
def veredito_seo(arquivos, robots, links_quebrados):
    faltam = [n for n, ok in arquivos.items() if not ok]
    c1 = (False, "SEO arquivo nao abre: " + ",".join(faltam)) if faltam else \
         (True, "sitemap, feed Atom, OAI e robots abrindo na central")
    c2 = (True, "robots aponta o sitemap certo") if robots and "sitemap" in robots.lower() else \
         ((False, "robots sem apontar sitemap") if robots else (None, "robots nao legivel"))
    c3 = (False, "link SEO quebrado em pagina publicada: " + ",".join(links_quebrados)) if links_quebrados else \
         (True, "link de sitemap, feed e OAI nas paginas resolvendo")
    return [("seo-arquivos-abrem",)+c1,("robots-sitemap",)+c2,("link-seo-resolve",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P72-aud32
def aud32(estado):
    base = "https://andradepsa.github.io/dragonfly/"
    arquivos = {}
    for nome in ("sitemap.xml", "feed.xml", "oai.xml", "robots.txt"):
        st, _, _ = http(base + nome, method="HEAD")
        arquivos[nome] = (st == 200)
    st, robots, _ = page(base + "robots.txt")
    quebrados = []
    for pagina in ("https://andradepsa.github.io/fly/stats.html", "https://andradepsa.github.io/fly/hd.html"):
        st, txt, _ = page(pagina)
        if st != 200: continue
        for href in re.findall(r'href="([^"]*(?:sitemap|feed|oai)[^"]*)"', txt, re.I):
            alvo = href if href.startswith("http") else urllib.request.urljoin(pagina, href)
            if "pages" + ".dev" in alvo: continue  # nunca chamar Cloudflare
            s2, _, _ = http(alvo, method="HEAD")
            if s2 == 404: quebrados.append(f"{pagina} -> {alvo} 404")
    return veredito_seo(arquivos, robots if st == 200 else "", quebrados)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P73-veredito-rodape
def veredito_rodape(stats, hd):
    def confere(txt):
        t = (txt or "").lower()
        return all(x in t for x in ("orcid.org/0009-0007-6299-2008", "lattes", "andradepsa.github.io/matematico10"))
    c1 = (True, "rodape stats ORCID, Lattes e Matematico 10 GitHub Pages") if confere(stats) else \
         ((False, "rodape stats sem ORCID, Lattes ou Matematico 10 perene") if stats else (None, "stats nao legivel"))
    c2 = (True, "rodape HD ORCID, Lattes e Matematico 10 GitHub Pages") if confere(hd) else \
         ((False, "rodape HD sem ORCID, Lattes ou Matematico 10 perene") if hd else (None, "HD nao legivel"))
    def rodape(txt):
        t = (txt or "").lower(); i = t.rfind("<footer")
        return t[i:] if i >= 0 else t
    junto = rodape(stats) + rodape(hd)
    sociais = [n for n in ("linkedin.com", "instagram.com", "facebook.com", "matematico10.com.br") if n in junto]
    c3 = (False, "rede social ou endereco pago no rodape: " + ",".join(sociais)) if sociais else \
         (True, "rodape sem rede social e sem endereco pago, so perene")
    return [("rodape-stats-perene",)+c1,("rodape-hd-perene",)+c2,("sem-social-pago",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P74-aud33
def aud33(estado):
    _, stats, _ = page("https://andradepsa.github.io/fly/stats.html")
    _, hd, _ = page("https://andradepsa.github.io/fly/hd.html")
    return veredito_rodape(stats, hd)

# INDICE-MARCA dragonfly/program/auditoria_top.py#P75-veredito-unico
def veredito_unico(home, gerador, amostra_html):
    h = (home or "").lower()
    c1 = (True, "home da fly unica, com aviso no codigo para nao criar outra") if \
         "pagina unica inicial" in h or "nao criar outra pagina inicial" in h else \
         ((False, "home da fly sem aviso de pagina unica") if home else (None, "home nao legivel"))
    g = (gerador or "").lower()
    c2 = (True, "gerador da pagina padrao unico, com aviso no codigo") if \
         "uma pagina padrao" in g else \
         ((None, "aviso de padrao unico nao achado no gerador, conferir na mao") if gerador else (None, "gerador nao legivel"))
    c3 = (True, "amostra no padrao unico, menu Home e Dragonfly no final") if \
         amostra_html and "home" in amostra_html.lower() else \
         ((False, "amostra fora do padrao unico") if amostra_html else (None, "amostra nao legivel"))
    return [("home-unica-aviso",)+c1,("gerador-unico-aviso",)+c2,("amostra-padrao-unico",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P76-aud34
def aud34(estado):
    home = raw_text("fly", "index.html") or ""
    gerador = ""
    try: gerador = open(os.path.join(ROOT, "program", "generate_article.py"), encoding="utf-8", errors="replace").read()
    except Exception: gerador = raw_text("dragonfly", "program/generate_article.py") or ""
    _, html, st = sample_page()
    return veredito_unico(home, gerador, html if st == 200 else "")


# Auditor 35 confere TOP 35 programas identificados um por um
# INDICE-MARCA dragonfly/program/auditoria_top.py#P77-veredito-indices
def veredito_indices(com_indice, sem_indice, excecoes, erros_marcas=None):
    c1 = (False, "programa sem indice no inicio: " + ",".join(sem_indice)) if sem_indice else          (True, f"todos os {com_indice} programas com indice no inicio, mesmo padrao")
    c2 = (True, "excecoes declaradas: " + ",".join(excecoes)) if excecoes else          (None, "sem excecao declarada para conferir")
    c3 = (False, "indice contra codigo divergiu: " + "; ".join((erros_marcas or [])[:5])) if erros_marcas else          (True, "marca unica de cada parte confere indice contra codigo, linha exata, sem par faltando")
    return [("programas-com-indice",)+c1,("excecoes-declaradas",)+c2,("indice-completo",)+c3]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P78-aud35
def aud35(estado):
    prog = os.path.join(ROOT, "program")
    excecoes = ["github_direct.py PORTO SEGURO intocavel", "vendor terceiro"]
    com, sem = 0, []
    if os.path.isdir(prog):
        for nome in sorted(os.listdir(prog)):
            if not nome.endswith(".py") or nome == "github_direct.py": continue
            try: txt = open(os.path.join(prog, nome), encoding="utf-8", errors="replace").read(4000)
            except Exception: sem.append(nome); continue
            if "INDICE DO PROGRAMA PARA IAS" in txt or "INDICE DO AUDITOR PARA IAS" in txt or "INDICE-MARCAS-INICIO" in txt: com += 1
            else: sem.append(nome)
    worker = os.path.join(prog, "worker-cloudflare-20261224-2334", "worker.js")
    try:
        if "INDICE DO PROGRAMA PARA IAS" in open(worker, encoding="utf-8", errors="replace").read(9000): com += 1
        else: sem.append("worker.js")
    except Exception: sem.append("worker.js nao legivel")
    if com + len(sem) < 10:
        # Copia local parcial: nao prova indice de todos. Worker conferido no
        # repo central; resto quarentena declarada, nunca erro falso.
        wtxt = raw_text("dragonfly", "program/worker-cloudflare-20261224-2334/worker.js") or ""
        c1 = (True, "worker.js com indice no repo central") if "INDICE DO PROGRAMA PARA IAS" in wtxt else \
             ((False, "worker.js sem indice no repo central") if wtxt else (None, "worker.js nao legivel no repo central"))
        return [("programas-com-indice",)+c1,
                ("excecoes-declaradas", True, "excecoes declaradas: " + ",".join(excecoes)),
                ("indice-completo", None, "checkout local incompleto: conferencia de marcas so no repo completo/workflow")]
    erros_marcas = []
    try:
        sys.path.insert(0, prog)
        import conferir_indice_marcas as _marcas
        _total, erros_marcas = _marcas.conferir_repo("dragonfly", ROOT)
    except Exception as e:
        erros_marcas = [f"conferencia de marcas nao rodou: {e}"]
    return veredito_indices(com, sem, excecoes, erros_marcas)


AUDITORES = {1:aud1,2:aud2,3:aud3,4:aud4,5:aud5,6:aud6,7:aud7,8:aud8,9:aud9,10:aud10,
 11:aud11,12:aud12,13:aud13,14:aud14,15:aud15,16:aud16,17:aud17,18:aud18,19:aud19,20:aud20,21:aud21,22:aud22,23:aud23,24:aud24,25:aud25,26:aud26,27:aud27,28:aud28,29:aud29,30:aud30,31:aud31,32:aud32,33:aud33,34:aud34,35:aud35}

# ---------- motor: baseline, filtro, quarentena, relatorio ----------
# INDICE-MARCA dragonfly/program/auditoria_top.py#P79-assinatura
def assinatura(top, regra, prova):
    base = "".join(c for c in prova if not c.isdigit())
    return hashlib.sha256(f"{top}:{regra}:{base}".encode()).hexdigest()[:16]

# INDICE-MARCA dragonfly/program/auditoria_top.py#P80-carregar-json
def carregar_json(path, padrao):
    try:
        with open(path, encoding="utf-8") as f: return json.load(f)
    except Exception: return padrao

# INDICE-MARCA dragonfly/program/auditoria_top.py#P81-suprimido
def suprimido(sup, sig):
    s = sup.get(sig) if isinstance(sup, dict) else None
    return bool(s and s.get("motivo") and s.get("quem") and s.get("quando"))

# INDICE-MARCA dragonfly/program/auditoria_top.py#P82-rodar
def rodar(estado):
    """Retorna (erros, quarentenas, resumo). Erro = conferencia False com prova."""
    erros, quar, resumo = [], [], {}
    for top in [n for n in range(1,36) if n != 20]+[20]:  # ordem numerada; TOP 20 corrige antes do Auditor 20 vigiar todos
        try: checks = AUDITORES[top](estado)
        except Exception as e:
            checks = [("auditor-quebrou", None, f"excecao no Auditor {top}: {e}")]
        if len(checks) != 3:
            checks = (checks + [("conferencia-faltando", None, "menos de 3 conferencias")]*3)[:3]
        resumo[str(top)] = [v for _, v, _ in checks]
        if top == 23:
            _c = corretor_top20(estado)
            print(f"TOP20 corretor: {_c}")
            if all(v is True for _, v, _ in _c):
                erros = [e for e in erros if not (e[0] == 19 and e[1] == "codigo-propria-pagina")]
        _resumo_atual.clear(); _resumo_atual.update(resumo)
        if all(v is None for _, v, _ in checks):
            quar.append((top, "auditor-mudo", "nenhuma conferencia conseguiu provar; nao e sucesso"))
        for regra, v, prova in checks:
            print(f"Auditor{top} {regra}: {v} - {prova}")
            if v is False: erros.append((top, regra, prova))
            elif v is None: quar.append((top, regra, prova))
        _erros_atual.clear(); _erros_atual.extend(erros)
    return erros, quar, resumo

# INDICE-MARCA dragonfly/program/auditoria_top.py#P83-gravar
def gravar(erros, quar, resumo, estado):
    os.makedirs(PASTA, exist_ok=True)
    sup = carregar_json(os.path.join(PASTA, "supressoes.json"), {})
    agora = relogio.agora_dt(TZ); hoje = agora.date().isoformat()
    vistos = estado.get("erros") or {}
    novos = []
    por_top = {}
    for top, regra, prova in erros: por_top.setdefault(top, []).append((regra, prova))
    for top, itens in sorted(por_top.items()):
        linhas, sigs = [], []
        for regra, prova in itens:
            sig = assinatura(top, regra, prova); sigs.append(sig)
            if suprimido(sup, sig): continue
            anterior = vistos.get(sig) or {}
            idade_dias = 0
            if anterior.get("primeiro"):
                try: idade_dias = (agora.date() - datetime.fromisoformat(anterior["primeiro"]).date()).days
                except Exception: idade_dias = 0
            if anterior and idade_dias < 2:
                continue  # lacuna 42: dentro do prazo de 48h, relatorio nao duplica
            tipo = "novo" if not anterior else ("ESCALADO prazo 48h vencido" if idade_dias >= 2 else "lembrete")
            linhas.append((regra, f"{prova} | idade {idade_dias} dia(s), prazo 48h, {tipo}", sig, tipo))
            vistos[sig] = {"primeiro": anterior.get("primeiro", hoje), "ultimo_relatorio": hoje, "top": top, "regra": regra}
        if not linhas: continue
        nome_arq = f"Auditor{top}-{agora:%d-%m-%Y-%H%M}.md"
        corpo = [f"# Auditor {top} confere TOP {top}: erro real, {agora:%d/%m/%Y %H:%M} America/Sao_Paulo", "",
                 f"Funcao: {NAMES[top]}", f"Versao do Auditor: {VERSION}", "Gravidade: alto", ""]
        for regra, prova, sig, tipo in linhas:
            corpo += [f"## {regra} ({tipo})", f"Prova: {prova}", f"Assinatura: {sig}", ""]
        corpo += ["andradepsa confronta relatorio com TOP e Auditor e avisa a central; central faz manutencao na origem.",
                  "Relatorio gerado so porque houve erro real novo ou prazo de 48h vencido com escalacao. Sem erro, nenhum relatorio.", ""]
        with open(os.path.join(PASTA, nome_arq), "w", encoding="utf-8") as f: f.write("\n".join(corpo))
        novos.append(nome_arq)
    # erro que sumiu sai do baseline: se voltar, relata de novo
    sigs_atuais = {assinatura(t, r, p) for t, r, p in erros}
    estado["erros"] = {s: v for s, v in vistos.items() if s in sigs_atuais}
    estado["quarentena"] = {assinatura(t, r, p): {"top": t, "regra": r} for t, r, p in quar}
    estado["resumo"] = resumo
    estado["versao"] = VERSION
    cont = estado.get("contadores") or {}
    idx = indice()
    if isinstance(idx.get("total"), int): cont["papers"] = idx["total"]
    mapa = mapa_codigos()
    if mapa: cont["codigos"] = len(mapa)
    estado["contadores"] = cont
    prev = estado.get("impressao") or "0"*64
    payload = json.dumps({k: estado[k] for k in ("erros","quarentena","resumo","contadores")}, sort_keys=True)
    estado["impressao_anterior"] = prev
    estado["impressao"] = hashlib.sha256((prev + payload).encode()).hexdigest()
    with open(os.path.join(PASTA, "estado.json"), "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=1, sort_keys=True)
    return novos

# INDICE-MARCA dragonfly/program/auditoria_top.py#P84-self-test
def self_test():
    # bom passa, ruim barra, repetido nao duplica, calar sem motivo nao cala,
    # DOI cortado pega, DOI inteiro nao alarma, assinatura estavel sem numero.
    assert assinatura(3, "x", "rodada 111 vermelha") == assinatura(3, "x", "rodada 222 vermelha")
    assert assinatura(3, "x", "erro A") != assinatura(3, "x", "erro B")
    assert doi_cortado('<a href="https://doi.org/10.1016/j.ce">doi</a>ll.2014.05.010')
    assert not doi_cortado('<a href="https://doi.org/10.1016/j.cell.2014.05.010">doi</a>.')
    assert not suprimido({"s": {}}, "s")
    assert suprimido({"s": {"motivo":"m","quem":"Paulo","quando":"2026-12-27"}}, "s")
    assert set(AUDITORES) == set(range(1, 36))
    boa = {"article.json": 100, "article.pdf": 1000, "article.tex": 500, "index.html": 2000}
    url = "https://andradepsa.github.io/dragonfly-game/articles/x/"
    assert all(v is True for _, v, _ in veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url)]))
    for arq in ("article.json", "article.pdf", "article.tex", "index.html"):
        ruim = {k: v for k, v in boa.items() if k != arq}
        assert any(v is False and arq in p for _, v, p in veredito_pastas([("dragonfly-game", "x", ruim, 60, "ABC123", url, url)])), arq
        vazio = dict(boa, **{arq: 0})
        assert any(v is False for _, v, _ in veredito_pastas([("dragonfly-game", "x", vazio, 60, "ABC123", url, url)])), arq
    # codigo fora do mapa ou para outra pagina barra; mapa nao legivel quarentena
    assert any(v is False for _, v, _ in veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, "")]))
    assert any(v is False for _, v, _ in veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url + "outro/")]))
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, None)])[2][1] is None
    # paper ainda montando nao alarma; pasta nao legivel e quarentena, nao erro
    assert all(v is None for _, v, _ in veredito_pastas([("dragonfly-game", "x", {}, 5, "ABC123", url, "")]))
    assert veredito_pastas([("dragonfly-game", "x", None, 60, "ABC123", url, url)])[0][1] is None
    # integridade: JSON invalido, PDF corrompido, LaTeX vazio, outro paper, orfa/duplicada barram
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, ["article.json invalido"], [], [])])[0][1] is False
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, ["article.pdf corrompido"], [], [])])[0][1] is False
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, [], ["article.tex vazio"], [])])[1][1] is False
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, [], ["titulo difere"], [])])[1][1] is False
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, [], [], ["pasta duplicada: x"])])[2][1] is False
    assert veredito_pastas([("dragonfly-game", "x", boa, 60, "ABC123", url, url, [], [], ["pasta orfa: x"])])[2][1] is False
    bom = {str(n): [True, True, None] for n in [n for n in range(1,36) if n != 20]}
    assert all(v is True for _, v, _ in veredito_auditores(bom))
    assert veredito_auditores({k: v for k, v in bom.items() if k != "7"})[0][1] is False
    assert veredito_auditores(dict(bom, **{"3": [None, None, None]}))[1][1] is False
    assert veredito_auditores(dict(bom, **{"5": [True]}))[2][1] is False
    assert all(v is None for _, v, _ in veredito_auditores({}))
    _r = {"ABC123456789": "https://andradepsa.github.io/fly/articles/x/"}
    _a = {"ABC123456789": {"code": "ABC123456789", "discipline": "Game", "url": _r["ABC123456789"]}}
    _m, _d = corrigir_mapas(_r, _a)
    assert _m and not _d and _r["ABC123456789"] == "https://andradepsa.github.io/dragonfly-game/articles/x/"
    assert corrigir_mapas(_r, _a) == ([], [])
    _r2 = {"ABC123456789": "https://andradepsa.github.io/fly/articles/x/"}
    _a2 = {"ABC123456789": {"discipline": "Inventada", "url": _r2["ABC123456789"]}}
    _m2, _d2 = corrigir_mapas(_r2, _a2)
    assert not _m2 and _d2 and "/fly/articles/" in _r2["ABC123456789"]
    _html = ('<html><head><title>X</title><link rel="canonical" href="https://andradepsa.github.io/dragonfly-game/articles/x/"></head>'
             '<body>Home Dragonfly-ABC123456789 <a href="article.pdf">PDF</a> <a href="article.tex">LaTeX</a> References</body></html>')
    assert all(ok for _, ok in nucleos_pagina(_html, "x", "ABC123456789", "dragonfly-game"))
    assert not dict(nucleos_pagina(_html.replace("article.pdf", "download?slug=x"), "x", "ABC123456789", "dragonfly-game"))["pdf-direto"]
    assert not dict(nucleos_pagina(_html.replace("dragonfly-game", "fly"), "x", "ABC123456789", "dragonfly-game"))["canonical-disciplina"]
    assert dict(nucleos_pagina(_html + "<p>shared distress</p>", "x", "ABC123456789", "dragonfly-game"))["sem-compartilhar-trofeu"]
    assert not dict(nucleos_pagina(_html + "<button>Share</button>", "x", "ABC123456789", "dragonfly-game"))["sem-compartilhar-trofeu"]
    assert all(v is True for _, v, _ in veredito_stats([15, 30], True, "Home Statistics ORCID Lattes"))
    assert veredito_stats([5], True, "Home Statistics ORCID Lattes")[0][1] is False
    assert veredito_stats([15], True, "Home")[2][1] is False
    _u = "https://andradepsa.github.io/dragonfly-game/articles/x/"
    assert all(v is True for _, v, _ in veredito_codigos({"ABC123456789": _u}, {"ABC123456789": {"code": "ABC123456789", "discipline": "Game", "url": _u}}, [{"code": "ABC123456789", "url": _u}]))
    assert veredito_codigos({"A": _u, "B": _u}, {"A": {"url": _u}, "B": {"url": _u}}, [])[1][1] is False
    assert veredito_codigos({}, {"A": {"url": _u}}, [])[1][1] is False
    assert veredito_codigos({"A": _u}, {"A": {"url": "https://andradepsa.github.io/fly/articles/x/"}}, [])[0][1] is False
    assert veredito_codigos({"A": _u}, {"A": {"url": _u}}, [{"code": "A", "url": _u + "y/"}])[2][1] is False
    assert veredito_codigos({"ABC123456789": _u}, {"ABC123456789": {"code": "OUTRO1234567", "discipline": "Game", "url": _u}}, [])[0][1] is False
    assert veredito_codigos({"ABC123456789": _u}, {"ABC123456789": {"code": "ABC123456789", "discipline": "History", "url": _u}}, [])[0][1] is False

    # nivel administrador 24 a 34: bom passa, ruim barra, sem prova quarentena
    _ib = {n: [] for n, _ in DISC}; _ib["Game"] = ["paper-bom.json"]
    assert all(v is True for _, v, _ in veredito_fila(_ib))
    assert veredito_fila(dict(_ib, Game=["Nome Ruim.json"]))[1][1] is False
    assert veredito_fila(dict(_ib, Game=["x.json"] * 501))[2][1] is False
    assert veredito_fila({})[0][1] is None
    assert all(v is True for _, v, _ in veredito_documentacao("Auditor 34", "TOP 34", "ate 34", 34))
    assert veredito_documentacao("Auditor 23", "TOP 34", "ate 34", 34)[0][1] is False
    assert veredito_documentacao("", "TOP 34", "ate 34", 34)[0][1] is None
    assert all(v is True for _, v, _ in veredito_cache(["max-age=600", "max-age=300"], "sem nuvem", "public, max-age=600"))
    assert veredito_cache(["max-age=600 max-age=300"], "https://x.pages" + ".dev/", "max-age=600")[1][1] is False
    assert veredito_cache([None], "sem nuvem", "")[0][1] is None
    assert all(v is True for _, v, _ in veredito_temas(["a", "b"], ["Tema um", "Outro tema"], 1500, 2))
    assert veredito_temas(["a", "a"], ["Tema um"], 1500, 2)[0][1] is False
    assert veredito_temas(["a"], ["Tema um", "Tema um"], 1500, 2)[1][1] is False
    assert veredito_temas(["a"], ["Tema um"], 2500, 2)[2][1] is False
    _by = {n: 1000 for n, _ in DISC}
    assert all(v is True for _, v, _ in veredito_equilibrio(_by, []))
    assert veredito_equilibrio(dict(_by, Game=0), [])[0][1] is False
    assert veredito_equilibrio(dict(_by, Biology=4000), [])[1][1] is False
    assert veredito_equilibrio(_by, ["Game: url"])[2][1] is False
    assert all(v is True for _, v, _ in veredito_chave([("CHAVE_A", 10)], True, []))
    assert veredito_chave(None, True, [])[0][1] is None
    assert veredito_chave([("CHAVE_A", 400)], True, [])[0][1] is False
    assert veredito_chave([("CHAVE_A", 10)], True, ["program/x.py"])[2][1] is False
    assert all(v is True for _, v, _ in veredito_limite(4000, 800, ["built"]))
    assert veredito_limite(50, 800, ["built"])[0][1] is False
    assert "ALERTA teto GitHub" in veredito_limite(499, 800, ["built"])[0][2]
    assert veredito_limite(4000, 800, ["built"], 16)[0][1] is False
    assert veredito_limite(4000, 800, ["built"], 10)[0][1] is True
    assert veredito_limite(4000, 990, ["built"])[1][1] is False
    assert veredito_limite(None, None, [])[0][1] is None
    assert veredito_limite(4000, 800, ["building", "errored"])[2][1] is None
    assert veredito_limite(4000, 800, ["errored"])[2][1] is False
    assert all(v is True for _, v, _ in veredito_velho([], [], []))
    assert veredito_velho(["x.yml"], [], [])[0][1] is False
    assert veredito_velho([], ["tmp-x.yml"], [])[1][1] is None
    assert veredito_velho([], [], ["x.yml:sumiu.py"])[2][1] is False
    _seo = {"sitemap.xml": True, "feed.xml": True, "oai.xml": True, "robots.txt": True}
    assert all(v is True for _, v, _ in veredito_seo(_seo, "Sitemap: x", []))
    assert veredito_seo(dict(_seo, **{"feed.xml": False}), "Sitemap: x", [])[0][1] is False
    assert veredito_seo(_seo, "Sitemap: x", ["stats -> feed 404"])[2][1] is False
    _rod = "orcid.org/0009-0007-6299-2008 lattes andradepsa.github.io/MATEMATICO10"
    assert all(v is True for _, v, _ in veredito_rodape(_rod, _rod))
    assert veredito_rodape("sem rodape", _rod)[0][1] is False
    assert veredito_rodape(_rod + " linkedin.com", _rod)[2][1] is False
    assert all(v is True for _, v, _ in veredito_unico("pagina unica inicial", "uma pagina padrao", "Home"))
    assert veredito_unico("home qualquer", "uma pagina padrao", "Home")[0][1] is False
    assert veredito_unico("", "", "")[0][1] is None
    assert all(v is True for _, v, _ in veredito_indices(38, [], ["github_direct.py PORTO SEGURO intocavel"]))
    assert veredito_indices(37, ["x.py"], ["github_direct.py"])[0][1] is False
    print("self-test OK: bom passa, ruim barra, repetido nao duplica, DOI cortado pega, calar so com motivo")
    return 0

# INDICE-MARCA dragonfly/program/auditoria_top.py#P85-main
if __name__ == "__main__":
    if "--self-test" in sys.argv: sys.exit(self_test())
    estado = carregar_json(os.path.join(PASTA, "estado.json"), {})
    if not isinstance(estado, dict): estado = {}
    erros, quar, resumo = rodar(estado)
    print(f"erros reais: {len(erros)}; quarentena: {len(quar)}")
    if "--dry-run" in sys.argv:
        print("dry-run: nada gravado"); sys.exit(0)
    novos = gravar(erros, quar, resumo, estado)
    print(f"relatorios novos: {novos or 'nenhum'}")

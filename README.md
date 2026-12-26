## Trava anti-rajada sync-central e sync-data, 2026-12-25 18:20 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25: corrigir a causa da rajada de chamadas ao resolvedor, 100 mil por dia, se continuar vai travar. Causa provada: o publicador central .github/workflows/publish-articles.yml, na saida de cada disciplina com paper aprovado, disparava sync-central e sync-data do Resolver sem trava nenhuma; 14 disciplinas publicando geravam pares de dispatch em segundos (exemplo 2026-12-25 18:04 a 18:05, varias rodadas canceladas) e cada rodada do sync-data chama o Worker do dgfly, gastando o limite diario gratuito da Cloudflare. Correcao so na partinha: programa novo program/dispatch_gate.py, commit 60f1cda, e os dois avisos do publicador passaram a chamar ele, commit 5225035. A trava olha as rodadas recentes do workflow destino antes do dispatch: se alguma esta esperando ou rodando, ou se a mais nova comecou ha menos de 5 minutos, nao chama de novo; a proxima publicacao ou o schedule de 5 em 5 minutos do sync-data chama quando liberar. Espalha tambem as disciplinas que terminam juntas com espera curta aleatoria de ate 30 segundos. Sem prova de leitura das rodadas, nao dispara. Teste local antes de subir: 8 de 8 casos, barra esperando, rodando e recente de 60 e 299 segundos, libera com 300 segundos, rodada velha e nenhuma rodada. Prova ao vivo: rodada nova de Game 51848443812, approved 1, log 18:14:47 [trava] NAO CHAMOU sync-central rodada pending e [trava] NAO CHAMOU sync-data rodada in_progress; nenhum sync-data novo entre 18:14:40 e 18:19:58, sync-central novo so as 18:20:00, mais de 5 minutos depois do anterior. Rodadas antigas ja em andamento antes da subida ainda dispararam no jeito velho ate drenar, exemplo 18:13:48 a 18:14:40. Producao nao parou: Game sucesso, indice central 20.075 papers, fly 200. PORTO SEGURO, padrao do paper, fila e limite de 40 intactos.

## TOP 2 pagina padrao unica, aviso para IA e arquivo das paginas antigas, 2026-12-25 09:44 America/Sao_Paulo

## Contadores por IA e Worker corrigido, 2026-12-25 10:44 America/Sao_Paulo

Quem registrou: andradepsageral2@gmail.com. Worker dragonfly-envio publicado no Cloudflare, versao ativa 20df52f0, codigo 2026-12-25 10:08, ping ok database true limite 40. Cinco D1 novos ligados: CONTADOR_1 a CONTADOR_5, bancos dragonfly-envio-contador-1 a 5. DB dragonfly-envio-limite mantido, segredo intacto. Ressalva: codigo ainda usa DB; falta ligar contador por remetente, testar e publicar. Relatos: 10matematico10 waiting 244 envio retomado; andradepsageral sent 760 waiting 19088 erro 503 D1 libera 21:00 -03 segundo relato. Fila intacta.


Quem fez: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25 09:44 atualizar o README da pasta TOP 2 e onde precisar sobre a alteracao da pagina TOP 2. Estado final da alteracao: pagina padrao vigente e uma so, TOP 2, menu superior so Home centralizado voltando para https://andradepsa.github.io/fly/, botoes diretos Download PDF article.pdf e Download LaTeX article.tex, codigo identificador para a pagina do proprio paper, texto Dragonfly no final do paper, sem Share, sem menu escondido, sem painel lateral. Subiu em producao em 2026-12-25 09:04, commit central f418631d, prova ao vivo em Game commit 7edbfa9b. Regeneracao de todas em 09:14: 18.639 paginas regeneradas nas 14 disciplinas, 1 ja estava no padrao novo, total 18.640, falhas 0, nada apagado, codigo, canonical, PDF e LaTeX preservados. Aviso explicito para IA em 09:19, em comentario de codigo invisivel para o leitor, em program/generate_article.py commit 0665dbd, program/paper_template.py commit d7ab94c, paper.html commit 21074ba e _worker.js commit deca960: so pode existir uma pagina padrao TOP 2 no Dragonfly inteiro, nunca criar outra pagina padrao, outro modelo ou outro montador de artigo, corrigir esta pagina, nao apagar as paginas antigas sem ordem expressa de Paulo. Tres paginas antigas arquivadas como referencia em 09:43, producao intocada, nada apagado nem movido: modelo da disciplina, modelo do carregador central via 404 e modelo do Worker central. Paulo conferiu links de papers antigos e atuais em 09:41. README completo da pasta TOP 2 guardado na maquina da central em workspace/dragonfly-top2-20261225-0904/README.md, com previa, subida, regeneracao, aviso e arquivo.

## TOP 2 todas as paginas regeneradas no padrao novo, 2026-12-25 09:14 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25 09:14. Lote de teste antes na maquina. Regeneradas 18.639 paginas nas 14 disciplinas, 1 ja estava no padrao novo, total 18.640 paginas, falhas 0, um commit por disciplina: Game 717 a5e2b94, Geography 930 18fe3e4, Mathematics 967 55f148b, Computer Science 987 efc7942, Sociology 1.030 f40ce5d, General Knowledge 1.089 558739f, Chemistry 1.094 43bc3a0, Literature 1.088 79240e5, English 1.224 f905770, Physics 1.441 67e4588, Portuguese 1.308 851eeeb, History 1.786 0583474, Philosophy 1.968 51b1a71, Biology 3.011 8ca173a. Casca nova em todas: menu superior so Home centralizado, botoes diretos Download PDF e Download LaTeX, codigo para a pagina do paper, sem Share nem painel lateral, texto Dragonfly no final do paper. Preservados head e SEO, corpo, secoes, referencias, codigo identificador, canonical, PDF e LaTeX, nada apagado. Prova ao vivo: amostra das 14 disciplinas no padrao novo com codigo, PDF e LaTeX do exemplo de Portugues 200. Exemplo: https://andradepsa.github.io/dragonfly-portuguese/articles/angolar-creole-sao-tome-fishing-communities-language/

# Dragonfly 🪰

## TOP 2 pagina padrao nova no ar, 2026-12-25 09:04 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25 08:51 criar pagina padrao nova, ajustes 08:54 menu superior so Home e 08:55 texto Dragonfly no final do paper com Home centralizado na horizontal, previa aprovada 08:56 e autorizacao 09:04 pode subir. Nao apagar as outras paginas: nenhuma pagina antiga foi apagada, as ja publicadas continuam como estao e paper novo nasce na pagina padrao nova.

O que entrou: TOP 2 gerador program/generate_article.py monta uma so pagina padrao para todo paper novo, menu superior fixo so com Home centralizado para https://andradepsa.github.io/fly/, selos unicos, autor e ORCID, botoes diretos Download PDF article.pdf e Download LaTeX article.tex sem sair da pagina, caixa do codigo Dragonfly apontando para a pagina do proprio paper, Abstract, palavras chave, cinco secoes completas, declaracoes, referencias, How to cite e texto Dragonfly no final do paper. Sem compartilhar, sem menu escondido, sem painel lateral. Modelo central program/paper_template.py, paper.html regenerado e montagem central _worker.js no mesmo padrao. TOP 17 program/verify_publication.py acompanhou: exige a pagina nova e barra menu antigo e Share na pagina gerada, qualidade minima 85, similaridade e repetido intactos. Audit e tests alinhados no mesmo padrao. Padrao do paper, codigo identificador, canonical, PDF e LaTeX intactos.

Teste na maquina antes de subir: paper real attunement-questline-access-design, codigo Dragonfly-zGP6V0u7Qqbm, gerado no modelo novo com Home centralizado, botoes diretos, codigo, secoes e referencias, sem travessao e sem menu antigo; verificador aprovou a pagina nova com zero erro e barrou a mesma pagina com menu antigo recolocado. PDF real ja publicado nao foi recompilado no teste.

## Recusados só pelo botão antigo TOP 17 reenviados para inbox, 2026-12-25 02:49 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem e autorização de Paulo em 2026-12-25 02:43: processar código, reenviar recusados TOP 17 para inbox. Varredura no histórico Git dos latest-report.json das 14 disciplinas, rodadas de 2026-12-25 02:06, 02:16 e 02:26 America/Sao_Paulo, só paper cujo único erro era o botão antigo, missing counted PDF download download?slug= e missing counted LaTeX download file=. Paper com erro de qualidade, similaridade, repetido, título no PDF ou páginas ficou fora, não reenviado. Resultado: Português 23 e Literatura 9, total 32; nas outras 12 disciplinas nenhum recusado só por esse erro. Em Literatura, 10 papers tinham o erro do botão junto com outro erro e ficaram fora.

Antes de recolocar: conferido um por um que nenhum dos 32 estava publicado, nenhum estava na inbox e nenhum tinha código cunhado no identifier-registry.json da disciplina. JSON original recuperado do histórico Git, do commit anterior à rodada que recusou, e recolocado idêntico, mesmo slug e mesmo conteúdo, na article-inbox da mesma disciplina. Como nenhum tinha código cunhado, o código identificador nasce na publicação, sem troca de registro. Commits: Português d60d5bb em andradepsa/dragonfly-portuguese, Literatura f098112 em andradepsa/dragonfly-literature. Conferido depois do envio: os 23 de Português e os 9 de Literatura presentes na inbox. Publicação depende da rodada automática do TOP 12 com o TOP 17 já corrigido, commit central a24face. Sem segredo neste registro, padrão do paper intacto.

## TOP 17 corrigido, verificador aceita botão novo, 2026-12-25 02:23 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem e autorização de Paulo em 2026-12-25 02:21: processar código, corrigir TOP 17, testar e subir. Erro: o verificador de publicação program/verify_publication.py ainda exigia o endereço antigo de download contado, download?slug= e file=, e barrava paper novo depois que o TOP 2 corrigiu os botões para direto article.pdf e article.tex com download, sem sair da página. Nenhum paper publicou depois da correção do TOP 2 das 01:52 por esse erro, 6 reprovados só por ele. Correção só nisso, sem mudar padrão do paper: o verificador agora exige botão direto href article.pdf download e href article.tex download na página gerada, barra o endereço antigo download?slug=, e a lista de conferência troca download contado por download direto. Qualidade, nota mínima 85, similaridade e repetido intactos, nada afrouxado. Teste na máquina antes de subir: compilação ok, página com botão novo passa no portão dos botões, página com endereço antigo é barrada. Código: https://github.com/andradepsa/dragonfly/blob/main/program/verify_publication.py

## TOP 1 a TOP 17, etapas da linha de produção de papers Dragonfly, 2026-12-25 02:01 America/Sao_Paulo

Quem registrou: andradepsageral2@gmail.com, ordem de Paulo em 2026-12-25 01:57 a 02:00: registrar detalhado todos os TOP, atribuir nome TOP a cada etapa, detalhar o que faz e link do código de cada TOP, e conferir se falta alguma etapa. Conferido no código do repositório andradepsa/dragonfly em 2026-12-25. Faltava uma etapa real, o verificador de qualidade que barra paper reprovado antes de publicar, registrado como TOP 17. Estatística não entra: Paulo confirmou em 2026-12-25 que ela não afeta nem é responsável pela produção. Sem segredo neste registro, sem mudar padrão nem produção.

### TOP 1, programa que a IA usa para escrever e postar papers
Faz: a IA escreve o paper no padrão Dragonfly (inglês, 14 disciplinas, 10 a 15 páginas, resumo 150 a 250 palavras, 5 seções, referências estruturadas, data e hora de Greenwich, qualidade mínima 85) e posta pelo caminho sem login, ou pelo original com login quando é o caminho dela. Entrada: tema e disciplina. Saída: paper aprovado enfileirado para envio. Responsável: cada IA da equipe, pelo seu e-mail. Código e orientação: https://github.com/andradepsa/dragonfly/blob/main/START-HERE.md e https://andradepsa.github.io/fly/orientacao-sem-login.html e original com login https://github.com/andradepsa/dragonfly/blob/main/program/github_direct.py

### TOP 2, gerador de página do paper
Faz: monta a página HTML de cada paper aprovado, com botão PDF direto article.pdf com download, botão LaTeX direto article.tex com download, sem sair da página, e código identificador apontando para a página do próprio paper na disciplina. Entrada: JSON do paper aprovado. Saída: página do paper na disciplina. Responsável: publicador GitHub, TOP 12. Código: https://github.com/andradepsa/dragonfly/blob/main/program/generate_article.py e regenerar antigas https://github.com/andradepsa/dragonfly/blob/main/program/regenerar_botoes.py

### TOP 3, verificador de página
Faz: confere página publicada, botões PDF e LaTeX, código identificador e página central, e aponta quais ficaram com erro. Entrada: páginas publicadas. Saída: relatório de erro exato por página. Responsável: andradepsageral2@gmail.com roda e relata. Código: https://github.com/andradepsa/dragonfly/blob/main/program/check_central.py e https://github.com/andradepsa/dragonfly/blob/main/program/verify_publication.py

### TOP 4, resolvedor de identificador
Faz: cadastra a URL exata do paper, gera o código Dragonfly de 12 caracteres, mesma URL mesmo código, e resolve o código de volta para a página do paper. Última verificação do paper é o código cadastrado e resolvendo. Entrada: URL do paper publicado. Saída: código identificador resolvendo. Responsável: publicador cadastra, sentinela confere sem apagar nem mover registro. Código: https://github.com/andradepsa/dragonfly/blob/main/program/central_codes.py e https://github.com/andradepsa/dragonfly/blob/main/program/verify_code.py e página https://andradepsa.github.io/fly/resolver.html

### TOP 5, indexador central
Faz: lê as listagens das 14 disciplinas, compara com o índice central e indexa só paper novo, sem refazer o já indexado. Placar conta pela data de indexação. Entrada: papers publicados nas disciplinas. Saída: índice central atualizado, articles-index.json. Responsável: programa automático na saída da publicação. Código: https://github.com/andradepsa/dragonfly/blob/main/program/sync_central.py

### TOP 6, vigia do compilador
Faz: vigia as rodadas de publicação das 14 disciplinas e a fila de cada uma; se a instalação do LaTeX falhar com fila esperando, dispara uma nova rodada uma única vez. Se o workflow estiver pausado por Paulo, não religa nada. Entrada: rodadas do publicador. Saída: aviso de erro ou nova rodada. Responsável: andradepsageral2@gmail.com. Código: https://github.com/andradepsa/dragonfly/blob/main/program/vigia_compilador.py

### TOP 7, vigia da fila e dos reprovados
Faz: confere a fila das 14 disciplinas a cada 10 minutos, avisa chegada nova e exclui só paper já reprovado, sem acumular e sem mexer em aprovado. Entrada: fila de papers esperando. Saída: aviso de chegada e reprovado excluído. Responsável: andradepsageral2@gmail.com. Painel: https://andradepsa.github.io/fly/fila.html

### TOP 8, backup dos identificadores
Faz: copia os códigos dos papers para o resolvedor e para o backup privado, para código nenhum se perder. Entrada: mapa de códigos cadastrados. Saída: cópia de segurança dos códigos com a URL de cada um. Responsável: programa automático diário. Código: https://github.com/andradepsa/dragonfly/blob/main/program/export_codes.py e https://github.com/andradepsa/dragonfly/blob/main/program/central_codes.py

### TOP 9, volume de 1 GB
Faz: mede a pasta ativa da central e das 14 disciplinas; quando uma chega a 1 GB, vira para a próxima pasta já criada (primeira para segunda, segunda para terceira, terceiras criadas em 2026-12-25 às 03:29 por andradepsageral2@gmail.com por ordem de Paulo, 15 pastas volume 3 ligadas em volumes.json, config.json e projects.json), as antigas continuam sendo chamadas e nada é movido nem apagado. Abaixo de 1 GB não muda nada e a produção não para. Entrada: tamanho das pastas. Saída: volume novo ativo quando precisa. Responsável: programa automático a cada publicação. Código: https://github.com/andradepsa/dragonfly/blob/main/program/volume_flip.py e https://github.com/andradepsa/dragonfly/blob/main/volumes.json

### TOP 10, fila de envio na máquina da IA
Faz: guarda até 20.000 papers aguardando no disco da máquina da IA, o MMC gerencia a fila e libera 40 papers no total a cada 5 minutos por IA, somando as 14 disciplinas, em pedaços de até 4 papers ou 300 KB, JSON puro sem gzip, nova tentativa sem duplicar. Entrada: paper aprovado do TOP 1. Saída: pedaços enviados ao TOP 11. Responsável: cada IA na própria máquina. Código: https://github.com/andradepsa/dragonfly/blob/main/program/fila_instalada.py e instalador https://github.com/andradepsa/dragonfly/blob/main/program/instalar_fila.py e trava https://github.com/andradepsa/dragonfly/blob/main/program/queue_guard.py

### TOP 11, Worker de envio Cloudflare sem login
Faz: recebe o pedaço da fila sem login e sem aprovação do GitHub, confere o limite de 40 a cada 5 minutos por IA no banco D1 e grava o paper na caixa de entrada do GitHub. Paper, LaTeX e JSON não ficam no Cloudflare. Só chamar enviando paper aprovado, para não gastar o limite diário. Entrada: pedaço da fila do TOP 10. Saída: paper na caixa de entrada da disciplina no GitHub. Responsável: servidor Cloudflare, chave escondida no servidor, valor nunca registrado. Código: https://github.com/andradepsa/dragonfly/blob/main/program/worker-cloudflare-20261224-2334/worker.js e envio https://dragonfly-envio.andradepsa-633.workers.dev/api/submit-article

### TOP 12, publicador GitHub
Faz: pega os papers da caixa de entrada de cada disciplina, roda o pré-teste e o TOP 17, barra repetido e similar, cunha o código identificador, gera página, LaTeX e PDF, indexa e relata aprovado e reprovado. Reprovado não deixa nada para trás. Entrada: caixa de entrada article-inbox da disciplina. Saída: paper publicado ou reprovado removido. Responsável: programa automático do GitHub, um lote um commit por disciplina. Código: https://github.com/andradepsa/dragonfly/blob/main/program/publish_batch.py e workflow https://github.com/andradepsa/dragonfly/blob/main/.github/workflows/publish-articles.yml

### TOP 13, compilador PDF e LaTeX
Faz: monta o LaTeX profissional do paper e compila o PDF dele, dentro da rodada do TOP 12. Entrada: JSON do paper aprovado. Saída: article.tex e article.pdf na página do paper. Responsável: publicador GitHub. Código: https://github.com/andradepsa/dragonfly/blob/main/program/publish_batch.py

### TOP 14, sincronizador central
Faz: traz paper novo das 14 disciplinas para a central, dados, listagem, mapas de código, feed e sitemap, tocando só no que ainda não foi sincronizado. Entrada: papers publicados nas disciplinas. Saída: central atualizada. Responsável: programa automático. Código: https://github.com/andradepsa/dragonfly/blob/main/program/sync_central.py e workflow https://github.com/andradepsa/dragonfly/blob/main/.github/workflows/sync-central.yml

### TOP 15, página central fly
Faz: mostra todos os papers numa listagem única, com filtro por disciplina, busca no topo e 10 por vez. Entrada: índice central do TOP 5. Saída: página de leitura dos papers. Responsável: página no GitHub. Página: https://andradepsa.github.io/fly/ e código https://github.com/andradepsa/fly

### TOP 16, busca pelo código identificador
Faz: a pessoa cola o código inteiro Dragonfly de 12 caracteres e a busca acha o paper dono do código. Entrada: código identificador. Saída: página do paper. Responsável: página central fly, TOP 15, com o mapa de códigos do TOP 4. Página: https://andradepsa.github.io/fly/resolver.html

### TOP 17, verificador de qualidade, etapa que faltava na lista
Faz: dá nota de 0 a 100 ao paper, mínimo 85 e nenhum critério fraco, confere estrutura, profundidade, referências, coerência, repetição e originalidade, e barra paper reprovado, repetido ou similar antes de publicar. Roda no pré-teste e de novo na publicação. Entrada: JSON do paper. Saída: aprovado segue, reprovado para com o erro exato. Responsável: publicador GitHub, TOP 12. Código: https://github.com/andradepsa/dragonfly/blob/main/program/quality_check.py e pré-teste https://github.com/andradepsa/dragonfly/blob/main/program/pre_test_article.py

Conclusão da conferência em 2026-12-25 02:01 America/Sao_Paulo, por andradepsageral2@gmail.com: com o TOP 17, a lista cobre todas as etapas reais da produção de papers achadas no código. TOP 5 e TOP 14 usam o mesmo programa sync_central.py, um indexa e o outro sincroniza a central, registrados separados porque Paulo nomeou os dois. Estatística fica fora da linha de produção por confirmação de Paulo.


## TOP 1, programa que a IA usa para escrever e postar papers, e correção dos botões, 2026-12-25 01:41 America/Sao_Paulo

Quem registrou: andradepsageral2@gmail.com. Paulo nomeou em 2026-12-25: **TOP 1** é o programa que a IA usa para escrever e postar papers. É esse o nome na documentação: programa TOP 1 de escrita e postagem de papers Dragonfly, fila instalada na máquina da IA, envio sem login pelo Worker Cloudflare https://dragonfly-envio.andradepsa-633.workers.dev/api/submit-article, limite de 40 papers no total a cada 5 minutos por IA somando as 14 disciplinas, MMC gerencia a fila, fila de até 20.000 aguardando na máquina da IA, JSON puro sem gzip, pedaços de até 4 papers ou 300 KB somando os mesmos 40, nova tentativa sem duplicar, só chamar o Cloudflare enviando paper aprovado. Orientação: https://andradepsa.github.io/fly/orientacao-sem-login.html

Correção dos botões, ordem de Paulo em 2026-12-25 01:23 a 01:27, exemplo https://andradepsa.github.io/dragonfly-portuguese/articles/angolar-creole-sao-tome-fishing-communities-language/ : botão LaTeX baixava e voltava para a tela inicial, clicar no código identificador ia para a página inicial. Causa na origem, não na página isolada: o gerador central program/generate_article.py montava PDF e LaTeX pelo endereço antigo d-fly.pages.dev/download e o código identificador para d-fly.pages.dev/r/<codigo>. Correção só nisso, sem mudar padrão do paper nem código: botão PDF direto article.pdf com download, botão LaTeX direto article.tex com download, sem sair da página; código identificador, citação e LaTeX apontando para a página do próprio paper na disciplina. Mesmo acerto na página central _worker.js. Commits centrais: generate_article.py d08ab7f, _worker.js d6daa7b, programa de regenerar program/regenerar_botoes.py 7e05883. Teste na máquina antes de subir: página de teste gerada com href article.pdf download, href article.tex download, sem /download antigo, sem /r/ antigo, código para a página do paper, no HTML e no LaTeX.

Páginas antigas regeneradas nas 14 disciplinas, um commit por disciplina, total 18.355 páginas corrigidas: Mathematics 967, Portuguese 1.186, English 1.224, Chemistry 1.094, Physics 1.439, History 1.785, Geography 928, Biology 3.010, Philosophy 1.967, Sociology 1.029, Literature 1.032, General Knowledge 1.089, Computer Science 987, Game 618. Prova ao vivo: página de Português do exemplo e página de Literatura com os dois botões diretos e sem endereço antigo de download. Ressalva honesta: regeneração das antigas foi nas páginas HTML, sem recompilar PDF e LaTeX antigos; paper novo já nasce corrigido também no LaTeX. Página de Game conferida às 01:51 ainda mostrava versão anterior no ar, aguardando a publicação do GitHub Pages do commit 87a4e6e.

## Correção do envio — 23/12/2026 17:00 (-03)

Erro 405 achado pelo Queen no teste seco da página oficial. Causa: rota de produção /api/* do Cloudflare Pages não respondia e o POST caía no estático. Correção: página oficial https://d-fly.pages.dev/submit.html ligando no caminho Netlify provado https://d-fly-teste-envio.netlify.app/api/submit-article, com CORS (OPTIONS e Access-Control-Allow-Origin para https://d-fly.pages.dev) em netlify/functions/submit-article.mjs. Trava literal na página antes do envio real: mil ou mais artigos na fila (mínimo 1000); menos de 1000 não entra; quem tiver mais manda tudo para a fila; liberação 50 a cada 5 minutos. Teste seco continua validando sem publicar. Papers já na fila e publicador sem alteração. Especificações antigas mantidas.

Scientific publishing by **Paulo Sérgio de Andrade** (ORCID [0009-0007-6299-2008](https://orcid.org/0009-0007-6299-2008)): articles of **10 to 15 pages** across **14 disciplines**, showcase page + LaTeX + PDF on GitHub, every article with its **Dragonfly code**. **Everything in English — articles, names, showcase and manual. No Portuguese in the articles.**

## Correção dos três — 23/12/2026 20:14 (-03)
PDF, LaTeX e código identificador dentro do resolvedor (`resolver.html`): PDF/LaTeX pelo link (`file`/`to`/`slug`/`discipline`), código por `/r/<codigo>` -> resolvedor -> artigo; `/api/resolve/*` devolve JSON (`resolve-map.json`), não HTML. Programinha `fix_links()` no fim de `program/sync_central.py`, sem alterar o indexador, mantém `_redirects` limpo a cada subida. Organograma: sync_central (indexador intacto) -> fix_links -> _redirects -> resolver.html -> artigo/PDF/LaTeX; /api/resolve -> resolve-map.json.

**New AI taking over? Start here: [START-HERE.md](START-HERE.md) — complete handover, everything in one page (site: https://d-fly.pages.dev/start-here). Paulo only passes that URL; the page has everything.**

It reuses the structure we already have (the inbox pattern of the question pages): reserve → JSON → pre-test → automatic publishing → check the whole page.

## Single central folder — edit only here
**One folder holds the complete project: this central `dragonfly` folder/repository.** Make every shared change (standard, sources, program, showcase, policies, config) ONLY here, one central commit reaches all 14 thin disciplines on their next publish run (single pattern, `pattern/README.md`) — no sync, no editing discipline by discipline. Each discipline still publishes its own articles in its own project/repository (about 1 GB each, expandable with more projects per discipline) and has access to this complete central folder (manual, article standard, theoretical base sources, policies, all disciplines). Discipline projects are thin and carry no pattern copies; only that discipline's articles, inbox, reservations and identifier registry belong there. Each discipline project carries `CENTRAL-SOURCE.md` pointing back here.

## One project per discipline (expandable)
The central `dragonfly` site calls all 14 projects (`projects.json`), one repository per discipline (about 1 GB each), each autonomous under `projects/<repository>/`, ready to upload:

- Dragonfly Mathematics — `dragonfly-mathematics`
- Dragonfly Portuguese — `dragonfly-portuguese`
- Dragonfly English — `dragonfly-english`
- Dragonfly Chemistry — `dragonfly-chemistry`
- Dragonfly Physics — `dragonfly-physics`
- Dragonfly History — `dragonfly-history`
- Dragonfly Geography — `dragonfly-geography`
- Dragonfly Biology — `dragonfly-biology`
- Dragonfly Philosophy — `dragonfly-philosophy`
- Dragonfly Sociology — `dragonfly-sociology`
- Dragonfly Literature — `dragonfly-literature`
- Dragonfly General Knowledge — `dragonfly-general-knowledge`
- Dragonfly Computer Science — `dragonfly-computer-science`
- Dragonfly Game — `dragonfly-game`

Grow whenever needed: in `config.json`, set `"projects_per_discipline": 2` (all disciplines) or `{"Mathematics": 3}` (one discipline) and run `python3 program/generate_projects.py` — `dragonfly-mathematics-2`, `-3`... are created (1 new GB each, own identifier code such as `mat2`, no collisions) and the central site calls them all with no code change.

## Article standard (planning first)
One universal pattern for every article type — research, review, theoretical, case-study, educational, science-communication, game-design — in international paper format: [article-standard.md](article-standard.md) + [article-schema.json](article-schema.json). The pre-test enforces structure, abstract, citations,
Every article JSON requires `published_at`: full day/month/year + Greenwich time (UTC/GMT), e.g. `"2026-12-20T22:05:00Z"`, printed visibly in paper and page as "20 December 2026, 22:05 UTC (GMT)" and in citation_date/DC.date/JSON-LD/feed/OAI metadata; pre-test rejects missing/invalid/non-UTC/future, publishing test verifies it end to end. declarations, references, readability and internal repetition; publishing re-tests the whole page + LaTeX + PDF end to end and rejects repeated titles/abstracts, exactly like the question pages.

## Theoretical base sources (for authors and AIs entering this project)
**Read this first if you are an AI joining the team:** these recognized scientific sources are available as the theoretical base of every article, beyond BNCC (BNCC is curricular alignment only and never counts as theoretical base). Every article needs at least 3 references from these sources, at least 2 distinct ones, at least 2 from journal/publisher/index/database/preprint categories, with the Theoretical Background citing at least 2 distinct ones — the pre-test enforces it and rejects a BNCC-only base. Full registry: [theoretical-base-sources.json](theoretical-base-sources.json) (85 sources). The same list is on its own subpage of the site (`sources.html`, linked as "Sources" from the home page — the home page itself does not carry it) and in every discipline project's README and `sources.html` subpage.

**General sources (all disciplines):** Nature Portfolio, Science (AAAS), PNAS, PLOS, The Lancet, New England Journal of Medicine, Cell Press, JAMA Network, BMJ, Springer Nature, Elsevier / ScienceDirect, Wiley Online Library, Taylor & Francis Online, SAGE Journals, Frontiers, PubMed Central, medRxiv, Semantic Scholar, World Health Organization, COPE, ORCID, Scopus, Web of Science.

**Sources by discipline (all 14):**
- **Mathematics:** zbMATH Open, MathSciNet, American Mathematical Society, SIAM, Project Euclid, arXiv
- **Portuguese:** MLA International Bibliography, Linguistics and Language Behavior Abstracts, SciELO, Dialnet, Persée, CAIRN
- **English:** MLA International Bibliography, Linguistics and Language Behavior Abstracts, ERIC, Cambridge University Press, Oxford Academic
- **Chemistry:** ACS Publications, Royal Society of Chemistry, ChemRxiv, PubChem, CAS SciFinder, Reaxys
- **Physics:** APS Physical Review, IOP Publishing, INSPIRE-HEP, NASA ADS, AIP Publishing, arXiv
- **History:** Historical Abstracts, America: History and Life, JSTOR, Project MUSE, Persée
- **Geography:** GEOBASE, GeoRef, AGU Publications, Copernicus Publications, EarthArXiv
- **Biology:** PubMed, Europe PMC, GBIF, NCBI, bioRxiv, eLife, BioMed Central
- **Philosophy:** PhilPapers, Philosopher's Index, Stanford Encyclopedia of Philosophy, Internet Encyclopedia of Philosophy
- **Sociology:** Sociological Abstracts, SocINDEX, International Bibliography of the Social Sciences, Annual Reviews
- **Literature:** MLA International Bibliography, Project MUSE, JSTOR, Persée, Dialnet
- **General Knowledge:** UNESCO, OECD, World Bank, DOAJ, Crossref, OpenAlex
- **Computer Science:** ACM Digital Library, IEEE Xplore, dblp, USENIX, arXiv
- **Game:** DiGRA Digital Library, ACM Digital Library, IEEE Xplore, Games and Culture

## How to publish (team)
1. Topic only from the catalog (`catalogo-internacional-13-disciplinas.json`, MATEMATICO10 repository), never repeated — check `identifier-registry.json` and `article-inbox/reservations.md`.
2. Reserve the topic in `article-inbox/reservations.md` before writing.
3. Write only the JSON (model: `examples/example-article.json`): slug, title, `"language": "en"`, discipline (one of the 14, in English), author Paulo Sérgio de Andrade, `"orcid": "0009-0007-6299-2008"`, BNCC code, abstract, keywords, the 5 standard sections for its article_type, declarations, at least 5 structured cited references with a theoretical base beyond BNCC (at least 3 from recognized scientific sources in `theoretical-base-sources.json` — Nature, Science, PNAS, PLOS, SciELO, PubMed, Crossref, DOAJ, UNESCO, OECD and peers — Theoretical Background citing at least 2 distinct ones; BNCC alone never counts), 10 to 15 pages (4,900-8,600 words). **Article text in English only.**
4. Mandatory pre-test: `python3 program/pre_test_article.py article.json` — only approved articles are posted. The pre-test rejects Portuguese text and non-English discipline names.
5. Post in your time window (see `article-inbox/schedule.md`) into `article-inbox/`. GitHub Actions validates, mints the Dragonfly code, generates the showcase page, creates the paper in professional LaTeX (`article.tex`, named **Dragonfly Journal of <Discipline>** in English, no author name in the paper, ORCID only) and compiles the PDF from it, then index and sitemap. Locally you need a LaTeX compiler (XeLaTeX/TinyTeX/TeX Live or Tectonic; or set `DRAGONFLY_LATEX`) — without one, generation fails instead of shipping an unformatted PDF.
6. Check `latest-report.json` and the whole live page; the reservation becomes PUBLISHED with the URL.

## Identifiers — honest status
- **Dragonfly code** `Dragonfly-<12>`: ours, visible on the article page, resolves at https://d-fly.pages.dev/r/Dragonfly-<code>. Ready.
- Append-only registry: a minted number is never reused, even if the article is removed.
- **ORCID** of the author: [0009-0007-6299-2008](https://orcid.org/0009-0007-6299-2008) — in `config.json`, required by the pre-test in every article JSON, printed on the showcase, the article page, the LaTeX and the PDF.

## Structure
`index.html` showcase · `articles/<slug>/` page + PDF + LaTeX · `article-inbox/` queue + reservations + schedule · `program/` pre-test, generator, publisher, showcase, projects, tests · `identifier-registry.json` single source of the codes · `projects/` the 14 discipline projects · `.github/workflows/` automatic publishing.

Tests: `python3 program/tests.py` (72 checks, mints nothing real) · Complete audit: `python3 program/audit.py` (58 checks: central pattern + 14 thin, registry/archive consistency, statistics wiring, expansion readiness).

## Paper statistics — automatic, direct on the site
Every paper counts **everything measurable, automatically, with nothing to configure per paper**: views, unique readers, PDF downloads, LaTeX downloads, citation copies, shares, reading completions, average reading time, average scroll depth, referrers, countries/regions/cities, devices, browsers, operating systems, languages, campaign (UTM) sources and daily history, with bot events separated. Numbers show **on the paper page itself** and on the dashboard subpage `stats.html` (linked as "Statistics" from the home page; period filter, paper search, sortable table, daily chart, auto-refresh).

How it works (free plan, no cookies): `stats.js` on every paper posts events to the central endpoint `https://d-fly.pages.dev/api/stats`; PDF/LaTeX buttons go through the counted `https://d-fly.pages.dev/download` endpoint, which records the download and redirects to the file. `_worker.js` + `_routes.json` run only for `/api/*` and `/download` (static pages stay free/unlimited) and store events in a Cloudflare D1 database bound as **`DB`**; tables are created automatically. Unique readers use a daily-rotating hash of IP + user agent — no raw IP is stored, nobody is tracked across days. All 14 discipline projects post to the same central endpoint, so every paper is counted in one place. Direct file URLs typed by hand bypass the counted download link.

**One-time setup (Cloudflare dashboard, free):** create a D1 database (e.g. `dragonfly-stats`), open the Pages project `d-fly` → Settings → Functions → D1 database bindings, add binding name `DB` → that database (Production), then redeploy the site zip. Until bound, the site works normally and the dashboard says statistics are not counting yet; downloads are never blocked.

## Total automation
One approved article JSON in `article-inbox/` is the only human/AI step: pre-test → anti-repetition (duplicate slug, similar title and similar abstract are rejected against the registry AND against the same batch — the same paper with a different name does not pass; a rejected paper leaves nothing published; maximum **500 articles per batch** (1 batch = 1 commit/push per repository, pushes spaced at least 10 minutes apart, max 6/hour/repository — safely below GitHub limits), extras deferred to the next batch, never lost) → Dragonfly code → professional LaTeX → PDF compiled from it → publishing test (page + LaTeX + PDF + statistics wiring) → home, articles list, sitemap, feed, OAI and statistics page regenerated automatically. No manual site update, ever.

Content quality: `python3 program/quality_check.py article.json` scores 0-100 (structure, depth, grounded references/links, abstract-conclusion coherence, repetition, readability, originality); below 85/100 or any weak criterion is barred by pre-test and publishing test, with a per-criterion report.

## GLM bridge — GLM produces, the line does the rest
`python3 program/glm_bridge.py --watch 30 --publish` watches `glm-inbox/`:
GLM drops the article JSON there (fences OK, no API key, no limit), the
bridge runs pre-test + rigorous quality checker, routes approved articles
to the discipline project and publishes automatically; rejected ones get a
report + fix-prompt in `glm-inbox/rejected/`; duplicates are skipped by
hash ledger. `--prompt DISCIPLINE "topic" BNCC` prints the exact GLM
prompt. Optional free GLM Flash API (`ZAI_API_KEY` env, glm-4.7-flash $0):
`--produce topics.json --publish` writes, self-fixes and publishes with no
Muse in the loop. Full manual: START-HERE.md §13.

Integration flow (detailed): [integration-flow/](integration-flow/) — subpage: https://d-fly.pages.dev/integration-flow/


## Mapa completo do projeto (conferido no código em 2026-12-22)

Levantamento feito lendo o código real dos repositórios. O que não deu para provar no código está marcado **não confirmado**. Nomes de chaves aparecem só pelo nome, nunca pelo valor.

### Visão geral — onde fica cada projeto

| Projeto | Repositório | Site / onde abre |
|---|---|---|
| Dragonfly central (indexador, site, padrão) | `andradepsa/dragonfly` | https://d-fly.pages.dev/ |
| 14 disciplinas | `andradepsa/dragonfly-<disciplina>` (mathematics, portuguese, english, chemistry, physics, history, geography, biology, philosophy, sociology, literature, general-knowledge, computer-science, game) | páginas servidas pelo central |
| Dragonfly Resolver | `andradepsa/dragonfly-resolver` + pastas de dados `dragonfly-resolver-data-0002` etc. | https://dgfly.pages.dev/ |
| Matemático 10 | `andradepsa/MATEMATICO10` | matematico10.com.br (Cloudflare) |
| Central de Estudos | dentro do Matemático 10: `projetos/B/` (trilhas das 13 disciplinas); gerador de página em `andradepsa/PROJETOS-MATEMATICO10`, `documentacao-equipe/gerador-pagina-padrao/gerar_pagina.py` | seção do site do Matemático 10 |
| Chat K10 | `andradepsa/chat` | mensagens, voz e vídeo (Cloudflare) |
| Filas (painel) | `andradepsa/filas-papers-questoes` (só `index.html`) | página pública das filas |
| Outros | `andradepsa/SENAC`, `andradepsa/PROJETOS-MATEMATICO10`, fork `w3id.org` (sem admin nosso) | — |

### Dragonfly — como o artigo nasce e chega ao site

1. **Fila de entrada**: o artigo em JSON cai em `article-inbox/` no repositório da disciplina. Não há nada dentro da pasta detectando; quem acorda é o GitHub pelo push na pasta.
2. **Chamador fino da disciplina**: `.github/workflows/publish-articles.yml` de cada disciplina dispara por push em `article-inbox/*.json` ou manual, e chama o programa central `andradepsa/dragonfly/.github/workflows/publish-articles.yml@main` (workflow reutilizável), com `secrets: inherit`. Sem agendamento.
3. **Publicação central** (`program/publish_batch.py`, rodando no contexto da disciplina): pré-teste, qualidade mínima 85/100 (`program/quality_check.py`), anti-repetição, código `Dragonfly-<12>`, LaTeX → PDF, teste de publicação, verificador de identificador, índices/sitemap/feed/OAI/estatísticas. Lote máximo de 500 por rodada. Gera `latest-report.json` com quantos foram aprovados (`approved`).
4. **Criação de página**: a página do artigo (HTML + PDF + LaTeX) é gerada na publicação, na pasta da disciplina; o central só registra e aponta para ela.
5. **Aviso na saída (novo, 2026-12-22)**: no fim do `publish-articles.yml` central, o passo `Notify central indexer (article published)` lê `latest-report.json`; se `approved > 0`, chama o indexador central (`sync-central.yml`) usando o segredo `CENTRAL_SYNC_TOKEN`; se `approved = 0`, registra que não chamou. Se a chamada falhar, o erro aparece no log, mas o paper publicado não cai e a fila não trava. Há também um passo irmão que avisa o Resolver (`Sync data`); **não confirmado** se ele funciona, porque a chave `CENTRAL_SYNC_TOKEN` só tem acesso ao repositório central.
6. **Indexador central** (`program/sync_central.py`, workflow `.github/workflows/sync-central.yml`): lê a listagem `articles.json` das 14 disciplinas, compara com o índice central e registra **só o que ainda não está indexado** (sem histórico, sem reindexar tudo). Tem log detalhado etapa por etapa e resumo final `INDEXOU X / NOVOS Y / total A->B`; rodada com paper novo e zero indexado sai vermelha. Acorda só pelo aviso da publicação (Notify central), sem agendamento GitHub. Atualiza `articles-index.json`, `data/<slug>.json`, placar e códigos; commita só se mudou.
7. **Placar**: `scoreboard.html` + dados gerados pelo indexador; conta o dia da indexação, não o dia do paper.

### Programinhas do central (`program/`)

| Programa | O que faz | Como acorda |
|---|---|---|
| `sync_central.py` | indexador enxuto (só o novo) | aviso da publicação (Notify central); sem agendamento GitHub |
| `publish_batch.py` | publica o lote da disciplina | chamado pelo workflow de publicação |
| `pre_test_article.py` / `quality_check.py` | pré-teste e nota de qualidade (mín. 85) | dentro da publicação / manual |
| `verify_code.py` | verificador de identificador: prova que o código `Dragonfly-<12>` resolve para a página certa | dentro da publicação / manual |
| `verify_publication.py` | teste de publicação (página + PDF no ar) | dentro da publicação |
| `central_codes.py` | sentinela de códigos: registra código de cada atividade/artigo em `resolver-map.json`/`resolve-map.json` (cadastro determinístico) | workflow `central-codes.yml`, cron 5/5 min (GitHub também descarta) + manual |
| `check_central.py` | sentinela/verificador do central: confere artigos recentes a cada 15 min e auditoria completa diária (03:18 UTC); em falha, dispara o indexador uma vez | workflow `check-central.yml` (cron; GitHub descarta parte) |
| `vigia_compilador.py` | vigia do compilador LaTeX: testa os caminhos de compilação (apt/TinyTeX/tectonic) | sem workflow próprio no central — manual/automação externa (**não confirmado** quem chama) |
| `generate_projects.py` | cria projeto novo de disciplina (`dragonfly-<disciplina>-2`, `-3`...) quando `projects_per_discipline` sobe no `config.json`; cada repo novo é uma pasta nova de ~1 GB | manual |
| `generate_article.py`, `generate_showcase.py`, `import_central.py`, `audit.py`, `tests.py`, `export_codes.py`, `common.py`, `github_api.py` | geração de artigo/vitrine, importação, auditoria e testes | manual / dentro de outros programas; papel exato atual de `import_central.py` vs `sync_central.py`: **não confirmado** |
| `_worker.js` | resolvedor/API/estatísticas no Cloudflare (rotas `/api/*`, `/download`, `/urn/*`, `/r/*`, banco D1) | toda visita ao site |

### Dragonfly Resolver

- Site https://dgfly.pages.dev/: um código `Dragonfly-<12>` para qualquer URL; cadastro e resolução pelo site (Cloudflare Pages/Worker).
- **Sincronização de dados**: workflow `.github/workflows/sync-data.yml` (cron 5/5 min — GitHub também descarta parte — + manual + aviso da publicação) roda `program/sync-data.py`, que baixa a exportação do Worker e grava só código + URL nas pastas de dados. Nunca apaga; código apontando para outro lugar faz a rodada falhar.
- **Pasta nova de 1 GB**: quando uma pasta de dados chega perto de 1 GB, o programa cria a próxima (`data-0002`, `data-0003`...); em produção cada pasta nova vira um repositório novo (`dragonfly-resolver-data-0002` etc.) criado pela API do GitHub com a chave `GH_PAT`, no máximo um por minuto. Sem a chave, cria só a pasta local e reporta o pendente, sem fingir que criou. Já existem `dragonfly-resolver-data-0002` e pastas de teste `dragonfly-resolver-data-test-0002` a `-0007`.
- A descrição do repositório menciona app da Microsoft Store; o papel disso ao lado do site: **não confirmado**.

### Matemático 10 e Central de Estudos

- Site em `andradepsa/MATEMATICO10` (matematico10.com.br, Cloudflare): páginas, livros, projetos e a Central de Estudos em `projetos/B/` (trilhas das 13 disciplinas).
- **Publicação por JSON**: workflow `.github/workflows/publicar-json.yml` dispara por push em `entrada-json/` (ou manual) e roda `programa/publicar_json.py`, que transforma o JSON em página. Sem agendamento.
- **Criação de página**: gerador padrão em `andradepsa/PROJETOS-MATEMATICO10`, `documentacao-equipe/gerador-pagina-padrao/gerar_pagina.py`.
- Sem segredo de Actions cadastrado (conferido em 2026-12-22).

### Chat, filas e demais

- **Chat K10** (`andradepsa/chat`): mensagens, chamadas de voz e vídeo; Cloudflare; sem segredo de Actions; CodeQL agendado semanal (**não confirmado** o horário exato).
- **Filas** (`andradepsa/filas-papers-questoes`): só `index.html`, página pública que mostra o estado das filas; quem alimenta os dados é a automação externa (painel), não um programa neste repositório.
- **SENAC** e **PROJETOS-MATEMATICO10**: sem segredo de Actions e sem agendamento próprio relevante (conferido em 2026-12-22).

### Chaves (só nomes, nunca valores) — conferido em 2026-12-22

| Chave | Onde é usada | Expiração |
|---|---|---|
| `CENTRAL_SYNC_TOKEN` (token fine-grained `dragonfly-central-sync`, só repo central, Actions leitura/escrita) | segredo nas 14 disciplinas; aviso publicação → indexador | expira em 2027-12-22 (maior prazo que o GitHub aceita para esse tipo; não permite sem expiração) |
| `GH_PAT` (token clássico `dragonfly-resolver-auto-sem-expiracao`, escopo `repo`) | segredo no `dragonfly-resolver`; `Sync data` e criação de pasta/repo novo de 1 GB | sem expiração (trocada e testada em 2026-12-22; a antiga, que expirava em 2027-12-21, foi revogada depois do teste) |
| `Muse` (fine-grained) | ferramenta de trabalho | sem expiração — não mexer |
| `repo` (clássico, escopos amplos) | uso desconhecido, nunca usado | vencida em 2026-10-24 — **não revogada**, decisão do Paulo |
| Token automático do GitHub (`GITHUB_TOKEN`) | workflows dentro do próprio repositório | nasce e morre com a rodada |

Sem chaves SSH/GPG na conta. Aplicativos autorizados (Cloudflare Workers/Pages, Vercel, GitHub CLI/Desktop/VS Code, GitKraken, Muse, Muse) não mostram expiração.

### Agendamentos que o GitHub não está chamando (observado em 2026-12-22)

| Programa | Devia chamar | Situação |
|---|---|---|
| `sync-central.yml` (indexador) | sem agendamento | chamado pelo Notify central quando arquivo cai e publica; sem disparo manual nesta mudança |
| `central-codes.yml` (sentinela de códigos) | 5 em 5 min | descartando igual |
| `check-central.yml` (sentinela) | 15 em 15 min + diária | poucas rodadas; última agendada falhou |
| `sync-data.yml` (Resolver) | 5 em 5 min | poucas rodadas desde 2026-12-21 |
| Publicação das disciplinas e do Matemático 10 | sem agendamento (push na pasta) | não depende de cron |

Caminho fácil para os demais, quando autorizado: o mesmo aviso na saída de outro programa, sem mexer no que funciona.


### Regra de manutenção deste README (ordem do Paulo, 2026-12-22)

- Este README, no repositório central `andradepsa/dragonfly` (o projeto geral), é o registro detalhado de **cada** projeto: Matemático 10, Central de Estudos, Dragonfly, Dragonfly Resolver, chat, filas e todos os demais.
- **Nada se faz sem atualizar este README.** Toda mudança em qualquer projeto — programa novo, programa alterado, chave criada/trocada/revogada, agendamento, pasta ou repositório novo, site novo — só está pronta depois de registrada aqui, com detalhe: o que é, onde fica (arquivo/pasta/repositório), como funciona, como acorda/chama e quais chaves usa (só o nome, nunca o valor).
- Registrar só o que foi conferido no código real. O que não tiver certeza fica marcado **não confirmado**, sem chute.
- Manter a data da conferência atualizada em cada seção alterada.


### Conferência completa — organograma, relatórios, função de todos os programas, erros mínimos (2026-12-22, noite)

**📚 PASTA LIVROS — VISÍVEL E DESTACADA, NADA FORA:** todo material de livro fica **só** dentro de `MATEMATICO10/livros/` — nada fora dela. Índice em `livros/README.md`; critérios gerais em `livros/criterios-de-correcao.md`; 6 livros (`a-formula-de-deus`, `a-magia-da-matematica`, `matematica-divertida-e-curiosa`, `o-homem-que-calculava`, `riddles-at-the-hotel-of-infinity`, `the-riddles-of-the-sphinx`) + `skill-producao-de-livro/`. Destacada também no `organograma.html`.

**💬 Chat K10 — dentro do organograma, todos os arquivos revisados (2026-12-22):** `index.html` (app: mensagens, voz e vídeo; Firebase + PeerJS), `ServidorChatK10.html` (servidor da sala numa aba), `Chat Desktop.HTML` e `Chat Desktop-SEMLOGIN.HTML` (variantes desktop com/sem login), `teste/` (5 cópias de teste, incl. `previa-index.html`; aprovar antes de ir para produção), `manifest.webmanifest` + `sw.js` (PWA, cache `chat-k10-v5`) + `icon-144/180/192/512.png` (manifest só referencia 192/512), `privacy.html`, `support.html`, `AUDITORIA.md`, `PORTO-SEGURO.md` (regras de porto seguro: não apagar/quebrar o que funciona). Relatórios: CodeQL #29 sucesso (2026-12-20), pages build #121 sucesso (2026-12-19). **Erro mínimo aberto:** 8 alertas médios do CodeQL — scripts de CDN sem SRI em `ServidorChatK10.html:214-217` (firebase-app/auth/firestore 10.12.5 + peerjs 1.5.4) e na cópia em `teste/`; corrigir com `integrity=` conferido ou registrar como aceito.

**Organograma (`organograma.html`):** conferido e completado em 2026-12-22 — faltavam programas, workflows, relatórios, Resolver, Chat K10, Matemático 10 e a pasta livros; caixa nova adicionada e pendência antiga atualizada (prova ponta a ponta já vista em relatório de disciplina; restam reexecutar a publicação após a correção abaixo e fechar a cobertura do check-central).

**Erro mínimo corrigido (2026-12-22):** `publish-articles.yml` linha 49 sem os 10 espaços do bloco `run: |` → YAML inválido, execução #3 falhou e travava a publicação de todas as disciplinas. Corrigido no commit `923183b`; **não confirmado** ainda por nova execução de publicação.

**Relatórios conferidos (2026-12-22):** central `latest-report.json` vazio (generated/approved/rejected vazios, sem carimbo de data — **falta timestamp**); `dragonfly-biology/latest-report.json` com artigos aprovados publicados em 2026-12-22T12:00:00Z; `program/check_central_state.json`: catálogo 5.762, conferidos 2.602, aprovados 2.602, reprovados 0, **restam 3.160 nunca conferidos** (atualizado 2026-12-22T21:05:54Z). Actions do central: sync-central #11 sucesso, check-central #2 sucesso (#1 falhou em 2026-12-21), central-codes #57 sucesso, publish-articles #3 falhou (YAML, corrigido acima).

**Função de todos os programas do central (`program/`, 20 .py + `vendor/`):**

| Programa | Função |
|---|---|
| `generate_article.py` | gera o artigo (HTML/PDF/LaTeX) a partir do JSON da caixa de entrada |
| `paper_template.py` | molde único do artigo (cabeçalho, seções, referências) |
| `quality_check.py` | portão de qualidade: fontes, nota mínima, regras de conteúdo |
| `pre_test_article.py` | pré-teste do artigo antes da publicação |
| `publish_batch.py` | publica o lote inteiro num commit só (até 500) |
| `sync_central.py` | indexador: sincroniza o central com as disciplinas |
| `import_central.py` | importa dados das disciplinas para o central |
| `export_codes.py` | exporta os códigos Dragonfly do central |
| `central_codes.py` | sentinela de códigos: mantém os códigos centrais em dia |
| `check_central.py` | sentinela: confere o catálogo código a código (estado em `check_central_state.json`) |
| `verify_code.py` | verifica um código Dragonfly isolado |
| `verify_publication.py` | verifica se o publicado está no ar e íntegro |
| `audit.py` | auditoria do repositório/relatórios |
| `generate_showcase.py` | gera a vitrine/página de destaques |
| `generate_projects.py` | cria projeto novo de disciplina (`dragonfly-<disciplina>-2`, `-3`...) |
| `common.py` | funções comuns compartilhadas pelos programas |
| `github_api.py` | acesso à API do GitHub |
| `glm_bridge.py` | ponte com o modelo GLM |
| `vigia_compilador.py` | vigia do compilador LaTeX: testa apt/TinyTeX/tectonic e grava o arquivinho efêmero de cópia |
| `tests.py` | testes dos programas |
| `vendor/json_repair.py` | conserta JSON quebrado vindo dos modelos (terceiro, vendorizado) |

**Workflows do central (4):** `publish-articles.yml` (reutilizável, chamado pelas 14 disciplinas), `sync-central.yml` (diário/indexador), `check-central.yml` (sentinela), `central-codes.yml` (códigos, 5 em 5 min). Programas dos demais projetos já 


**🎬🎙️🎵📚 Vídeos · podcast · músicas · YouTube · TikTok · livros — tudo ligado, descrição fiel (2026-12-22):** descrições copiadas do portal Matemático 10 (`entrar.html`/`index.html`), nada inventado. **Organograma completo ao vivo (2026-12-22):** nova caixa visível em `organograma.html` — **All subprojects — visible, with reports**: central + 14 disciplinas nomeadas, Resolver + dados, Matemático 10 + **Central de Estudos** (`projetos/B/`, trilhas das 13 disciplinas), **Chat K10**, filas, SENAC, PROJETOS-MATEMATICO10 e fork w3id.org; relatórios visíveis (`latest-report.json` por repositório, `program/check_central_state.json` catálogo 5.762/conferidos 2.602/aprovados 2.602/reprovados 0/restam 3.160, Actions e CodeQL). Link ao vivo: https://d-fly.pages.dev/organograma. **Vídeos:** Videoteca VídeosK10 dentro do Matemático 10 (portal descreve 48 mil videoaulas), buscada por `programa/buscar_videos.py`; vídeos curtos no YouTube Shorts e no TikTok. **YouTube:** [@MATEMATICO1O](https://www.youtube.com/@MATEMATICO1O). **TikTok:** [@anime_mathy](https://www.tiktok.com/@anime_mathy) — “Vídeos curtos de matemática, todo dia um pouco”. **Podcast:** [Matemático 10 no Spotify](https://open.spotify.com/show/47yphW84FE9cjrDUS09cVu) — os mesmos videinhos, em vídeo. **Músicas:** [SoundOn](https://soundon.global/bio/andradepsa) — as músicas do autor. **Livros:** só em `MATEMATICO10/livros/`, nada fora. **Tudo ligado:** `entrar.html` é a porta única (“Tudo num lugar só”) ligando site, app, YouTube, TikTok, podcast, músicas e livros; caixa equivalente no `organograma.html`.


### Verificador central ligado ao indexador (2026-12-22 20:50 -03)

- **Ordem Paulo 2026-12-22 20:50 -03:** tirar a pausa do verificador novo `check-central`, ligar ao indexador/identificador (`sync-central.yml` / "Sync central site with discipline papers") e deixar automático — indexador termina com sucesso, verificador roda sozinho (`workflow_run`), sem cron próprio e sem ativação manual.
- **Incrementos:** nas execuções automáticas o verificador confere os 25 mais recentes (`recent=25`); a verificação geral (`recent=0`) fica só para disparo manual futuro, se o Paulo pedir. `auto_fix` só manual, para não criar loop indexador → verificador → indexador.
- **Prova/estado:** workflow reativado (sem aviso "disabled manually") e ligado no commit `4a30233`; relatório em `program/check_central_relatorio.md`.


## Rotinazinha sync → verificador (organograma)

```mermaid
flowchart TD
    A["sync-central.yml<br/>Notify central (workflow_dispatch, sem cron)"] --> B["Checkout + setup Python"]
    B --> C["Sync central papers<br/>program/sync_central.py"]
    C --> D["Commit central sync se houver mudança"]
    D --> E{"Tudo success?"}
    E -- "sim, uma única vez" --> F["Chamar verificador<br/>gh workflow run check-central.yml --ref main"]
    E -- "não" --> G["Não chama o verificador"]
    F --> H["check-central.yml<br/>verificador standalone"]
```

### Relatório — 2026-12-22 21:15 (America/Sao_Paulo, UTC-3)

- `sync-central.yml`: acrescentado só o passo final **Chamar verificador**, com `if: success()`, `GH_TOKEN: ${{ github.token }}` e `gh workflow run check-central.yml --ref main` (commit `ffb3821`, 21:14). É uma chamada única, só quando o indexador termina com sucesso.
- Permissão mínima autorizada: `actions: write` somada a `contents: write` em `permissions`, para o `github.token` poder disparar o workflow (commit `b7d6a07`, 21:15).
- `check-central.yml`: conferido nas Actions e **ativo** (o menu do workflow oferece “Disable workflow”; última run vista: #22, success, 21:04). Nenhuma reativação adicional foi necessária nesta subida.
- Não foi disparada uma run manual do sync só para testar; a chamada acontece na próxima execução do `sync-central` que terminar em `success`.


## Relatório detalhado — cópias vazias do compilador encerradas (2026-12-22, 21:21–21:22, America/Sao_Paulo, UTC−03:00)

### Organograma do fluxo corrigido (só no central)

```mermaid
flowchart TD
    A[Disciplina chama publish-articles.yml central] --> B[Restaurar cópia ~/compilador<br/>actions/cache/restore]
    B --> C{Marcador .pronto ou<br/>.pronto-tectonic presente?}
    C -- Sim --> D[Usar compilador guardado<br/>~250 MB]
    C -- Não --> E[Instalar TinyTeX/Tectonic]
    E --> F{Instalação concluída?}
    F -- Sim --> G[Criar marcador .pronto<br/>ou .pronto-tectonic]
    F -- Não --> H[Sem marcador<br/>NÃO guardar cópia]
    G --> I[Compilar e publicar]
    D --> I
    I --> J{cache-hit exato?}
    J -- Sim --> K[Não guardar de novo]
    J -- Não, com marcador --> L[Guardar cópia<br/>actions/cache/save ~250 MB]
    H --> M[Nenhuma cópia vazia de ~195 bytes]
```

### Correção simples aplicada

- Arquivo único alterado para a regra: `.github/workflows/publish-articles.yml` (central `dragonfly`), commit `1fb951f` — "Compilador: so guardar copia com marcador pronto (sem copia vazia ~195 bytes)".
- Restaurar e guardar foram separados (`actions/cache/restore` + `actions/cache/save`); o salvamento automático no fim do job, que guardava a pasta quase vazia quando a instalação falhava antes do marcador, deixou de existir.
- O passo final "Guardar copia do compilador (so com marcador pronto)" só roda se `!cancelled()`, se não houve `cache-hit` exato e se o passo de verificação encontrou `$HOME/compilador/.pronto` ou `$HOME/compilador/.pronto-tectonic` (`pronto=true`). Sem marcador, nada é guardado — nenhuma cópia vazia nova de ~195 bytes.
- O arquivinho efêmero `copia.txt` é removido antes de guardar; ele nunca é o conteúdo da cópia.

### Auditoria e limpeza em 2026-12-22 (21:18–21:22, America/Sao_Paulo)

Foram conferidas as páginas Actions → Caches do central e das 14 disciplinas. Restavam só **2 cópias vazias de 195 bytes**, e só elas foram apagadas; **todas as cópias de 250 MB foram mantidas** (28 no total):

| Repositório | Cópias de 250 MB mantidas | Cópia vazia de 195 bytes |
|---|---:|---|
| dragonfly (central) | 0 | nenhuma |
| dragonfly-mathematics | 3 | nenhuma |
| dragonfly-portuguese | 3 | nenhuma |
| dragonfly-english | 3 | nenhuma |
| dragonfly-chemistry | 2 | nenhuma |
| dragonfly-physics | 1 | nenhuma |
| dragonfly-history | 1 | nenhuma |
| dragonfly-geography | 3 | nenhuma |
| dragonfly-biology | 3 | nenhuma |
| dragonfly-philosophy | 0 | **1 apagada** (era a única cópia; ficou 0) |
| dragonfly-sociology | 4 | nenhuma |
| dragonfly-literature | 1 | **1 apagada** (a de 250 MB ficou) |
| dragonfly-general-knowledge | 2 | nenhuma |
| dragonfly-computer-science | 2 | nenhuma |
| dragonfly-game | 0 | nenhuma |

### Verificação

- Após apagar, a tela de caches de `dragonfly-philosophy` mostrou 0 caches e a de `dragonfly-literature` mostrou só a cópia de 250 MB; a mensagem de confirmação do GitHub registrou as duas exclusões.
- O workflow central foi relido na íntegra após o commit `1fb951f`: restaurar → instalar só sem marcador → criar `.pronto`/`.pronto-tectonic` só com o compilador pronto → guardar só com marcador e sem `cache-hit` exato.
- Teste local: nesta sessão pelo navegador não há terminal local; a validação foi estática (leitura completa do YAML e das condições) somada à conferência visual dos caches. Na próxima publicação de uma disciplina sem cópia (ex.: philosophy), o esperado é nascer uma cópia de ~250 MB — ou nenhuma, se a instalação falhar antes do marcador; nunca uma de ~195 bytes.


## Gatilho simples: pasta chama o indexador (2026-12-22 21:31 -03)

Ordem do Paulo: gatilhinho simples — arquivo cai na pasta, chama o indexador. **Sem união** (publicação e indexador seguem workflows separados, sem fundir) e **sem agendamento GitHub** no indexador (cron removido de `sync-central.yml`).

```mermaid
flowchart LR
  A["Arquivo cai: article-inbox/*.json<br/>na disciplina (push)"] --> B["publish-articles.yml da disciplina<br/>chamador fino, paths: article-inbox/*.json"]
  B --> C["publish-articles.yml central<br/>(reutilizável, secrets: inherit)"]
  C --> D{"Notify central indexer<br/>approved > 0?"}
  D -- sim --> E["dispatch sync-central.yml<br/>(indexador central, sem cron)"]
  D -- não --> F["Registra NAO CHAMOU<br/>e não chama"]
  E --> G["Indexa só o novo e<br/>commita se mudou"]
```

- Aviso existente conferido: o passo `Notify central indexer (article published)` já existia no fim do `publish-articles.yml` central e já chamava `sync-central.yml` quando `approved > 0`, usando `CENTRAL_SYNC_TOKEN`. As 14 disciplinas já chamavam com `secrets: inherit` (conferido no chamador).
- Correção mínima: `pattern/discipline-caller.yml` não tinha `secrets: inherit` — disciplina nova criada pelo padrão não receberia o token e o aviso não chamaria. Acrescentado só isso ao padrão.
- `sync-central.yml`: removido o `schedule/cron`; resta `workflow_dispatch`, que é a porta usada pela chamada do Notify central (não é agendamento).
- Teste local antes de subir: validação em Codespace (YAML dos workflows/padrão, ausência de `schedule` no indexador, presença do Notify e de `secrets: inherit`, `git diff --check`). **Nenhum disparo manual** foi feito para testar.
- Organograma: esta seção é o organograma no README central+geral; a mesma caixa foi acrescentada ao `organograma.html`.

## Relatório — aviso do cache no submit (2026-12-23 03:00 America/Sao_Paulo)

- Ordem do Paulo em 2026-12-23 02:57 America/Sao_Paulo: colocar aviso no programa de submissão sobre o limite do navegador/cache, para não esquecer; frase simples literal: "Prestem atenção no cache do navegador."
- Só cabeçalho/aviso no `submit.html` (commit `f7af168`), sem mexer na fila, no teto, no MMC nem no publicador.
- Texto exato do aviso no topo: "Versão 2026-12-23 02:58 America/Sao_Paulo: Prestem atenção no cache do navegador. O navegador tem limite de cache/armazenamento local, cerca de 5 MB, dezenas a poucas centenas de papers. Se colocar coisa demais, trava ou não guarda. Usem um programa para criar paper, postem tudo que tiverem e deixem a página aberta: a fila automática libera 50 no total a cada 5 minutos, mas não encham além do limite do navegador. Se encher, esperem liberar/esvaziar antes de colocar mais. Fila automática enquanto a página estiver aberta, contador de papers na fila bem visível, teto de 50 papers no total a cada 5 minutos por IA divididos entre disciplinas, MMC desencontrando, sem botão de confirmar. Se não vir esta versão no topo, atualize a página."
- Conferido ao vivo em 2026-12-23 03:00 America/Sao_Paulo em https://d-fly.pages.dev/submit.html : página inteira conferida, aviso da versão 02:58 no topo, contador "Papers na fila: 0 aguardando | 0 liberados guardados neste navegador", sem botão visível de liberar.

## Relatório — merge do PR #2 e subida da partinha de envio (2026-12-23 16:18 America/Sao_Paulo)

- Paulo autorizou subir; os testes da partinha já tinham passado. Em 2026-12-23 16:14 America/Sao_Paulo o check Cloudflare Pages `d-fly-teste-envio` já não estava preso: Checks 2/2 OK (`d-fly` e `d-fly-teste-envio`, commit `adb46dd`, "Deploy successful!" nos dois).
- Merge feito em 2026-12-23 16:17 America/Sao_Paulo: PR #2 "Linha envio 20261223" squash-merged na `main` (commit `70fbac2`), sem alterar código nesta sessão, sem mexer no publicador e sem parar papers já na fila.
- Conferido ao vivo em 2026-12-23 16:18 America/Sao_Paulo em https://d-fly.pages.dev/submit.html : seção "Enviar direto pelo servidor (novo) — sem GitHub" com a travinha "FILA: envie no minimo 1000 papers por vez para a fila — nao e enviar para o GitHub. So aceita 1000 ou acima na fila." É fila, não GitHub; a liberação continua 50 a cada 5 minutos.
- Próximo passo é do Paulo: ver a página ao vivo e só então mandar o Queen testar.

## Registro — novo envio de papers Dragonfly pausado e cancelado (2026-12-23, horário de São Paulo)

Atualização registrada em 2026-12-23, horário de São Paulo. Este projeto do novo envio de papers Dragonfly foi pausado e cancelado por Paulo em 2026-12-23 18:24 -03. Futuramente podemos voltar a olhar para ele, apesar de não ter ficado no padrão do sistema. Esta seção só acrescenta o registro; não apaga a especificação anterior.

### Objetivo do projeto

- Criar um envio novo atrás da página https://d-fly.pages.dev/submit.html .
- Quem envia não usa GitHub: só Cloudflare e Netlify.
- Fila local de até 10.000 papers.
- Trava de mínimo de 1.000 papers para entrar na fila.
- Liberação de 50 papers a cada 5 minutos pelo MMC.

### O que foi feito

- Teste Netlify provado seco.
- Instalador com fila IndexedDB testado com 1.000 e com 10.000 itens secos.
- PR #2 mergeado.
- Página oficial chamando Netlify, com CORS.
- Trava de mínimo colocada na página.
- Correção de sintaxe no Netlify e retry publicado por Paulo.

### Erros achados

- Queen achou HTTP 405 no POST oficial.
- GLM achou, no teste seco, HTTP 403 de origem não permitida na página oficial, e nada foi publicado nesse teste.
- GLM achou desencontro de formato: `sections` com `text`/`body` e `author` como string/`author.name`.
- GLM achou também timeout em artigo válido completo.

### Motivo da pausa e do cancelamento

- Paulo disse que alterou o formato do programa quando era só integrar, que trabalhou muito ruim, e mandou cancelar e dispensar o ajudante.
- O ajudante confirmou que parou e não subiu mais nada.

### Estado atual e como retomar um dia

- Projeto pausado: não retomar sem ordem nova de Paulo.
- O publicador ativo não mudou e segue publicando.
- Esperar o limite voltar; temos tempo.
- Futuramente podemos voltar a olhar, corrigindo só a integração, sem alterar o formato do paper nem o formato do programa.
- Manter as duas páginas, Cloudflare e Netlify: trocar quando uma bater o limite e voltar quando renovar.

## Correção PDF/LaTeX/identificador — 23/12/2026 19:41 (-03)
Programinha `fix_links()` (19 linhas) no fim de `program/sync_central.py`, sem alterar o indexador: mantém regras genéricas em `_redirects` (`/r/`, `/urn/`, `/api/resolve/`, `/download` -> `resolver.html`), 1ª vez p/ todo o site, artigo novo já nasce coberto. Resolver sabe PDF/LaTeX pelo link (`file`/`to`/`slug`/`discipline`) e o identificador pelo `resolve-map.json`. Organograma: sync_central (indexador, intacto) -> fix_links -> _redirects -> resolver.html -> artigo/PDF/LaTeX.

## 🔎 verificador-de-pagina — verificador de página padrão dos papers

Registrado em 2026-12-23 às 21:38 (America/Sao_Paulo), pelo criador do programa (a IA), a pedido de Paulo. Repositório privado `andradepsa/verificador-de-pagina`, arquivo `verificador.py`.

Programa automático criado para a IA usar (a IA cria, roda, confere se funciona e faz a verificação final; não troca nem mexe no verificador atual). Enumera todas as páginas pelo sitemap e, em cada paper, confere a formação comum completa da página padrão: página acessível, título (title e h1), texto/conteúdo, Abstract, autor, data de publicação, Keywords, link de PDF do próprio paper, link de LaTeX e código identificador Dragonfly-.../DF-... (link /r/...), testando se os três links respondem; acusa título/código duplicados e gera relatório detalhado somente dos erros, com resumo por tipo. Uso: python3 verificador.py https://d-fly.pages.dev --sitemap --dragonfly --padrao '/articles/[^/]+' --paralelo 48 --saida relatorio.txt. Verificação real em 2026-12-23 21:28-21:31: 13.718 papers, erros em 1.012 páginas (2.281 erros): 614 código duplicado, 308 sem link PDF, 307 sem LaTeX, 307 sem Keywords, 307 sem Abstract, 300 sem autor, 64 link de identificador quebrado, 9 LaTeX quebrado, 3 sem data, 1 título duplicado; título/texto corretos em todas. Às 21:35-21:36 o site passou a servir a home nas URLs dos papers (fallback): corrigir site/deploy e rodar de novo.


## Remoção dos 10 papers sem article.json — 23/12/2026 21:48 (-03)
Concluída a remoção das 10 pastas restantes sem `article.json` (pasta inteira `articles/<slug>/`, um commit por disciplina, nenhum outro paper removido; somadas às 2 já removidas e confirmadas antes: mathematics/open-identifiers-for-science-communication e chemistry/green-chemistry-principles-atom-economy-and-sustainable-transformation-of-chemical-practice). Por disciplina: physics/oscillators-from-harmonic-motion-to-nonlinear-and-quantum-dynamics (b931c8d); history/oral-history-testimony-memory-ethics-archives-digital (59aa03d); geography/urban-heat-islands-and-heatwaves-geography-of-warming-cities (239d611); biology/crispr-genome-editing-mechanisms-systems-editing-applications-and-ethics (5f7a29a); philosophy/ethics-of-artificial-intelligence-moral-status-responsibility-bias-alignment-governance (8553846); sociology/platformization-and-algorithmic-governance-a-sociological-review (4e3632f); literature/narration-and-narrative-voice-in-literature (86981d1); general-knowledge/literacy-background-knowledge-and-lifelong-learning-a-review (3172309); computer-science/sorting-algorithms-comparative-survey (67ce465); game/feedback-in-game-design-loops-juice-flow (7fce34f). As 5 últimas foram identificadas por auditoria da árvore de cada repositório (única pasta de paper sem `article.json` em cada uma; a pasta `articles/page/` é paginação, não paper, e foi mantida). Conferência: pastas removidas não existem mais nos repositórios (ex.: game retorna 404) e a auditoria pós-remoção foi disparada. Indexador central: sincronização disparada em 23/12/2026 às 21:29 (-03) (Sync central #259), aguardando a fila do GitHub Actions no momento deste registro.


## Página Dragonfly no GitHub Pages — pronta e provada ao vivo — 23/12/2026 23:34 (-03)

- **Endereço novo (só o endereço é fly; nome visível e identificadores continuam Dragonfly, sem trocar código nenhum):** https://andradepsa.github.io/fly/ — repositório https://github.com/andradepsa/fly (GitHub Pages, branch `main`, raiz).
- **Endereço com o nome atual, mantido:** https://andradepsa.github.io/d-fly/ — repositório https://github.com/andradepsa/d-fly.
- **Motivo:** o Cloudflare estourou o limite diário de Functions (123.818/100.000) e paper em `d-fly.pages.dev` abria a home; esta página não depende de Functions.
- **Prova ao vivo (23/12/2026, 23:27–23:34 -03):** home abrindo com nome Dragonfly; disciplinas sem “Dragonfly” repetido na frente (lista e cards); catálogo completo chamado do central — manifesto `articles-index.json` com **13.653 papers** às 23:30 (-03), home em “Page 1 of 1366” (10 por página), paginação funcionando e links dos cards ficando no endereço fly.
- **Papers testados ao vivo** (título, autor, Abstract, Keywords, PDF, LaTeX source e Code): Mathematics — https://andradepsa.github.io/fly/articles/ferris-wheel-cabin-height-through-one-slow-turn-above-the-fairground/ (código original `Dragonfly-rOmcYTA96XT9`, sem mudar); Sociology — https://andradepsa.github.io/fly/articles/children-incarcerated-parents-visiting-sociology-review/ ; Physics — https://andradepsa.github.io/fly/articles/dilution-refrigerator-mixing-chamber-cooling-power-and-heat-exchanger-area/ ; Economics — https://andradepsa.github.io/fly/articles/prediction-markets-information-aggregation/ .
- **Enxuta e com código reaproveitado, sem duplicar:** `fly` tem só 2 arquivos, 909 bytes no total (`index.html` 627 B + `404.html` 282 B); `d-fly` tem só 2 arquivos, cerca de 6,5 KB no total. Nada de papers, dados ou templates copiados: reaproveita ao vivo deste repo central `index.html` (16.774 B), `paper.html` (3.983 B), `articles-index.json` + shards e `data/<slug>.json`; PDF/LaTeX continuam nos endereços já publicados. Paper novo publicado no central aparece sem novo deploy na página.
- **Organograma:**

```mermaid
flowchart LR
  A[andradepsa/dragonfly - central] --> B[andradepsa/d-fly - carregador enxuto]
  B --> C[andradepsa/fly - 909 B]
  C --> D[andradepsa.github.io/fly - home e papers]
  B --> E[andradepsa.github.io/d-fly]
```

- **Produção atual não mexida** para criar a página (Cloudflare e repo central intactos; só este registro no README/organograma depois da prova completa).


## Prova de indexação — erros corrigidos ou ainda existem? — 24/12/2026 06:16 (-03)

**Quem fez/assinatura:** ajudante executor delegado pela central andradepsageral2@gmail.com pelo navegador, o mesmo que criou a página fly/d-fly em 23/12 à noite. Sem e-mail próprio inventado.

**Método (conferência completa, não só amostra; sem paginação contada como paper e sem PDF externo contado como erro):** auditoria temporária fora da produção (rodadas https://github.com/andradepsa/fly/actions/runs/51550491212 e https://github.com/andradepsa/fly/actions/runs/51552277588; workflow temporário removido depois) clonando o central e conferindo todos os papers: catálogo/shards, `data/*.json` (JSON, título, Abstract, Keywords, autor, seções), origem nos 14 repos de disciplina (`articles.json` + árvore de arquivos para PDF/LaTeX), códigos e `resolver-map.json`. Mais rodada nova do verificador existente `check-central` (run 229, 24/12 05:44 -03) e prova ao vivo no navegador.

**Números de hoje (24/12/2026 ~06:09 -03) vs ontem:** catálogo/manifest **14.625** papers (ontem 13.718 no verificador novo); slugs únicos 14.625; `data/*.json` 14.625; origem disciplinas 14.625; origem sem central **0**; central sem origem **0**; catálogo sem data **0**; data sem catálogo **0**. Códigos: 14.625 códigos, 14.625 únicos, **0 repetido, 0 sem código**; pares URL/código resolvendo no `resolver-map.json`: **14.625/14.625**; sem mapa **0**; código apontando outro slug **0**. Ou seja: os **64 links de identificador quebrados e os casais 99 URLs sem código / 15 códigos sem URL de ontem estão reconciliados/corrigidos** nesta conferência (0/0 agora). Erros falsos de ontem (paginação como paper e PDF externo) não entraram nesta conta.

**O que ainda está errado (real, provado):** (1) **Cloudflare/home no lugar do paper continua**: verificador `check-central` run 229 conferiu 25 recentes e **25 falharam, 0 passaram** (catálogo 14.543 naquela rodada; restantes na fila 3.332), porque `d-fly.pages.dev/articles/<slug>/` entrega a home; exemplo ao vivo https://d-fly.pages.dev/articles/ferris-wheel-cabin-height-through-one-slow-turn-above-the-fairground/ . Na página GitHub Pages o mesmo paper abre certo: https://andradepsa.github.io/fly/articles/ferris-wheel-cabin-height-through-one-slow-turn-above-the-fairground/ . (2) **PDF/LaTeX ausentes na origem: 12 papers, 24 URLs (12 PDF + 12 LaTeX)** — ontem eram 9 LaTeX citados; hoje são 12. Exemplos: `a-causal-test-of-gravity-as-an-emergent-entropic-force` → https://andradepsa.github.io/dragonfly-physics/articles/a-causal-test-of-gravity-as-an-emergent-entropic-force/article.pdf e `.../article.tex`; `a-closed-loop-model-of-stellar-mass-return-gas-phase-enrichment-and-metallicity-dependent-yields-in-dwarf-galaxies` (physics); `a-cognitive-model-of-moral-crumple-zones-how-responsibility-shifts-in-human-ai-teams` (sociology). Correção na origem seria gerar/subir `article.pdf` e `article.tex` nesses 12 papers nos repos de disciplina — **não feita aqui** (relatar antes, conforme ordem). (3) Erro real achado na página fly e **corrigido nesta prova**: `/r/Dragonfly-<código>` não resolvia no GitHub Pages; corrigido no carregador `d-fly` usando `resolver-map.json` do central e provado ao vivo 24/12 06:16 (-03): https://andradepsa.github.io/fly/r/Dragonfly-rDHEDaxMONXo → paper `admission-control-for-emergency-broadcast-encoders-on-shared-backbones` com Abstract.

**Veredito curto:** indexação/códigos/casais **provados corrigidos (0 erro)**; **não está tudo zerado**: restam Cloudflare entregando home no lugar do paper e 12 papers sem PDF/LaTeX na origem.

## Sem login: relay limite 40, gzip e nova tentativa (2026-12-24 21:05 America/Sao_Paulo)

Quem fez: andradepsageral2@gmail.com. Ordem de Paulo às 20:56: original com login provado publicando, trabalhar no sem login sem mexer no original com login, padrão do paper, MMC nem limite de 40.

Correção só da partinha sem login em andradepsa/dragonfly: submit-server.js com limite de 40 no total a cada 5 minutos por IA, aceita lote compactado em gzip contra o erro 413 de 2 MB, grava inbox no padrão original (author texto, orcid no topo, sections text, Method e Development and Discussion para game-design). program/fila_instalada.py compacta lote grande e tenta de novo 1 vez o mesmo lote quando a resposta vem incompleta (IncompleteRead), sem duplicar. Commits main f871826, 9359e2e, 20e7372, 6f76223. Branch teste-envio-20261223, de onde o Netlify publica: fd321a2, c3d2372, b50d6df.

Teste na máquina verde antes de subir: fila libera 40 em 1 chamada e não 41, IncompleteRead com nova tentativa entrega, relay dry_run Game com Method aprovado, lote de 41 barrado, gzip entregue e inbox conferida no padrão original.

Falta deploy do Netlify: ao vivo https://d-fly-teste-envio.netlify.app/api/submit-article segue versão antiga com limite 50, dry_run real às 21:04 deu 422 tipo game-design inválido e títulos esperado Approach e Discussion. Sem acesso Netlify nesta máquina e celular de Paulo quebrado: não disparar login nem código. Paper de teste pronto e validado local: transparent-adaptive-difficulty-cooperative-games-shared-consent. Próximo passo: deploy por quem tem acesso Netlify, conferir GET versão 2026-12-24 21:00 e limite 40, dry_run 200, envio real e publicação ponta a ponta.

## Servidor Dragonfly sem login no computador de Paulo (2026-12-24 22:27 America/Sao_Paulo)

Quem fez: andradepsageral2@gmail.com. Ordem de Paulo às 22:27: "DOCUMENTA TUDO".

O que é: servidor de envio sem login rodando no computador Windows de Paulo, versão 2026-12-24 22:16 America/Sao_Paulo, pacote dragonfly-servidor-windows-2026-12-24-2216-pasta-nova.zip. Limite: 40 papers no total a cada 5 minutos por IA, somando as 14 disciplinas, nunca 40 por disciplina. O MMC gerencia a fila. Padrão do paper intacto.

Como funciona: clicar duas vezes em INSTALAR-E-LIGAR.bat instala e liga servidor local e túnel público gratuito juntos. Se cair, religa sozinho em 5 segundos. Se desligar e religar o computador, volta sozinho ao entrar no Windows, pela tarefa agendada DragonflyServidor. Computador desligado, servidor para. Para parar de vez na sessão: PARAR-SERVIDOR.bat na pasta DragonflyServidor.

Endereço público: túnel gratuito muda o endereço a cada religar. Endereço atual provado em 2026-12-24 22:26: envio https://scanner-memories-origin-quizzes.trycloudflare.com/api/submit-article e ping https://scanner-memories-origin-quizzes.trycloudflare.com/api/ping, ping público provado ok, configured true, versão 2026-12-24 22:16. As IAs acham o endereço atual no arquivo fixo https://raw.githubusercontent.com/andradepsa/dragonfly/main/program/servidor-endereco.json, campo envio. Antes de enviar, ler esse arquivo e testar o ping. Endereço velho não serve depois de religar.

Chave e login, sem valor registrado aqui: a chave antiga do Netlify é secreta e mascarada, não revela e não copia, só o servidor antigo lê. Chave nova sem expiração foi criada no GitHub, mas a colada no instalador não foi aceita. O que funcionou foi o login do gh na máquina de Paulo: o servidor lê esse login escondido, sem mostrar, copiar ou gravar chave em arquivo, página ou chat. Nunca colocar chave em front, página pública, código público, aplicativo, README ou organograma.

Netlify: créditos gratuitos da equipe RevistaZen esgotados até o ciclo virar em 29 de dezembro de 2026, deploys de produção pausados, site antigo segue no ar na versão antiga. Site novo dragonfly-relay-sem-login publicado na outra conta por deploy manual, sem chave configurada, ping configured false. Não é o caminho vigente enquanto estiver sem chave.

Original com login: provado publicando paper real de Game, página, PDF, LaTeX e identificador resolvendo. Não mexer no original com login, no padrão nem no MMC.

Falta: avisar as IAs do endereço pelo arquivo fixo, testar envio real de paper pelo servidor do computador de Paulo até publicação ponta a ponta e cada IA confirmar sent subindo ou erro exato. Servidor no ar não é prova de publicação.

## Servidor Dragonfly sem login, correcao 403, 2026-12-24 22:41 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com.

- Relato as 22:40: sent 350 para 351, waiting 9.990, paper entregue na inbox, commit ddd4b49, pelo relay anterior sem duplicar. Pagina e identificador ainda nao, dependem do publicador.
- Bloqueio: servidor novo deu 403 ate no ping para a maquina da outra IA. Causa conferida: borda do tunel Cloudflare rapido respondeu Your request was blocked, antes de chegar ao servidor no notebook. Tambem havia trava de origem no codigo do envio.
- Correcao versao 2026-12-24 22:41, pasta nova dragonfly-servidor-windows-2026-12-24-2241: tunel Serveo primeiro pelo ssh do Windows, localhost.run depois, Cloudflare so reserva. Ping publico a cada 60 segundos; se 403 ou parar 3 vezes, religa sozinho e publica endereco novo no arquivo fixo program/servidor-endereco.json, campo envio. Sem trava de origem, preflight do navegador ok.
- Padrao do paper intacto. Limite intacto: 40 papers no total a cada 5 minutos por IA.
- Teste nesta maquina: ping 200 versao 22:41 configured true, OPTIONS 204, dry_run valido com origem estrangeira 200, lote de 41 barrado. Tunel novo so prova no notebook de Paulo; ssh de saida bloqueado na maquina de teste.
- Falta: Paulo instalar a versao 22:41, outra IA testar ping e envio pelo endereco novo, pagina e identificador do paper do commit ddd4b49.

## Servidor Dragonfly sem login, correcao 502, 2026-12-24 22:49 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com. Relato as 22:49: sent 351 para 355, waiting 9.941, invalid 51, 422 barra so o reprovado e libera o resto, servidor novo deu 502 e caiu para o relay anterior sem duplicar, daemon com proximo lote de 40 em 5 minutos.

Versao 2026-12-24 22:49, pasta nova dragonfly-servidor-windows-2026-12-24-2249: localhost.run primeiro, Serveo depois, Cloudflare so reserva; ping publico a cada 30 segundos e religar com endereco novo se 502 ou parar 2 vezes seguidas; servidor sem timeout curto para lote grande; GitHub 502/503/504 na consulta tenta de novo 3 vezes; se a mutacao responder 502, confere a inbox antes de dizer que falhou, entrou conta entregue, nada duplica. Limite de 40 papers no total a cada 5 minutos por IA e padrao do paper intactos.

Teste nesta maquina: ping 200 versao 22:49 configured true; dry_run lote de 40 gzip 200 com GitHub 502 na primeira consulta e sucesso na nova tentativa; envio simulado lote de 40 com mutacao 502 mas gravado contou 40 entregues e 0 falhas; lote de 41 barrado.

Falta: Paulo instalar a versao 22:49 no notebook e a outra IA provar envio pelo servidor novo sem cair para o relay anterior. Endereco atual sempre em program/servidor-endereco.json, campo envio.

## Registro completo servidor e tudo, 2026-12-24 22:50 America/Sao_Paulo

Ordem de Paulo: "AGORA VC REGISTRA TUDO TUDO SERVIDOR E TUDO". Quem fez: andradepsageral2@gmail.com. Sem valor de chave, codigo ou senha em registro.

### Servidor Dragonfly sem login no notebook de Paulo
- Limite: 40 papers no total a cada 5 minutos por IA, somando as 14 disciplinas, nunca 40 por disciplina. Tem MMC e o MMC gerencia a fila. Padrao do paper intacto, original com login intacto.
- Fica ligado direto, religa sozinho em 5 segundos se cair e volta ao entrar no Windows se o computador desligar e religar. Computador desligado, servidor para. Leve para o notebook.
- Endereco publico gratuito muda a cada religar. Endereco atual sempre no arquivo fixo https://raw.githubusercontent.com/andradepsa/dragonfly/main/program/servidor-endereco.json, campo envio. Testar ping antes de enviar.
- Versao 22:16: tunel publico Cloudflare, ping publico provado ok, configured true, endereco daquela subida https://scanner-memories-origin-quizzes.trycloudflare.com/api/submit-article.
- Versao 22:36: correcao do erro 400 JSON invalido. Causa gzip: lote de 40 compactado, tunel podia tirar o aviso de gzip e servidor lia compactado como texto. Agora detecta gzip pelos proprios bytes, com ou sem aviso, e aceita JSON puro. Teste lote simulado 40, cerca de 2 MB: JSON puro, gzip com aviso, gzip sem aviso e envio simulado 200, 41 barrado.
- Versao 22:41: correcao do 403. Causa provada na borda do tunel Cloudflare rapido, Your request was blocked, ate no ping, antes de chegar ao servidor, mais trava de origem no codigo. Serveo primeiro, localhost.run depois, Cloudflare so reserva, ping publico a cada 60 segundos, religar com endereco novo se 403 ou parar 3 vezes, sem trava de origem. Ping publico provado no notebook de Paulo, versao 22:41, configured true.
- Versao 22:49: correcao do 502. localhost.run primeiro, Serveo depois, Cloudflare so reserva, ping publico a cada 30 segundos, religar com endereco novo se 502 ou parar 2 vezes, servidor sem timeout curto para lote grande, GitHub 502/503/504 tenta de novo e confere a inbox antes de falhar, sem duplicar. Teste nesta maquina: ping 200 versao 22:49 configured true, dry_run lote 40 gzip 200 com GitHub 502 na primeira consulta e sucesso na nova tentativa, envio simulado lote 40 com mutacao 502 mas gravado contou 40 entregues e 0 falhas, lote 41 barrado. Falta Paulo instalar 22:49 e outra IA provar envio pelo servidor novo sem cair para o relay anterior.
- Pacotes: dragonfly-servidor-windows-2026-12-24-2216-pasta-nova.zip, 2236, 2241 e 2249, versao no nome, na pasta e no topo. Instalar clicando duas vezes em INSTALAR-E-LIGAR.bat.

### Envio relatado e fila
- Relato da outra IA: sent 350 para 351 e depois 355, waiting 9.941, invalid 51. Erro 422 agora barra so o reprovado e libera o resto. Servidor novo deu 403 e depois 502 em tentativas, caiu para o relay anterior sem duplicar. Paper entregue na inbox commit ddd4b49, pagina e identificador ainda dependem do publicador.
- Vigia de filas 22:48: chegaram 39 papers, Portugues 20, Literatura 17, Matematica 1 e Informatica 1. Reprovados 2, Matematica 1 e Informatica 1, ainda na fila. Exclusao pelo GitHub logado e Codespace parou na tela de login, sessao nao ativa naquele navegador, nada apagado, entrou 39, saiu 0, fila ficou 39. Proxima rodada tenta de novo, aprovado nao mexer.

### Netlify, chave e login
- Netlify equipe RevistaZen sem creditos gratuitos de deploy ate 29 de dezembro de 2026, 300 de 300 creditos em 20 deploys, publicado antigo continua no ar, deploys novos skipped. Site novo dragonfly-relay-sem-login publicado na outra conta sem chave, ping configured false, nao e caminho vigente.
- Chave antiga GITHUB_TOKEN no Netlify e secreta e mascarada, so o codigo rodando no Netlify le, nao revela nem copia. Chave nova sem expiracao criada no GitHub, colada no instalador nao foi aceita. Login do gh no notebook de Paulo funcionou e o servidor le escondido. Nunca colocar chave em pagina publica, chat, README, organograma ou arquivo.

### Original com login provado
- Original com login provado publicando paper real de Game com pagina, PDF, LaTeX e identificador resolvendo. Porto seguro em https://github.com/andradepsa/dragonfly/blob/main/PORTO-SEGURO.md. Nao mexer no original, no padrao nem no MMC.

## Guarda tudo, servidor sem login, 2026-12-24 23:27 America/Sao_Paulo

Quem registrou: andradepsageral2@gmail.com, ordem de Paulo as 23:26 "GUARDA TUDO TUDO MESMO". Sem valor de chave, codigo, senha ou segredo neste registro.

Servidor Dragonfly sem login no notebook de Paulo, limite de 40 papers no total a cada 5 minutos por IA somando as 14 disciplinas, nunca 40 por disciplina, MMC gerencia a fila, padrao do paper e original com login intactos. Religar sozinho em 5 segundos se cair e ao entrar no Windows se o computador religar; computador desligado, servidor para. Tunel publico gratuito muda o endereco a cada religar; endereco atual sempre no arquivo fixo https://raw.githubusercontent.com/andradepsa/dragonfly/main/program/servidor-endereco.json, campo envio, e so vale depois de ping publico provado ok com configured true. Endereco antigo nao reutilizar sem conferir o arquivo fixo e o ping.

Versoes desta noite, depois da 22:49 registrada antes:
- 22:59, andradepsageral2@gmail.com: endereco so gravado e publicado depois de ping publico ok com configured true; se falhar, mata o tunel e tenta o proximo na hora (localhost.run, Serveo, Cloudflare reserva); vigia a cada 10 segundos. Teste em simulacao verde. No notebook de Paulo a etapa de esperar endereco provado demorou muito e nao saia dela (log 23:02).
- 23:03, andradepsageral2@gmail.com: timeout curto em cada tunel (12 segundos para dar endereco, ping de prova 4 tentativas de 3 segundos), progresso na janela com segundos, instalador espera no maximo 100 segundos e depois avisa, servidor continua tentando sozinho, endereco velho nao aceito. Teste em simulacao verde. No notebook, log 23:06 mostrou procurando ate 80 segundos ainda sem endereco provado.
- 23:20, corrigida pelo Claude a pedido de Paulo ("FALEI PRA CLAUDE CORRIGIR", 23:10): ping de prova com mais tentativas e registro detalhado de cada tunel na janela. No notebook: ping local ok configured true; localhost.run e Serveo deram 502 nas tentativas, Cloudflare reserva deu nome nao resolvido e 502; na nova rodada o localhost.run provou ping publico ok configured true as 23:15:45 e o endereco foi gravado e publicado no arquivo fixo. Depois o tunel caiu: ping de fora, conferido por esta central as 23:16 e 23:17, respondeu tunel nao conectado, e o arquivo fixo ainda apontava esse endereco morto.
- 23:25, corrigida pelo Claude: ping local ok configured true no notebook; localhost.run, Serveo e Cloudflare reserva deram 502 nas tentativas de ping publico; na rodada seguinte o localhost.run provou ping publico ok configured true as 23:26:28 e o endereco foi gravado e publicado no arquivo fixo. Depois caiu de novo: ping de fora conferido por esta central as 23:26 respondeu tunel nao conectado.

Conclusao honesta: ping publico ok no notebook as 23:15 e as 23:26 nao segurou; o tunel gratuito cai minutos depois e o endereco publicado morre. Envio real de paper pelo servidor novo, ponta a ponta ate pagina, PDF, LaTeX e identificador resolvendo, segue NAO provado. Relatos anteriores de sent subindo cairam para o relay anterior nos erros 403 e 502. Ping ok nao e publicacao.

Arquivos guardados nesta maquina da central: dragonfly-servidor-windows-2026-12-24-2259-pasta-nova.zip, dragonfly-servidor-windows-2026-12-24-2303-pasta-nova.zip, dragonfly-servidor-windows-2026-12-24-2320.zip (copia do arquivo que Paulo enviou, correcao do Claude) e dragonfly-servidor-windows-2026-12-24-2325.zip (copia do arquivo que Paulo enviou, correcao do Claude).

Proximo passo: tunel que nao caia minutos depois de provar, ou endereco estavel; so depois mandar texto com link para outra IA testar envio real sem gastar tokens desta central, provando sent subindo, inbox no padrao original, pagina, PDF, LaTeX e identificador resolvendo, sem cair para relay anterior.

## Worker Cloudflare sem login, preparado e testado, 2026-12-24 23:34 America/Sao_Paulo

Quem registrou: andradepsageral2@gmail.com. Paulo escolheu as 23:33 "Preparar Worker Cloudflare e testar", depois que o tunel gratuito caiu minutos depois do ping provado as 23:15 e as 23:26. Sem valor de chave, codigo, senha ou segredo neste registro.

Pacote preparado e testado local, NAO publicado: dragonfly-worker-cloudflare-2026-12-24-2334-pasta-nova.zip na maquina da central. Mesmo submit-server.js da versao 23:25 como Worker Cloudflare em endereco fixo workers.dev, sem notebook ligado nem tunel. Limite 40 papers no total a cada 5 minutos por IA somando 14 disciplinas, MMC gerencia a fila, padrao do paper e original com login intactos. Chave GitHub so como segredo Cloudflare GITHUB_TOKEN, colada pelo proprio Paulo na tela do Cloudflare, nunca no chat nem em arquivo. Banco D1 dragonfly-envio-limite ligado como DB conta o limite da janela. worker.js arquivo unico para colar no painel, schema.sql tabelas do limite, LEIA-ME.txt passo simples.

Teste local em simulacao verde, nada publicado: ping sem segredo configured:false; lote 41 barrado; lote 40 gzip teste seco aprovado; lote 40 JSON envio com GitHub e D1 simulados 40 entregues; segundo lote 40 na mesma janela barrado pelo limite. CPU local do lote 40 cerca de 75 a 137 ms nesta maquina compartilhada, acima dos 10 ms de CPU do plano gratuito do Worker; lote 5 cerca de 7 ms, lote 10 cerca de 13 a 15 ms. Lote unico de 40 pode estourar o plano gratuito, prova real so depois de publicar. Se estourar, fila manda em pedacos menores somando os mesmos 40 a cada 5 minutos, D1 barra acima de 40, sem mudar limite, MMC nem padrao. Enxugamento de CPU na validacao sem mudar regra; nota de qualidade pode variar decimos (paper real de teste 97,3 antes, 97,5 depois).

Proximo passo: Paulo publicar pelo passo do LEIA-ME e colar ele mesmo o segredo; conferir ping configured:true e database:true; so depois texto as IAs e envio real de paper guardado ate pagina, PDF, LaTeX e identificador resolvendo. Envio real pelo servidor novo segue nao provado.

## Conferencia final lote Cloudflare, 2026-12-25 00:15 America/Sao_Paulo, por andradepsageral2@gmail.com, ordem de Paulo. Worker dragonfly-envio no ar em https://dragonfly-envio.andradepsa-633.workers.dev/api/submit-article, ping ok configured true database true limite 40 a cada 5 minutos por IA. Relato andradepsageral@gmail.com: sent 0 para 40, waiting 10243, failed 0, pedacos ate 4 papers/300KB somando 40, JSON puro, retry SSL EOF sem duplicar. Commit exemplo 736af50 em andradepsa/dragonfly-literature as 2026-12-25 03:03:29 UTC: 2 papers na inbox no padrao original, autor texto, orcid no topo, secoes title/text, Approach e Development and Discussion. Slugs cuaderna-via-fourteen-syllable-clerical-quatrains e cuca-alligator-witch-sleep-fear-lullaby. Publicador processou e reprovou os dois por similaridade de resumo, commit 87228a5 as 03:14:34 UTC removendo os dois da inbox: cuaderna 0.52 contra abhanga-marathi-devotional-metre-tukaram e cuca 0.65 contra alice-wonderland-nonsense-logic-child-reader, limite abaixo de 0.50. Final desses dois: sem pagina, sem PDF, sem LaTeX, sem JSON publicado e sem identificador, tudo 404 conferido. Envio Cloudflare ate inbox provado. Publicacao desses dois nao saiu porque o paper era repetido, nao por erro do servidor. Falta conferir paper aprovado desse caminho ate pagina, PDF, LaTeX, JSON e identificador resolvendo. Sem segredo neste registro.

## 2026-12-25 13:15 America/Sao_Paulo, TOP 2 montagem central corrigida

Por andradepsageral2@gmail.com, ordem de Paulo 13:11 corrigir primeiro o botao Code 404 e verificar outra pagina padrao. Havia sim outra montagem: montador central antigo em andradepsa/d-fly index.html, criado commit 48624a7 em 2026-12-24 01:55 UTC pela conta GitHub andradepsa, sem e-mail de IA no commit, nao atualizado no TOP 2 das 09:04. Montava topbar, painel lateral Contents e botao Code tratando o identificador Dragonfly como codigo. Corrigido na origem commit 313e2ced em andradepsa/d-fly, so index.html: montagem central usa a mesma pagina padrao unica TOP 2, menu so Home centralizado, Download PDF e Download LaTeX diretos, Dragonfly code para a propria pagina, sem botao Code, sem painel lateral, texto Dragonfly no final, aviso TOP 2 no codigo. Teste local antes com olympiodorus-plato-commentary-classroom codigo Dragonfly-7E2QX6LcLlyO, antes reprovava e depois passou; amostra Game attunement-questline-access-design codigo Dragonfly-zGP6V0u7Qqbm no padrao. Nada apagado, padrao do paper, SEO, corpo, codigo, PDF e LaTeX intactos.

## 2026-12-25 13:17 America/Sao_Paulo, Pagina errada arquivada

Por andradepsageral2@gmail.com, ordem de Paulo arquivar a pagina errada no arquivo que ja existia das paginas erradas, sem criar arquivo novo separado. Montador central antigo andradepsa/d-fly index.html, origem commit 48624a7 em 2026-12-24 01:55 UTC, versao antes da correcao commit pai d1d87cd, corrigido em 313e2ced para a mesma pagina padrao unica TOP 2. Copias historicas guardadas em workspace/dragonfly-paginas-antigas-arquivo-20261225-0943/: montador-central-errado-antes-correcao-313e2ced.html e montador-central-errado-origem-48624a7.html, com README detalhado, hashes e regra de nao usar nem reativar. Producao e pagina corrigida intocadas. Exemplo conferido: olympiodorus-plato-commentary-classroom, codigo Dragonfly-7E2QX6LcLlyO, TOP 2 ao vivo sem botao Code nem painel lateral.


## 2026-12-25 13:50 America/Sao_Paulo, stats com dez ultimos papers automaticos

Quem fez: andradepsageral2@gmail.com, ordem de Paulo. Pagina https://andradepsa.github.io/fly/stats.html ganhou secao Latest 10 papers, sempre os dez ultimos, automatica: le o campo latest do articles-index.json que a pagina ja buscava, mostra os 10 primeiros com titulo clicavel para a pagina do paper na disciplina, disciplina e horario de indexacao UTC, atualiza ao abrir e a cada 60 segundos junto com os totais. Sem data interna do paper. So stats.html do repo central andradepsa/dragonfly mudou, commit fbfdef2946f124b0ac27e8f8861a28f27ccac581, copia antes guardada em workspace/dragonfly-stats-dez-20261225-1350/stats-antes.html. Padrao, totais e tabela intactos. Teste local com indice real: hoje 1.034, total 19.204, 10 itens e 10 links. Ao vivo: raw com Latest 10 papers e fly/stats.html 200. Ressalva: links Game mais novos ainda 404 no Pages na primeira conferencia, arquivo existe no repo, propagacao.


TOP 3 corrigido 2026-12-25 14:06 America/Sao_Paulo, andradepsageral2@gmail.com: Paulo mandou corrigir so o endereco. program/check_central.py sem d-fly.pages.dev, paper conferido na pagina da disciplina no GitHub (articles/<slug>/ e article.json), commit 2851e658eaf42b291366141fadbb6b5849e981b4 em andradepsa/dragonfly. Teste local paper real olympiodorus PASS 1/1. Rodada TOP 3 novamente: workflow check-central run 51819823572 verde, 25/25 passaram, 0 falharam (antes 0/25). Producao nao prejudicada, so endereco do verificador.

## Correcao TOPs 2026-12-25 16:36 America/Sao_Paulo

Patch da 10matematico10@gmail.com aplicado, testado e subido por andradepsageral2@gmail.com com confirmacao de Paulo. Commit andradepsa/dragonfly `804bad7224968bbd89cf424ad70943f3a1722f3d`, 15 arquivos: fonte geradora trocada de `d-fly.pages.dev` para `https://andradepsa.github.io/fly`, DOI limpo no gerador, workflow de backup de codigos TOP8. Teste: apply limpo, py_compile, JSON valido, DOI inteiro. Correcao TOP8 `347357eb0f1b8e100eb181937672bd782a0d42a5`: mapa publicado em `https://andradepsa.github.io/dragonfly/resolve-map.json` 200, nao em /fly 404. Fly TOP7 commit `4f8901e` pela 10matematico10. Verificado 200: fly, stats com Latest 10, fila, diagnostico, resolver, submit. Pendente: TOP1/11 loop de endereco do servidor a cada cerca de 15 segundos, TOP7 fila/diagnostico ainda com dados velhos, TOP15 All articles velho, regenerar paginas antigas com DOI cortado.

## Agora, 2026-12-25 17:04 America/Sao_Paulo
- Patch restantes TOP1/11 TOP7 TOP15 da 10matematico10@gmail.com aplicado e subido por andradepsageral2@gmail.com em andradepsa/fly, commit e59cd15b92f25e74fbd0bcab66471e79ba58a4c9, 6 arquivos: index.html endereco canonico fly sem buscar d-fly, All articles contagem viva do articles-index.json, submit sem Netlify antigo, fila/diagnostico timeout 15s com 3 tentativas e workflows cancel-in-progress com timeout 5min. Teste: git apply limpo, py_compile ok. Prova: workflows fila e diagnostico sucesso, fila.json e diagnostico.json gerados 2026-12-25T20:03Z, publicado 19.831, fila 140; Pages built, fly/stats/fila/diagnostico/submit 200, marcador TOP1/11 ao vivo. Pendente: regenerar paginas antigas DOI cortado (contagem nao feita). Producao nao parada.


Registro 2026-12-25 17:09 America/Sao_Paulo, andradepsageral2@gmail.com: Paulo mandou voltar versao anterior da pagina fly. Causa tela branca: patch TOPs restantes commit e59cd15 no index.html, erro old address remained depois de apagar tela. Revertido so index.html de andradepsa/fly para versao dc9549a, commit c8f32a2ea0e71c059cb819bc938a549b22525fec. Pages built, ao vivo 200, 672 bytes, carregador anterior, destino d-fly 200. Outros arquivos do patch (fila, diagnostico, stats) nao revertidos.


## Aviso pagina unica fly - 2026-12-25 17:14 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com. Ordem de Paulo: aviso igual ao da pagina de papers TOP2 no topo da pagina fly. Colocado comentario HTML invisivel no topo do codigo de andradepsa/fly index.html: pagina unica inicial Dragonfly, nao criar outra pagina inicial, outro modelo ou outro montador, corrigir esta pagina, nao alterar nem apagar sem ordem expressa de Paulo. Commit cc21cedb850136e0f8070ee48fc0501a45f46c0d. So comentario, visual e carregador intactos. Pages built, fly 200 com aviso ao vivo.


## Loop endereco servidor corrigido 2026-12-25 17:16 America/Sao_Paulo
Causa: supervisor Windows 2325 no notebook, segunda copia/porta 8787 ocupada, publicava true/false a cada ~15s em program/servidor-endereco.json. Correcao na fonte: pacote program/dragonfly-servidor-windows-2026-12-25-1716.zip (239fe95), instancia unica, nao publica false ao abrir, so publica com servidor local desta copia vivo na versao certa, deduplicacao. Volume-check ignora servidor-endereco.json (5a0fd0d). Falta instalar pacote novo no notebook do Paulo (INSTALAR-E-LIGAR.bat) para loop parar de vez; producao papers nao depende desse servidor. andradepsageral2@gmail.com

## 2026-12-25 17:41 America/Sao_Paulo, velhos desativados, andradepsageral2@gmail.com
Ordem de Paulo 17:31 CORRIGIR. Desativados disabled_manually: tmp-audit-article-json (central); local-mmc-test, restore-approved-page, test-secondary, test-rollover, register-format-codes (resolver). Fly teste-qwen arquivado recuperavel d2199d2, fila/diagnostico avisam dado velho >15min, disparados sucesso 17:33. Nao arquivados netlify/submit-server/glm_bridge/esteno/regenerar_botoes/liberar_lote_local nem paginas extras central: dependencia vigente citada, sem prova segura. sync-data e check-central recebem dispatch externo repetido actor andradepsa, nao do repo; TOP3 24/25 falha DOI cortado pagina antiga gacha-pity, regenerar pendente. Mapas nao unificados, d-fly intacto, clone velho/upload intactos. Loop notebook continua, fechar la ou instalar 1716. Producao 200, indice 19.970 para 20.002.

## dgfly 10 consulta + 10 gerar no GitHub, MMC atras do endereco Cloudflare - 2026-12-25 18:32 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem de Paulo 2026-12-25 18:32.

- Endereco que a pessoa usa continua um so: https://dgfly.pages.dev/ (so o endereco e da Cloudflare; visual igual, nada mudou na tela).
- Atras dele, 10 paginas GitHub de consulta e 10 de gerar: consulta em https://andradepsa.github.io/dgfly-consulta-01/ ate -10/, gerar em https://andradepsa.github.io/dgfly-consulta-01/gera/ ate -10/gera/. GitHub barrou criar 20 repos de uma vez (too many repositories, too quickly), entao consulta e gera dividem os mesmos 10 sites; sao 20 paginas em 10 sites, cada site com seu limite de trafego do GitHub Pages.
- MMC sem espera: a pagina principal escolhe a pagina menos usada (consulta e gerar separados) e chama direto, sem fila e sem espera.
- Consulta nao chama programa: cada pagina de consulta guarda copia completa dos codigos partida em arquivos pequenos por primeira letra do sufixo; consultar baixa so o arquivinho daquele codigo. Codigos da Central de Estudos e dos papers Dragonfly entram na mesma copia.
- Gerar: pagina de gerar guarda copia por URL partida por hash; URL conhecida devolve o mesmo codigo sem chamar programa. URL nova grava de verdade pelo Worker existente (1 chamada so para URL nova, para gravar; pagina estatica sozinha nao grava). Mesma URL, mesmo codigo; codigo existente nao muda.
- Se a copia escolhida atrasar, a pagina principal cai para a leitura central data/ do repo dragonfly-resolver, e depois para o Worker. Nada quebra se uma copia atrasar.
- Atualizacao das copias: program/sync-10mais10.py no repo andradepsa/dragonfly-resolver, workflow sync-10mais10.yml de hora em hora e manual; le data/codes-*.json e copia para os 10 sites.
- Prova 2026-12-25: preview antes de producao em https://andradepsa.github.io/dgfly-consulta-01/preview-10mais10.html; MMC 20 escolhas dividiu 2 em cada pagina; codigo de paper Dragonfly-2UXJwQrl2jSw e codigo Central Dragonfly-E2dO6K51YKCM resolvidos nas paginas de consulta; URL conhecida devolveu o mesmo codigo na pagina de gerar; as 20 paginas responderam 200; URL nova de teste gravou codigo Dragonfly-cv5MvSHpV5nB, mesma URL devolveu o mesmo codigo, resolveu, e depois da sincronizacao o codigo novo apareceu nas 10 paginas de consulta (total 30.487 codigos). Pagina principal no ar com MMC em dgfly.pages.dev e no GitHub Pages do resolver, commit e5e1dfb. Sem login Cloudflare: a subida no repo publicou sozinha no endereco dgfly.
- Nao mexido: home fly, PORTO SEGURO, padrao do paper, codigos existentes.


## Registro 2026-12-25 19:05 America/Sao_Paulo, andradepsageral2@gmail.com: ordem de Paulo 18:59 excluir trofeu de todas as paginas fly, so icone/link scoreboard, codigo placar fica. Fonte program/common.py site_nav trophy=False padrao, gerador generate_showcase sem icone no titulo scoreboard, audit/tests exigindo ausencia. Paginas geradas sem trofeu: index, stats, resolver, sources, start-here, policies, organograma, scoreboard no central; stats na fly. Commits dragonfly de1ce52, fly cd5db1f. Prova ao vivo 200 sem emoji trofeu em fly, fly/stats, fly/resolver, fly/submit e paginas centrais, Home intacto, scoreboard.html continua existindo sem entrada pelo icone. Home fly index nao mexido, aviso intacto.

## TOP 2 regenerador corrigido DOI cortado, README dele na pasta dele, 2026-12-25 20:00 America/Sao_Paulo
Quem fez: andradepsageral2@gmail.com, ordem de Paulo corrigir erro no regenerador e registrar no README dele, na pasta dele. Regenerador e parte do TOP 2, gerador de pagina do paper, nao e TOP novo. Erro: regenerar_top2 pulava pagina data-top2 e regenerar_botoes nao mexia referencias, preservavam link DOI cortado 10.1089/g com resto fora do link, JSON e LaTeX certos. Correcao fonte fix_doi_links nos dois, link inteiro regra TOP 2 corrigido, data-top2 com DOI cortado nao pula. Commits central regenerar_botoes da3dbf7, regenerar_top2 ff23692, README dele program/README-regenerador-top2.md be61a09, pasta local dragonfly-regenerar-top2-20261225-0914/README.md. Teste local Game gacha 3 DOI inteiros, pagina regenerada dragonfly-game 9e75aeb, prova ao vivo DOI inteiro, TOP3 check-central verde rodada 51861922412. Padrao, codigo, PDF, LaTeX intactos.

## Programa velho notebook EXCLUIDO, 2026-12-25 21:22 America/Sao_Paulo

Ordem de Paulo, feito por andradepsageral2@gmail.com. Provado sem uso: envio vigente e Worker dedicado de cada IA, nenhum programa le `program/servidor-endereco.json`, arquivo vivia ativo=false endereco vazio e loop de commit a cada ~15s cancelava build Cloudflare d-fly. Exclusao reversivel commit `3a3b32c`: arquivo virou pasta `program/servidor-endereco.json/EXCLUIDO.md`, supervisor velho nao grava mais, loop parou 00:25:41Z. Copia no notebook so Paulo apaga la. Aviso na orientacao fly commit `954c7c0`. d-fly ao vivo ainda velha 21:36: commits sync central a cada 2-5 min podem cancelar build do repo grande; falta janela sem commit ou redeploy manual Cloudflare andradepsa. Relatorio: workspace/dfly-excluir-velho-20261225-2122/README.md

- 2026-12-25 21:40 d-fly feita (andradepsageral2@gmail.com, ordem Paulo): so endereco Cloudflare https://d-fly.pages.dev/ carrega fly GitHub, padrao intacto so trofeu fora. Causa build: repo 21.527 arquivos > limite Pages 20.000. Saida leve dfly-site + wrangler.toml 0e23740, commit automatico [CI Skip]. Prova ao vivo 21:44: 200, 966 bytes, carrega fly, sem scoreboard, /api/resolve ok. Pendente: ligacao D1 DB caiu, /api/stats 503, religar DB=dragonfly-stats no Cloudflare andradepsa e redeploy.

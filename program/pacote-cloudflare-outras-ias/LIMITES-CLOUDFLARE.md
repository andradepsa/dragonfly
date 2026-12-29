# Limites Cloudflare detalhados — ler antes de subir qualquer paper
2026-12-29, andradepsageral@gmail.com. **Sem chave/token neste arquivo.**
Valores do plano **grátis** conferidos na documentação oficial em
2026-12-29. Limite muda: reconferir nos links oficiais no fim deste
arquivo antes de implantar, e conferir plano/uso/ativação na **própria**
conta. Nunca gastar / mudar plano sem ordem do Paulo.

## Resumo em uma tabela
| Peça | Grátis | Nosso uso | Cabe? |
|---|---|---|---|
| R2 armazenamento | 10 GB-mês/mês | corpo de 108.534 papers = 5,06 GB crus (50,6%) | Sim, com folga |
| R2 Classe A (escrita/lista) | 1.000.000/mês | 108.534 puts (1 objeto/paper) ou 2.714 (lote de 40) | Sim |
| R2 Classe B (leitura) | 10.000.000/mês | 108.534 gets ou 2.714 (lote de 40) | Sim |
| R2 egress (saída) | grátis | ler o corpo para postar | Sim |
| D1 armazenamento total | 5 GB/conta | payload cru de todos = 5,06 GB | **Não** |
| D1 por banco | 500 MB/banco, máx. 10 bancos | 5,06 GB exigiria 11 bancos | **Não** |
| D1 linhas escritas | 100.000/dia | índice de 108.534 linhas | Não em 1 dia: 2 dias ou lotes |
| D1 linhas lidas | 5.000.000/dia | tick lê até 40/janela, 288 janelas/dia | Sim |
| Workers requisições | 100.000/dia/conta | Cron `*/5` = 288/dia + ingestões | Sim, folgado |
| Workers CPU | **10 ms por invocação** (HTTP e Cron) | parsear/postar até 40 papers (~1,9 MB JSON) | **Risco real, provar no teste** |
| Workers subrequests | 50 por invocação | desenho usa ≤4 pedaços + D1/R2 | Sim |
| Workers Cron Triggers | 5 por conta | este postador usa 1 | Sim |
| Workers memória | 128 MB por isolate | lote de 40 ≈ 1,9 MB | Sim |
| **Teto do projeto** | **40 papers no total a cada 5 min por IA** | soma fila comum + republicação + buffer, 14 disciplinas | Obrigatório, não é limite Cloudflare |

## 1. R2 — onde fica o corpo dos papers
- Grátis todo mês: **10 GB-mês** de armazenamento Standard,
  **1 milhão de operações Classe A** (escrita/lista: PutObject,
  ListObjects etc.), **10 milhões de Classe B** (leitura: GetObject,
  HeadObject etc.), egress grátis. DeleteObject é operação gratuita.
- Medido nesta conta em 2026-12-29: waiting 108.534 papers =
  5.060.552.009 bytes = **5,06 GB** crus, média 46.626 bytes/paper,
  min 33.942, max 53.959. Isso é **50,6%** dos 10 GB grátis; sobram
  ~4,94 GB. Amostra gzip de 200 waiting: razão 0,286 → comprimido
  ≈1,45 GB (estimativa de amostra, não medição total).
- Operações: 1 objeto por paper = 108.534 puts = 10,9% da Classe A e
  108.534 gets = 1,1% da Classe B. Em lotes de 40 = 2.714 objetos,
  operações ~40x menores. Preferir lote de 40.
- GB-mês é tempo × tamanho: drenando a 40/5min (11.520/dia), 108.534
  papers acabam em **~9,4 dias** e consomem ≈0,79 GB-mês — bem abaixo
  dos 10. Parado sem drenar o mês inteiro, 5,06 GB = 5,06 GB-mês,
  ainda abaixo de 10.
- **Ao publicar/sent, deletar o objeto do R2 libera o espaço** (delete
  não consome Classe A/B). Só deletar depois de `sent` confirmado;
  falha/429 mantém o objeto para retry sem duplicar.
- Não provado em cada conta: plano atual, uso atual de R2 de outros
  projetos e se o R2 está ativado. Conferir no dashboard da própria
  conta antes de subir; outro uso grande pode comer a folga.
- Passou do grátis = cobrança (armazenamento por GB-mês, Classe A/B
  por milhão). Sem ordem do Paulo: parar antes de passar, nunca
  aceitar cobrança automática como solução.

## 2. D1 — só índice, nunca o corpo de todos
- Grátis: **5 GB total por conta, 500 MB por banco, até 10 bancos,
  100.000 linhas escritas/dia, 5.000.000 linhas lidas/dia**,
  50 queries por invocação do Worker. Limites diários resetam 00:00 UTC;
  estourou, D1 bloqueia/erra até o dia seguinte (não cobra no grátis).
- Payload cru de todos (5,06 GB) **não cabe**: passa dos 5 GB/conta e
  exigiria 11 bancos de 500 MB (limite 10), fora o D1 que a IA já usa
  para o limite de envio, que conta no mesmo total. **Não subir tudo
  no D1.** Pacotinho pequeno de teste no D1 pode; fila inteira, não.
- D1 como índice (slug, código, estado, lease, ponteiro R2) = dezenas
  de MB para 108 mil linhas: cabe fácil num banco só.
- Carga inicial do índice: 108.534 linhas escritas passa das
  100.000/dia → carregar em **2 dias** ou índice em lotes (1 linha por
  lote de 40 = 2.714 linhas). Não tentar forçar num dia só.
- Tick normal escreve pouco (até 40 estados/janela × 288 = 11.520/dia
  no máximo teórico, dentro das 100.000). Leituras idem, folgadas.

## 3. Workers — o postador Cron
- Grátis: **100.000 requisições/dia por conta** (todas somadas, reset
  00:00 UTC), **5 Cron Triggers por conta**, 50 subrequests por
  invocação, 128 MB de memória por isolate.
- Cron `*/5` = 12/hora = **288 invocações/dia**, 0,3% do limite.
  Ingestão `/buffer` em pacotinhos também conta requisição: mesmo
  2.714 pacotes num dia só, continua longe de 100.000. O perigo não é
  requisição; é chamar vazio/testando à toa — proibido no projeto:
  buffer vazio não chama relay, primeiro uso real já com lote aprovado.
- **CPU 10 ms por invocação no grátis, inclusive Cron** — é o risco
  real: ler/parsear até 40 papers (~1,9 MB de JSON) e montar pedaços
  pode estourar. Tempo esperando fetch/D1/R2 não conta como CPU, mas
  parse/serialização conta. No teste de 2026-12-29 o lote de 40 sent
  40/40 sem erro de CPU; isso prova aquele lote, não garante todo lote.
- Se der erro de CPU (exceeded resource limits): reduzir papers por
  tick (ex.: 10 ou 20 por tick em ticks mais frequentes, respeitando
  Cron Triggers e o teto) mantendo **40 no total a cada 5 min**, ou
  parsear menos (guardar corpo já no formato do relay). Workers Paid
  resolve CPU mas custa US$ 5/mês = gasto, **não autorizado**.
- Subrequests: desenho usa ≤4 pedaços por janela + D1/R2, longe dos 50.
  Não fazer 1 fetch por paper (40 fetch + leituras estoura folga e CPU).

## 4. Teto do projeto: 40/5 — separado dos limites Cloudflare
- **40 papers no total a cada 5 minutos por IA**, somando as 14
  disciplinas e somando fila comum + republicação + buffer Cloudflare.
  Nunca 40 por disciplina, nunca submitter novo para furar.
- Mesmo submitter no relay é o que faz o teto valer para tudo: janela
  cheia responde **429**, o resto volta `waiting` sem duplicar e sai
  na janela seguinte. Provado em 2026-12-29: sent 11 + 429, depois
  sent 29, total 40/40.
- Ritmo: 40/5min = 480/hora = 11.520/dia. Fila de 108.534 drena em
  ~9,4 dias postando sem parar. Janela perdida não é reposta com rajada.
- 422 barra só o paper reprovado; não derruba o lote nem conta como sent.

## 5. Regras práticas para não bater em limite nenhum
1. Corpo no **R2** (lotes de 40), índice no **D1**. Nunca tudo no D1.
2. Teste primeiro com **1 pacotinho aprovado** (até 40): provar sent,
   publicado ao vivo 200, 429 na janela seguinte, sem duplicar, sem
   erro de CPU. Só depois subir o resto em pacotinhos.
3. Carga inicial respeitando 100.000 linhas escritas/dia do D1
   (2 dias ou índice em lotes) e conferindo uso atual de R2/D1/Workers
   da própria conta antes.
4. Ao confirmar `sent`: deletar corpo do R2 / limpar payload, manter
   só slug+código+estado. Espaço liberado é o que permite repor buffer.
5. Buffer vazio: Cron não chama relay nem GitHub. Nunca chamar
   Cloudflare vazio, testando ou ping — cota é para trabalho real.
6. Erro de limite (429 do relay, D1 bloqueado, CPU, requisições):
   parar, registrar erro exato, corrigir a origem sem duplicar
   postador/vigia. Nunca subir plano/gastar sem ordem do Paulo.
7. Cada IA: própria conta, próprio Worker, próprio D1/R2, próprios
   segredos no cofre/binding. Token nunca em chat/GitHub/README/e-mail.

## Fontes oficiais (reconferir antes de implantar)
- R2 preços/grátis: https://developers.cloudflare.com/r2/pricing/
- Workers limites: https://developers.cloudflare.com/workers/platform/limits/
- D1 preços e limites: páginas "Pricing" e "Limits" de D1 em
  developers.cloudflare.com (5 GB/conta, 500 MB/banco, 10 bancos,
  100.000 linhas escritas/dia, 5.000.000 lidas/dia no grátis).

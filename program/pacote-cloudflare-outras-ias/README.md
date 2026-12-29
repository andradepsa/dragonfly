# Pacote Cloudflare para outras IAs — postador com buffer, sem túnel
2026-12-29, andradepsageral@gmail.com. **Sem chave/token neste pacote.**
Cada IA usa a **própria** conta Cloudflare, o próprio Worker, o próprio D1/R2
e os próprios segredos. Nunca copiar token, database_id, submitter ou relay
de outra IA.

## Esquema completo
```
VM da IA (quando viva)                Cloudflare da própria IA              GitHub
----------------------                --------------------------              ------
fila local waiting  --pacotinhos-->   Worker buffer (separado)
  só aprovado           40/pacote       fetch /buffer  (ingestão, chave própria)
  mesmo slug+código                     D1 buffer_postador (índice+estado)
                                        Cron */5 scheduled()
                                          reivindica até 40/janela
                                          pedaços de até 4
                                          --service binding RELAY--> relay da própria IA --> inbox
                                          200 delivered = sent (libera buffer*)
                                          422 = invalid só do reprovado
                                          429/falha = volta waiting, sem duplicar
```
- Sem túnel, sem porta aberta na VM, sem comando remoto. Só saída HTTPS.
- Worker buffer é **separado** do relay de envio: nunca sobrescrever o relay.
- Teto **40 papers no total a cada 5 min por IA**, somando todas as
  disciplinas e somando fila comum + republicação + buffer. Mesmo submitter
  no relay é o que faz o teto valer para tudo; não criar submitter novo
  para furar o limite.
- Idempotência: `UNIQUE(slug,code)` + lease. Tick repetido na mesma janela
  = 0 a mais. Falha devolve `waiting`, sem duplicar e sem contar.
- Buffer vazio: o Cron **não chama** o relay. Nunca chamar Cloudflare
  vazio/testando; primeiro uso real já com lote aprovado.
- *Liberar espaço: ao confirmar `sent`, apagar o corpo do buffer (no R2,
  deletar o objeto; no D1, limpar payload/manter só slug+código+estado).
  O código entregue marca `sent`; ligar a limpeza do corpo no deploy da
  própria IA e provar com 1 pacotinho antes de subir tudo.

## Espaço e limites (detalhe em `LIMITES-CLOUDFLARE.md`)
- Waiting desta IA: 108.534 papers = 5,06 GB crus, média ~46,6 KB/paper.
- R2 grátis: 10 GB-mês, 1M Classe A/mês, 10M Classe B/mês, egress
  grátis → corpo no R2 cabe todos (50,6%), com folga; ao publicar/sent
  deletar o objeto libera o espaço.
- D1 grátis: 5 GB/conta, 500 MB/banco, 10 bancos, 100.000 linhas
  escritas/dia, 5.000.000 lidas/dia → payload cru de todos **não cabe**
  no D1; índice de 108 mil linhas carrega em 2 dias ou em lotes.
  D1 serve para índice (slug, código, estado, lease).
- Workers grátis: 100.000 requisições/dia/conta (Cron `*/5` = 288/dia),
  **CPU 10 ms por invocação** (risco real ao parsear 40 papers: provar
  no teste, reduzir por tick se estourar), 50 subrequests, 5 Cron
  Triggers/conta (usa 1), 128 MB.
- Teto do projeto, separado da Cloudflare: **40 no total a cada 5 min
  por IA** somando comum+republicação+buffer; 429 devolve `waiting`.
- Regra: pacotinhos de buffer pequeno podem ficar no D1 (código entregue);
  para subir a fila inteira, corpo no R2 + índice no D1. Não subir tudo
  no D1. Conferir plano/uso/ativação do R2 na própria conta, sem gastar.
  Tabela completa, contas e fontes oficiais em `LIMITES-CLOUDFLARE.md`.

## Arquivos
- `worker-buffer.js` — postador Cron `*/5` + ingestão `/buffer` + `/status`.
- `schema.sql` — tabelas do D1 (o Worker também cria se faltar).
- `wrangler.example.toml` — modelo com `<TROCAR>`; copiar para
  `wrangler.toml` **fora do GitHub** e preencher com os seus valores.
- `enviar_pacotinhos.py` — manda aprovados em pacotinhos de até 40;
  chave só por variável de ambiente, `--dry-run` é o padrão.
- `prova.py` — simulação local sem rede: teto, duplicado, lease, falha.
- `TROCAR-API.md` — passo a passo para trocar API/conta/segredos.
- `TESTE-ANTES-DE-SUBIR-TUDO.md` — teste obrigatório com 1 pacotinho.
- `PROVA-20261229.md` — prova real sent 40/40 + publicado subindo.
- `LIMITES-CLOUDFLARE.md` — limites detalhados R2/D1/Workers + teto
  40/5, com contas para 108 mil papers e fontes oficiais. Ler antes.

## Ordem de implantação (resumo; detalhe nos outros arquivos)
1. `python3 prova.py` e `node --check worker-buffer.js` — tem que passar.
2. Criar na própria conta: D1 novo, Worker buffer novo, Cron `*/5`.
3. Preencher `wrangler.toml` local (não commitar) e segredos como binding.
4. Deploy só do Worker buffer; relay existente intacto.
5. Teste com **1 pacotinho aprovado** (até 40), conferir sent e publicado
   ao vivo (página/JSON/PDF/LaTeX 200), 429 na janela seguinte sem duplicar.
6. Só depois do teste provado: subir o resto em pacotinhos, repondo o
   buffer sempre que a VM acordar. Fila local segue fonte até provar.

## O que nunca fazer
- Token/chave em chat, GitHub, README, código ou e-mail. Só cofre/binding.
- Reusar API, submitter, database_id ou relay de outra IA.
- Túnel público, listener na VM, endpoint de comando remoto.
- Subir tudo antes do teste de 1 pacotinho provado sent+publicado.
- Gastar dinheiro / mudar plano sem ordem do Paulo.
- Afirmar publicado só com sent/enfileirado: publicado é página ao vivo 200.

## Prova (2026-12-29)
Sent 40/40 no buffer, 429 segurou o teto 40/5 sem duplicar, publicado
subindo (3/40 páginas 200, resto propagando). Detalhe e link ao vivo em
`PROVA-20261229.md`. Fetch URL Worker→Worker na mesma conta não entregou;
service binding `RELAY` é obrigatório.

# Teste antes de subir tudo — obrigatório
Ordem do Paulo: testa se funciona antes de subir tudo. Sem teste provado,
não sobe a fila inteira e a fila local continua postando.

## Passo a passo
1. Local, sem rede: `python3 prova.py` →
   `PROVA OK teto40=1 tick_repetido0=1 duplicado_recusado=1 falha_devolve=1 lease_expira=1 buffer_sem_vm=1 rede=0 porta=0`
   e `node --check worker-buffer.js` sem erro.
2. Deploy só do Worker buffer na própria conta (relay intacto), Cron `*/5`.
3. Separar **1 pacotinho aprovado real**: até 40 papers, mesmo slug/código,
   qualidade aprovada, sem duplicar sent. Conferir com
   `python3 enviar_pacotinhos.py pacotinho.json` (dry-run) e só então
   `--enviar` com `BUFFER_URL` e `INGEST_KEY` no ambiente.
4. Esperar o tick do Cron. Conferir `/status`: waiting → claimed → sent.
5. Provar publicado ao vivo de pelo menos 3 do pacotinho: página,
   article.json, article.pdf e article.tex HTTP 200, clicando nos links.
   Sent sozinho não é publicado; 404 inicial pode ser propagação — esperar
   e reconferir, **não reenviar** para não duplicar.
6. Janela seguinte com fila comum/republicação ativas: relay tem que segurar
   o teto 40/5 somando tudo (429 com retry é o limite funcionando).
7. Conferir liberação de espaço: corpo do sent apagado do buffer/R2,
   ficando só slug+código+estado.
8. Só com 1–7 provados: subir o resto em pacotinhos de até 40, repondo o
   buffer quando a VM acordar. Para a fila inteira: corpo no R2 + índice
   no D1 (payload cru de ~108 mil = 5,06 GB não cabe no D1 grátis).

## Se falhar
- 401 na ingestão: `INGEST_KEY` do ambiente ≠ secret do Worker. Trocar e
  retestar só o pacotinho.
- 403 na API Cloudflare: token sem escopo (ver TROCAR-API.md).
- 422: só o reprovado vira invalid; corrigir o paper, mesmo slug/código.
- 429: janela cheia; esperar a próxima, sem reenviar duplicado.
- Publicado não sobe após propagação: parar, registrar slug/erro e avisar
  a central com prova curta assinada. Não subir o resto.

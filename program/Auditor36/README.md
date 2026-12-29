# Auditor36 — TOP 36 sisteminha separado (índice)

2026-12-29 10:22 America/Sao_Paulo — andradepsageral@gmail.com

Correção da central: este sisteminha é **separado, TOP 36 — não TOP 20**.
Pasta central: `program/Auditor36/` no repo `andradepsa/dragonfly`.

## Índice
- `distribuidor_barrados.py` — distribuidor automático de barrados TOP 36:
  exclui já corrigidos/aprovados, deduplica (disciplina, slug, código),
  distribui igual entre IAs ativas nomeadas, mesmo slug/código, MMC pedaços
  pequenos (padrão 20) com fila por IA e confirmação por pedaço.
  Conferência: `--auditar36` (`--auditar20` aceito só como alias antigo).
- `vigia_top36_mmc.py` — vigia da distribuição TOP 36 MMC: divisão igual,
  sem duplicar, pedaços no ritmo, confirmação por pedaço em prefixo, fila
  por IA andando; erro real novo alerta 1x. Não altera `vigia.sh`/daemon.
- `README.md` — este índice.

## Uso
```bash
python3 distribuidor_barrados.py --auditar36 --saida <dir>
python3 vigia_top36_mmc.py --dir <dir>
python3 vigia_top36_mmc.py --loop --intervalo-s 300
```

## Prova 2026-12-29 10:22 -03 (andradepsageral@gmail.com)
Teste em cópia temporária, sem tocar a distribuição oficial nem a postagem:
`AUDITOR36 OK total=1510 partes=[302,302,302,302,302] pedacos=80 tamanho_pedaco=20 sem_duplicar=1 mesmo_slug_codigo=1 aprovado_fora=1 confirmacao_por_pedaco=1`
(erro-real 3280, excluídos já corrigidos/aprovados 1770 nesta base).
`VIGIA-TOP36-MMC OK divisao_igual=1 sem_duplicar=1 pedacos_ritmo=1 confirmacao_por_pedaco=1 fila=[10matematico10:0/16 a78247431:0/16 andradepsageral:0/16 ccbuirapuru:0/16 revistazen10:0/16]`
Postagem não parada: sent 9181 waiting 109835 antes/depois. Sem Cloudflare,
sem mexer porto/home/HD. Upload GitHub anterior (program/ TOP20) em andamento
em outra frente — este upload é só `program/Auditor36/`, sem duplicar arquivos.

# Reversao da integracao verificador <-> indexador (2026-12-22 21:10 -03)

Ordem de Paulo: voltar verificador e indexador como era antes da integracao, desfazer as mudancas do GitHub dessa integracao, documentar. Primeiro baixar/guardar o que foi feito e os originais, para nao perder.

## Baixado/guardado antes de reverter
- check-central.yml integrado (copia do estado ligado ao indexador).
- Original antes das alteracoes: .github/workflows/check-central.yml em a017b29.
- Original do indexador/identificador: .github/workflows/sync-central.yml em a017b29.
- Original do programa do verificador: program/check_central.py em 5a095af.
- Original do programa do indexador: program/sync_central.py em a017b29.

## Revertido no GitHub (andradepsa/dragonfly, main)
- Commit f59de81 desfaz 4a30233 (ligar verificador ao indexador, sem cron): removido o gatilho workflow_run apos o sync-central; restaurado o check-central.yml standalone como era (schedule + workflow_dispatch), com nota de reversao no cabecalho.
- Workflow Check central papers (standalone verifier) PAUSADO (disabled) no GitHub Actions apos a reversao: nao roda sozinho.
- Indexador/identificador (sync-central) NAO alterado nesta reversao.
- Relatorios NAO apagados: program/check_central_relatorio.json, program/check_central_relatorio.md e program/check_central_state.json continuam no repositorio.

## Estado final
Verificador separado do indexador, como antes da integracao, e pausado. Para religar no futuro, usar as copias guardadas / commits 5c749d2, d4ae2e7, a017b29 e 4a30233 (historico preservado, nada foi apagado do historico).

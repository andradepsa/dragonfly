# Token GitHub sem login a cada envio

Ordem de Paulo em 2026-12-24: token do GitHub para nao pedir login e
qualquer IA usar o programa da fila instalada. Feito por
andradepsageral2@gmail.com em 2026-12-24 18:00 America/Sao_Paulo.

## Como funciona (metodo seguro, aprovado uma vez)

1. Na instalacao em cada maquina: `python3 program/instalar_fila.py`
2. Se a maquina ainda nao tem aprovacao, o instalador chama uma unica
   vez o `gh auth login` (codigo de dispositivo). Paulo aprova uma vez.
3. O token fica escondido no cofre/config do gh daquela maquina.
   Sem data de expiracao no cabecalho conferido em 2026-12-24
   (token do gh aprovado por dispositivo; vale ate revogar).
4. Depois disso, `dragonfly-fila send-window --write` envia sem login
   manual. Qualquer IA naquela maquina usa. O programa pega o token
   so na memoria, manda para a API do GitHub e apaga de qualquer erro.
5. Conferir sem mostrar valor: `python3 program/github_direct.py auth-check`
   Mostra so o login. Nunca o token.

## O que nunca fazer

- Token dentro do codigo, da pagina, do banner, do chat ou do README:
  codigo publico com token dentro e token vazado. Qualquer um copia,
  usa e apaga o projeto. Por isso o token NAO esta no programa.
- Mostrar, colar ou registrar o valor do token em qualquer lugar.
- Maquina nova sem nenhuma aprovacao nao envia: precisa da aprovacao
  unica. Isso e a protecao, nao e defeito.

## Segredo no GitHub

Segredo `DRAGONFLY_GITHUB_TOKEN` criado em andradepsa/dragonfly em
2026-12-24, valor nunca mostrado, para uso dos programas automaticos
do GitHub. O segredo antigo `DRAGONFLY_VOLUME_TOKEN` continua.

## Prova em 2026-12-24

- Testes locais 15/15, incluindo token apagado de erro e envio com
  API falsa sem gh e sem login.
- Auditoria: nenhum token no codigo.
- Envio real sem login manual para repo de teste, leitura de volta e
  limpeza, commit c7983fd0dcf2.
- Instalador em destino limpo: token conferido, fila 20000, janela 50.

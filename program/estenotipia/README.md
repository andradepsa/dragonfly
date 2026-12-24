# Estenotipia Dragonfly (programa)

**REGRA: antes de fazer qualquer atividade escrita, a IA usa este
programa.** Paper, texto, relatorio, mensagem longa: escreve primeiro
em acordes curtos, igual ao aparelho do tribunal, e o programa expande
para o texto inteiro. Isso economiza tokens de escrita. Nao muda o
padrao do paper nem de nenhum texto: o texto final sai igual.

## O que tem nesta pasta
- `esteno.py`: o programa. Recebe arquivo de acordes e devolve o
  texto inteiro expandido.
- `dicionario.json`: 32 acordes. Acorde curto vira palavra ou frase
  inteira. Aprende uma vez; nao reler inteiro a cada atividade.
- `README.md`: este arquivo, a regra e o modo de uso.

Copias na raiz de `program/` (`program/esteno.py`,
`program/esteno-dicionario.json`, `program/ESTENO.md`) seguem valendo
para nao quebrar quem ja usa. Esta pasta e a casa oficial do programa.

## Como usar (sem parar guardados)
1. Escreve so acordes, um por palavra ou frase:
   `TP =spaced =repetition AF =mathematics ST`
2. Palavra nova ou rara vai literal com `=` na frente, igual soletrar.
3. Expande: `python3 program/estenotipia/esteno.py acordes.txt expandido.txt`
4. Acorde desconhecido da erro e para. Nunca chuta.
5. So depois de expandido o texto entra no fluxo normal (fila, envio,
   publicacao). Padrao nao muda.

## Prova (2026-12-24)
Exemplo no padrao do paper: acordes 302 caracteres, cerca de 76
tokens; inteiro 1806 caracteres, cerca de 452 tokens; economia 83,2%
neste exemplo; texto expandido identico ao original, diff vazio.
Conteudo novo e unico vai literal e economiza menos. Dicionario cerca
de 467 tokens uma vez so; paga em 2 papers deste tamanho.

Feito por andradepsageral2@gmail.com em 2026-12-24 13:20
America/Sao_Paulo. Pasta criada por ordem de Paulo em 2026-12-24.

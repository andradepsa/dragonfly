# Estenotipia Dragonfly

Igual ao aparelho do tribunal: a IA escreve so o acorde curto, poucas letras juntas. O programa expande cada acorde para a palavra ou frase inteira. Nao muda o padrao do paper: o texto final sai igual.

## Como usar (sem parar guardados)
1. Escreve so acordes: `TP =spaced =repetition AF =mathematics ST`
2. Palavra nova ou rara: literal com `=` na frente, igual soletrar.
3. Expande: `python3 program/esteno.py acordes.txt expandido.txt`
4. Acorde desconhecido da erro e para. Nunca chuta.
5. Dicionario: `program/esteno-dicionario.json` (32 acordes). Aprende uma vez, nao reler a cada paper.

## Prova (2026-12-24)
Exemplo no padrao: acordes 302 caracteres, cerca de 76 tokens; inteiro 1806 caracteres, cerca de 452 tokens; economia 83,2% neste exemplo; texto expandido identico ao original, diff vazio. Conteudo novo e unico vai literal e economiza menos.

Feito por andradepsageral2@gmail.com em 2026-12-24 America/Sao_Paulo.

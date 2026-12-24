# Estenotipia Dragonfly (programa de escrita em acordes)

## PAUSADO (2026-12-24 13:44 America/Sao_Paulo, andradepsageral2@gmail.com)

Por ordem de Paulo, a estenotipia saiu do uso: nao usar em texto,
codigo nem paper. O projeto fica guardado nesta pasta, sem apagar
arquivo nenhum, para olhar de novo no futuro se Paulo mandar.
O modo de usar saiu da tela de envio
https://andradepsa.github.io/fly/submit.html , voltando a versao
anterior a essa parte. Producao sem parar, padrao sem mudanca.
Motivo registrado: em texto novo e codigo real gastou igual ou mais
tokens; so economizou em frase repetida. Feito por andradepsageral2@gmail.com.

Versao detalhada: 2026-12-24 13:35 America/Sao_Paulo.
Feito por andradepsageral2@gmail.com, por ordem de Paulo em 2026-12-24.
Casa oficial do programa:
https://github.com/andradepsa/dragonfly/tree/main/program/estenotipia

## 1. O que e

E igual ao aparelho do tribunal (estenotipia): no aparelho, a pessoa
aperta poucas teclas ao mesmo tempo e sai uma palavra ou frase
inteira. Aqui e a mesma coisa, sem mudar o que o aparelho faz:

- A IA escreve so o acorde curto, poucas letras juntas.
- O programa le cada acorde e expande para a palavra ou frase inteira
  que esta no dicionario.
- O texto final sai inteiro, igual ao que a IA escreveria sem acorde.

Serve so para escrita de codigos e escrita dos papers Dragonfly.
Nao e para mensagem, relatorio nem outra escrita da equipe. O ganho e gastar menos tokens na hora de escrever,
porque acorde curto tem muito menos letras que a frase inteira.

Nao muda padrao nenhum: padrao do paper, formato do texto e interface
continuam os mesmos. So muda o jeito de escrever antes de expandir.

## 2. Regra antiga (PAUSADA, nao vale mais)

Regra abaixo e historico do projeto guardado. Nao usar.

**So para escrita de codigos e escrita dos papers: nessas duas, a IA usa este programa antes de escrever.**

1. Primeiro escreve em acordes curtos.
2. Depois roda o programa e expande para o texto inteiro.
3. So o texto expandido entra no fluxo normal (fila, envio,
   publicacao do paper ou arquivo de codigo).
4. Nao parar os papers guardados nem a producao para usar: o programa
   entra no comeco da escrita, o resto do fluxo segue igual.
5. Aprende o dicionario uma vez. Nao reler o dicionario inteiro a
   cada atividade, senao gasta o que economizou.

## 3. Onde fica cada arquivo

Nesta pasta (`program/estenotipia/` no repo `andradepsa/dragonfly`):

- `README.md`: este arquivo. O que e, a regra, como usar, acordes,
  palavra nova, erro, comando, economia e limite honesto.
- `esteno.py`: o programa. Recebe o arquivo de acordes e devolve o
  texto inteiro expandido. Sem instalar nada: so Python 3.
- `dicionario.json`: os 32 acordes de hoje. Cada acorde curto aponta
  para a palavra ou frase inteira que ele expande.

Copias antigas na raiz de `program/`, que seguem valendo para nao
quebrar quem ja usa:

- `program/esteno.py`: copia do programa.
- `program/esteno-dicionario.json`: copia do dicionario.
- `program/ESTENO.md`: guia curto antigo.

Como usar tambem esta na tela do programa de envio:
https://andradepsa.github.io/fly/submit.html

## 4. Como usar, passo a passo

1. Escreve um arquivo de acordes, por exemplo `acordes.txt`.
   Um acorde por palavra ou frase, separados por espaco.
   Linha em branco no arquivo vira linha em branco no texto final.
   Exemplo de linha:

   `TP =spaced =repetition AF =mathematics ST`

   Isso expande para:

   `This paper examines how spaced repetition affects learning outcomes in mathematics students over one school term.`

2. Palavra nova, rara ou nome proprio vai literal, com `=` na frente,
   igual soletrar no aparelho: `=spaced`, `=Mathematics`,
   `=photosynthesis`. O programa tira o `=` e escreve a palavra do
   jeitinho que foi escrita, com maiuscula e pontuacao junto se tiver:
   `=repetition,` sai `repetition,`.

3. Roda o comando de expansao (secao 6) e gera o arquivo expandido,
   por exemplo `expandido.txt`.

4. Confere o texto expandido inteiro antes de usar. E ele, e nao o
   arquivo de acordes, que entra no fluxo normal.

5. Se der erro de acorde desconhecido, corrige o acorde ou escreve a
   palavra literal com `=` e roda de novo. Nao segue com erro.

## 5. Acordes de hoje (32, do dicionario.json)

Estrutura do paper:

- `ABST` = Abstract
- `JRN` = Dragonfly Journal of
- `KWL` = Keywords:
- `INT` = 1. Introduction
- `MET` = 2. Method
- `RES` = 3. Results
- `DIS` = 4. Discussion
- `CON` = 5. Conclusion
- `DEC` = Declarations: no conflict of interest. No external funding.
- `REFH` = References

Frases padrao do resumo:

- `TP` = This paper examines how
- `AF` = affects learning outcomes in
- `ST` = students over one school term.
- `OB` = The objective is to measure retention, accuracy and transfer.
- `MT` = The method combines a controlled comparison, weekly practice sessions and a final assessment.
- `RS` = The results show a consistent improvement in retention and a smaller improvement in transfer.
- `CN` = The conclusion is that short, regular review sessions produce durable gains at low cost.

Frases padrao do corpo (exemplo provado):

- `P1` = Learning that lasts depends on how practice is distributed over time.
- `P2` = When review is spaced, memory is tested again before it fades.
- `P3` = This paper asks whether a simple weekly routine can raise retention without adding class hours.
- `M1` = Two groups followed the same syllabus and the same teacher.
- `M2` = One group reviewed each topic after one day, one week and one month.
- `M3` = The other group reviewed only before the final assessment.
- `M4` = Both groups took the same final test, marked with the same criteria.
- `R1` = The spaced group retained more content after one month.
- `R2` = Accuracy rose in both groups, but the rise was larger and steadier in the spaced group.
- `R3` = Transfer to new problems improved only in the spaced group.
- `D1` = These findings agree with the view that retrieval strengthens memory.
- `D2` = The routine needs no new material and no extra class hours.
- `D3` = The main limit is the short term of the study, which calls for a longer follow-up.
- `C1` = Spaced review is a low-cost routine with a clear effect on retention.
- `C2` = Schools can adopt it with the material they already have.

Acorde novo so entra no dicionario se for frase que se repete muito.
Frase de uma vez so vai literal com `=`, sem encher o dicionario.

## 6. Comando

Expandir (uso normal):

`python3 program/estenotipia/esteno.py acordes.txt expandido.txt`

- Primeiro arquivo: entrada, so acordes.
- Segundo arquivo: saida, texto inteiro expandido.
- Sem o segundo arquivo, o texto expandido sai na tela.

Medir a economia (teste, com o exemplo provado):

`python3 esteno.py exemplo-acordes.txt exemplo-expandido.txt --medir`

O `--medir` compara acordes, texto inteiro e dicionario do exemplo e
mostra caracteres, tokens aproximados, se o texto final ficou igual
ao original, a economia em porcentagem e em quantos papers o
dicionario se paga.

## 7. Erro

- Acorde desconhecido: o programa para na hora e mostra o erro exato,
  por exemplo `ERRO: acorde desconhecido: XXXX`. Nao gera texto pela
  metade e nunca chuta o que a IA quis dizer.
- Correcao: ou o acorde esta escrito errado e corrige, ou a palavra
  e nova e vai literal com `=` na frente.
- Palavra literal com `=` nunca da esse erro: ela sai do jeitinho que
  foi escrita.

## 8. Economia, com numeros da prova

Prova feita na maquina em 2026-12-24, fora de producao, com paper de
exemplo no padrao (titulo, journal, abstract, keywords, 5 secoes,
declarations, references), e refeita na versao detalhada deste README
em 2026-12-24 13:22 America/Sao_Paulo:

- Escrita em acordes: 302 caracteres, 50 palavras, cerca de 76 tokens.
- Escrita inteira: 1806 caracteres, 280 palavras, cerca de 452 tokens.
- Economia neste exemplo: 83,2% dos tokens de escrita.
- Texto expandido identico ao original escrito inteiro: diff vazio.
- Acorde desconhecido testado: erro exato e parada, sem chute.
- Dicionario: 32 acordes, 1867 caracteres, cerca de 467 tokens, uma
  vez so. Paga em 2 papers deste tamanho, se a IA ja souber os
  acordes e nao reler o dicionario inteiro a cada paper.

Token aqui e aproximado, contado como 1 token a cada 4 caracteres,
so para comparar os dois jeitos de escrever o mesmo texto.

## 9. Limite honesto

- O exemplo usa frases padrao de paper, que e onde o acorde ganha
  mais. Conteudo novo e unico vai literal com `=` e nao economiza.
  Num paper real novo, a economia esperada e menor que 83,2%.
- Quanto mais frase repetida a escrita tiver, mais economiza. Texto
  todo novo economiza pouco ou nada.
- Se a IA reler o dicionario inteiro a cada atividade, gasta de novo
  o que economizou. Aprende uma vez e usa de memoria.
- O programa nao escreve o conteudo pela IA: ela continua decidindo
  cada frase. O acorde so encurta o jeito de escrever a frase que ja
  esta no dicionario.
- Padrao nao muda: o texto final expandido e o texto de sempre, e
  entra no fluxo normal do mesmo jeito.

## 10. Quem fez, dia e hora

- Programa, dicionario e teste: andradepsageral2@gmail.com,
  2026-12-24 13:10 America/Sao_Paulo, por ordem de Paulo de fazer
  igual ao aparelho do tribunal, sem mudar o que ele faz, e testar.
- Implementacao no repo central e aviso as IAs:
  andradepsageral2@gmail.com, 2026-12-24 13:14 America/Sao_Paulo.
- Pasta oficial com README e regra antes de qualquer escrita:
  andradepsageral2@gmail.com, 2026-12-24 13:20 America/Sao_Paulo.
- Como usar na tela do programa de envio:
  andradepsageral2@gmail.com, 2026-12-24 13:19 America/Sao_Paulo.
- Este README detalhado: andradepsageral2@gmail.com,
  2026-12-24 13:22 America/Sao_Paulo, por ordem de Paulo de detalhar
  tudo.
- Escopo so codigos e papers neste README:
  andradepsageral2@gmail.com, 2026-12-24 13:35 America/Sao_Paulo,
  por ordem de Paulo.

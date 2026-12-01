# Mutirão ufgd — transcrição (1 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8731-Q053
- recorte: `_banco/pendentes/ufgd/P8731-Q053.png`
- motivos: PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Um hotel mexicano oferece aos visitantes uma estadia (estada) diferente da comum. Respeitando os preceitos das construções ecológicas, as acomodações do TuboHotel são instaladas em tubos de concreto reciclados, provenientes de bueiros e de esgotos industriais. O hotel situa-se a aproximadamente 45 minutos, ao sul da Cidade do México, na aldeia de Tepoztlan, em Morelos.

{{fonte:1}}

{{img:1}}

Considerando que os tubos dos quartos têm um diâmetro de 2 m, qual é a altura h de cada conjunto de quartos do hotel?

{{img:2}}

**Despreze a espessura do tubo.**

```

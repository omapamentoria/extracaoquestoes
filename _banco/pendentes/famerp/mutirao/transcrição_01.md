# Mutirão famerp — transcrição (2 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7801-Q006
- recorte: `_banco/pendentes/famerp/P7801-Q006.png`
- motivos: alternativas A, B, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A imagem indica o gráfico das funções 1 e 2, ambas definidas para x real e maior do que zero.

{{img:1}}

De acordo com o gráfico, as funções 1 e 2 podem ser, respectivamente,
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7825-Q064
- recorte: `_banco/pendentes/famerp/P7825-Q064.png`
- motivos: alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma mola ideal tem uma de suas extremidades presa em uma parede e a outra conectada a um bloco, ambos colocados sobre uma superfície horizontal, com a mola em seu comprimento natural, como mostra a figura 1. Em seguida, o bloco é deslocado até a posição mostrada na figura 2.

{{img:1}}

{{img:2}}

{{fonte:1}}

No instante t = 0, o bloco, ainda na posição mostrada na figura 2, é abandonado, a partir do repouso, e passa a se deslocar em movimento harmônico simples com frequência igual a 20 Hz. A equação que descreve esse movimento no referencial do eixo x, em função do tempo e em unidades do Sistema Internacional de Unidades, é:
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

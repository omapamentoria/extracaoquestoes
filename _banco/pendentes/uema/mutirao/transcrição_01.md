# Mutirão uema — transcrição (2 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8462-Q036
- recorte: `_banco/pendentes/uema/P8462-Q036.png`
- motivos: alternativas A, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A Catedral de Brasília tem formato circular, com centro no ponto **O** e diâmetro de 70 m.

{{img:1}}

Um turista localizado no ponto C observa dois trabalhadores nos pontos A e B numa trajetória retilínea a x metros de distância de cada um. Sabendo que o arco AB é de 3 π/4 metros, nessas condições, o valor de x, em metros, é
  (A) {{img:2}}
  (B) 35
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P8464-Q035
- recorte: `_banco/pendentes/uema/P8464-Q035.png`
- motivos: PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
O fabricante de uma das melhores bolas de basquete do país está colocando à venda uma embalagem cúbica, contendo 8 unidades, conforme a figura a seguir.

{{img:1}}

{{img:2}}

Considerando que cada bola de basquete tem raio igual a “r” cm e que tangenciam todos os lados internos das faces da embalagem cúbica, o valor, em cm³, do espaço vazio dentro da caixa, ou seja, o espaço não preenchido pelas bolas de basquete é

```

# Mutirão famerp — fórmula (3 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7846-Q073
- recorte: `_banco/pendentes/famerp/P7846-Q073.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Três amigos brincam de escolher, cada um, de maneira independente e aleatória, uma das quatro cores seguintes: azul, vermelho, branco e preto. A probabilidade de exatamente dois desses amigos escolherem a mesma cor é:
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7846-Q077
- recorte: `_banco/pendentes/famerp/P7846-Q077.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

No retângulo PQRS, a diagonal mede 9 cm e o ângulo

{{img:2}}

tem medida α, conforme mostra a figura.
  (A) 12 cm<sup>2</sup>
  (B) 14 cm<sup>2</sup>

{{img:3}}
  (C) 16 cm<sup>2</sup>

{{img:4}}
  (D) 20 cm<sup>2</sup>

{{img:5}}
  (E) 18 cm<sup>2</sup>

{{img:6}}
```

## P7846-Q078
- recorte: `_banco/pendentes/famerp/P7846-Q078.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

No pentágono KLMNO, os ângulos

a mesma medida, e os ângulos mesma medida, como mostra a figura.

{{img:2}}

{{img:3}}

Sabendo que KL = 4 cm e KM = 6 cm, a medida do segmento
  (A) 13,5 cm.
  (B) 14 cm.
  (C) 14,5 cm.
  (D) 15 cm.
  (E) 15,5 cm.
```

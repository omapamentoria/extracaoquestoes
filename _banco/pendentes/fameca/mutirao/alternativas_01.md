# Mutirão fameca — alternativas (1 questões)

As alternativas não foram separadas direito. Escreva as 5 (alternativas_lista) lendo o recorte.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fameca.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6427-Q041
- recorte: `_banco/pendentes/fameca/P6427-Q041.png`
- motivos: alternativa vazia; alternativa vazia

```
Um feixe de luz branca, que incide em uma das faces de um prisma de vidro imerso no ar, emerge em outra face separado em suas cores componentes, com a luz vermelha sofrendo o menor desvio e a luz violeta sofrendo o maior desvio, como mostrado na figura.

{{img:1}}

Considere que esse mesmo feixe de luz branca incida obli­ quamente em uma lâmina de faces paralelas, feita de vidro e imersa no ar. A representação de como esse feixe emergirá pela face oposta é:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) 
```

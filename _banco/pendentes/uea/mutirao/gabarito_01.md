# Mutirão uea — gabarito (1 questões)

Sem gabarito. NÃO invente: só marque _fora com o motivo se o gabarito oficial da mesma cor não traz a questão.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7893-Q043
- recorte: `_banco/pendentes/uea/P7893-Q043.png`
- motivos: sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
O gráfico representa uma função que passa pelo ponto (–1, 0) e nunca toca o eixo x.

{{img:1}}

A função apresentada no gráfico é do tipo
  (A) f(x) = ax<sup>2</sup>, com a < 0.
  (B) f(x) = ax<sup>2</sup>, com 0 < a < 1.
  (C) f(x) = –(a<sup>x</sup>), com 0 < a < 1.
  (D) f(x) = a<sup>–x</sup>, com a > 1.
  (E) f(x) = log<sub>a</sub>x, com a > 1.
```

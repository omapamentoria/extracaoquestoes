# Mutirão fmj — outro (1 questões)

Confira com o recorte e corrija o que estiver diferente.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmj.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6305-Q001
- recorte: `_banco/pendentes/fmj/P6305-Q001.png`
- motivos: linha da página 3 não entrou em nenhuma questão: “R A S C U N H O”

```
Considere uma fração tal que somando-se 4 ao seu numerador obtém-se outra fração de termos iguais, e subtraindo-se

1 do seu denominador obtém-se outra fração igual a .

A soma dos termos da fração inicial vale
  (A) 11.
  (B) 10.
  (C) 8.
  (D) 13.
  (E) 15.
```

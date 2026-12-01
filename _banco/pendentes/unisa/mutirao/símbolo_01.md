# Mutirão unisa — símbolo (1 questões)

Há símbolo desenhado ou sem tradução no texto. Leia o recorte e escreva o símbolo certo (fórmula em KaTeX entre \( \)).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unisa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7461-Q019
- recorte: `_banco/pendentes/unisa/P7461-Q019.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “a” e “.” na linha “era igual a . Nos 10 minutos seguintes, mais 15 adultos” — transcrever lendo a ima; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “a” e “.” na linha “que a razão indicada passou a ser igual a .” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Faltando 10 minutos para o início de um espetáculo, a

razão entre o número de adultos e o número de crianças

que já estavam acomodados em seus lugares na plateia

era igual a . Nos 10 minutos seguintes, mais 15 adultos

chegaram e se acomodaram em seus lugares, de maneira

que a razão indicada passou a ser igual a .

No início do espetáculo, o total de pessoas acomodadas em seus lugares era
  (A) 1 157.
  (B) 1 170.
  (C) 1 144.
  (D) 1 183.
  (E) 1 196.
```

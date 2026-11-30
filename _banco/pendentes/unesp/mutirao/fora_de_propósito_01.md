# Mutirão unesp — fora de propósito (1 questões)

Confira com o recorte e corrija o que estiver diferente.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unesp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9776-Q020
- recorte: `_banco/pendentes/unesp/P9776-Q020.png`
- motivos: as alternativas B a E são quatro pinturas que não aparecem na página do PDF (só a A, de Lichtenstein, aparece): não dá para copiar fielmente; fica fora até have; figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir; alternativa vazia; há texto depois das alternativas (“Educated Americans live longer, as others die youn”): conferir se é desta questão; alternativa vazia

```
Art which is based on images of mass consumer culture. Pop art was initially regarded as a reaction from abstract expressionism because its exponents brought back figural imagery and made use of impersonal handling. It was seen as a descendant of Dada because it debunked the seriousness of the art world and embraced the use or reproduction of commonplace subjects. Comic books, advertisements, packaging, and images from television and the cinema were all part of the iconography of the movement.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Uma obra representativa do movimento artístico retratado no texto está reproduzida em:
  (A) {{img:1}}
  (B) 
  (C) 
  (D) 
  (E) Examine os gráficos e leia o texto para responder às questões de **21** a **27**.
```

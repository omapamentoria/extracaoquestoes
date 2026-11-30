# Mutirão unimes — transcrição (1 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7306-Q018
- recorte: `_banco/pendentes/unimes/P7306-Q018.png`
- motivos: alternativas A, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
O prisma reto-retângulo ABCDEFGH tem arestas da base medindo 4 cm e 3 cm, conforme a figura.

{{img:1}}

Sabendo que a pirâmide ABCF tem volume 12 cm<sup>3</sup>, o perímetro, em cm, da face ACF dessa pirâmide é
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

# Mutirão fmabc — transcrição (1 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmabc.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6280-Q054
- recorte: `_banco/pendentes/fmabc/P6280-Q054.png`
- motivos: alternativas B, C, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Em um local em que a aceleração gravitacional é igual a g, pendura-se um objeto de massa m em uma mola de constante elástica k e de comprimento L<sub>0</sub>, de modo que a mola sofre uma distensão x<sub>1</sub>. Em seguida, puxa-se o objeto para baixo, até que a mola se distenda de um valor x<sub>2</sub>, em relação ao seu comprimento original, L<sub>0</sub>.

{{img:1}}

Considerando que não haja perda de energia mecânica, ao se soltar o objeto quando a mola está distendida de x<sub>2</sub>, ele passa pelo ponto em que a mola tem distensão igual a x<sub>1</sub> com energia cinética igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

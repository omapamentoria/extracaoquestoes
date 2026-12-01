# Mutirão moinhos — figura (2 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/moinhos.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6377-Q035
- recorte: `_banco/pendentes/moinhos/P6377-Q035.png`
- motivos: texto curto solto junto da imagem (“(https://books.google.com.br)”): pode ser rótulo da figura — conferir

```
Examine the cover of a book by Robert H. Schuller.

{{img:1}}

(https://books.google.com.br)

The title “Tough Times Never Last, But Tough People Do!” indicates that
  (A) resilient individuals can endure adversities and grow stronger over time.
  (B) difficult situations help people succeed only when they last for a long time.
  (C) people should overcome adversities since problems usually disappear without effort.
  (D) difficult situations often remain and prevent people from achieving their goals.
  (E) success depends mainly on avoiding difficult situations rather than confronting them.
```

## P6377-Q040
- recorte: `_banco/pendentes/moinhos/P6377-Q040.png`
- motivos: figura na pág. 18 depois da alternativa E foi descartada (não faz parte da questão) — conferir; palavra dividida no fim da linha com hífen incerto — conferir; figura na pág. 19 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T** **1** **exTo** O antropólogo Michel Alcofora”): conferir se é desta questão

```
{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Alguns amigos foram acampar e levaram 4 lâmpadas idênticas, fabricadas para funcionar sob diferença de potencial de 117 V. Ao chegarem ao camping, descobriram que as tomadas disponíveis no local eram de 220 V. Para resolver o problema, eles montaram uma associação com as lâmpadas de modo que o funcionamento delas estivesse o mais próximo possível de suas características de fabricação. A associação montada por esses amigos está representada em:
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) **Redação**

{{img:5}}
```

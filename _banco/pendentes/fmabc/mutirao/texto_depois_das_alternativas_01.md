# Mutirão fmabc — texto depois das alternativas (3 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmabc.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6288-Q015
- recorte: `_banco/pendentes/fmabc/P6288-Q015.png`
- motivos: há texto depois das alternativas (“Meu coração tem catedrais imensas, Templos de pr”): conferir se é desta questão

```
Leia o excerto para responder às questões de **13** a **15**.

Têm-se acentuado os contrastes da produção literária do autor: a sátira mais irreverente alterna com a contrição do poeta devoto; a obscenidade do “capadócio”<sup>1</sup> [...] mal se casa com a pose idealista de alguns sonetos petrarquizantes. Mas essas contradições não devem intrigar quem conhece a ambiguidade da vida moral que servia de fundo à educação ibérico-jesuítica. O desejo de gozo e de riqueza são mascarados formalmente por uma retórica nobre e moralizante, mas afloram com toda brutalidade nas relações com as classes servis que delas saem mais aviltadas.

{{fonte:1}}

“O desejo de gozo e de riqueza são mascarados formalmente por <u>uma retórica nobre e moralizante”.</u>

{{fonte:2}}

No contexto em que se encontra, em particular na relação que estabelece com a palavra “mascarados”, a expressão sublinhada representa algo
  (A) antiquado, ultrapassado.
  (B) insignificante, discreto.
  (C) profundo, verdadeiro.
  (D) superficial, aparente.
  (E) transgressor, incorreto. Leia o soneto “Vandalismo”, de Augusto dos Anjos, para responder às questões **16** e **17**.
```

## P6288-Q017
- recorte: `_banco/pendentes/fmabc/P6288-Q017.png`
- motivos: há texto depois das alternativas (““Como vou abandonar a pessoa que eu mais amo?” Foi”): conferir se é desta questão

```
{{fonte:1}}

A temática escolhida e a maneira como são construídas as imagens, principalmente nas duas primeiras estrofes, são aspectos desse soneto que remetem ao
  (A) Dadaísmo.
  (B) Realismo.
  (C) Simbolismo.
  (D) Parnasianismo.
  (E) Arcadismo. Considere o trecho da reportagem para responder às questões **18** e **19**.
```

## P6293-Q013
- recorte: `_banco/pendentes/fmabc/P6293-Q013.png`
- motivos: há texto depois das alternativas (“Pede o desejo, dama, que vos veja, Não entende o q”): conferir se é desta questão

```
Examine o meme, publicado pelo perfil @ancientcringe no Instagram, em 10.08.2023.

{{img:1}}

{{fonte:1}}

O meme permite caracterizar seu autor como
  (A) rancoroso.
  (B) teimoso.
  (C) leviano.
  (D) distraído.
  (E) precavido. Leia o soneto de Luís de Camões para responder às questões de **14** a **20**.
```

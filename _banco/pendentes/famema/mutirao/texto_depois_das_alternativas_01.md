# Mutirão famema — texto depois das alternativas (4 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7771-Q010
- recorte: `_banco/pendentes/famema/P7771-Q010.png`
- motivos: há texto depois das alternativas (“**Matemática**”): conferir se é desta questão

```
Um cartaz de um loteamento dizia o seguinte:

*“Não seja pão-duro! Faça como aqueles que adquiriram um lote* *no meio do Paraíso Verde e curtirão a paz e a beleza pelo resto da* *vida!”*

O argumento básico de quem pretende vender um lote é
  (A) o constrangimento social.
  (B) a intimidação pelo medo.
  (C) a proteção ambiental.
  (D) a conveniência econômica.
  (E) as boas relações sociais.
```

## P7771-Q035
- recorte: `_banco/pendentes/famema/P7771-Q035.png`
- motivos: há texto depois das alternativas (“**Física**”): conferir se é desta questão

```
“While” in “keeping ahead of the curve is rewarded, while missing the boat is met with peril” (lines 2-3) connects two
  (A) required actions.
  (B) harmful decisions.
  (C) desirable conditions.
  (D) promising prospects.
  (E) contrasting situations.
```

## P7780-Q002
- recorte: `_banco/pendentes/famema/P7780-Q002.png`
- motivos: há texto depois das alternativas (“A vida nas cidades me enfastia, Enoja-me o tropel<”): conferir se é desta questão

```
Para responder às questões **01** e **02**, examine a tirinha do cartunista Adão Iturrusgarai.

{{img:1}}

21 tropel: barulho, confusão.

{{fonte:1}}

{{fonte:2}}

Na construção do sentido de sua tirinha, o cartunista explora, sobretudo, o recurso expressivo denominado
  (A) metalinguagem.
  (B) eufemismo.
  (C) intertextualidade.
  (D) hipérbole.
  (E) ambiguidade. Leia o poema do poeta romântico Fagundes Varela, para responder às questões de **03** a **05**.
```

## P7786-Q033
- recorte: `_banco/pendentes/famema/P7786-Q033.png`
- motivos: há texto depois das alternativas (“Read the excerpt from the song “Can’t Help Falling”): conferir se é desta questão

```
Leia o texto para responder às questões de **31** a **33**.

A gender stereotype is a generalized view or preconception about attributes or characteristics, or the roles that are or ought to be possessed by, or performed by, women and men. A gender stereotype is harmful when it limits women’s and men’s capacity to develop their personal abilities, pursue their professional careers and/or make choices about their lives.

Whether clearly hostile (such as “women are irrational”) or seemingly benign (“women are nurturing”), harmful stereotypes perpetuate inequalities. For example, the traditional view of women as care givers means that child care responsibilities often fall exclusively on women.

Further, gender stereotypes compounded and intersecting with other stereotypes have a disproportionate negative impact on certain groups of women, such as women from minority or indigenous groups, women with disabilities or with lower economic status, migrant women etc.

{{fonte:1}}

{{fonte:2}}

No trecho do segundo parágrafo “the traditional view of women as care givers means <u>that</u> child care responsibilities often fall exclusively on women”, o termo sublinhado é empregado com a mesma função do termo sublinhado em:
  (A) She wants to try <u>that</u> restaurant.
  (B) I didn’t see <u>that</u> coming.
  (C) She doesn’t feel <u>that</u> tired after the workout.
  (D) The label says <u>that</u> the product is organic.
  (E) She didn’t run <u>that</u> fast in the race.
```

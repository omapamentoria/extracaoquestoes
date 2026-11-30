# Mutirão fmj — tabela (2 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmj.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6311-Q066
- recorte: `_banco/pendentes/fmj/P6311-Q066.png`
- motivos: tabela transcrita automaticamente — conferir

```
Na medicina, o óxido de cálcio é utilizado para o tratamento de queimaduras de segundo e terceiro graus. Esse composto é obtido pela calcinação (aquecimento) do carbonato de cálcio, até sua transformação em cal viva.

{{fonte:1}}

| substância | ∆Ho (kJ · mol – 1) f |
|---|---|
| CaCO (s) 3 CaO (s) CO (g) 2 | – 1 206,9<br>– 635,5<br>– 394,0 |

A partir dos dados da tabela, é correto afirmar que o valor da variação de entalpia, em kJ · mol<sup>–</sup><sup>1</sup>, da reação de calcinação é igual a
  (A) – 354,0.
  (B) + 177,4.
  (C) – 2 239,0.
  (D) + 1 029,5.
  (E) + 394,0.
```

## P6315-Q040
- recorte: `_banco/pendentes/fmj/P6315-Q040.png`
- motivos: tabela transcrita automaticamente — conferir

```
As figuras representam raios de mesma luz monocromática que sofrem refração ao incidirem na superfície de separação de dois meios diferentes.

{{img:1}}

Os meios e seus respectivos índices de refração absolutos estão indicados na tabela.

| meio | vidro crown | lantânio | diamante |
|---|---|---|---|
| índice de refração | 1,52 | 1,90 | 2,40 |

Os meios A, B e C são, respectivamente,
  (A) lantânio, vidro crown e diamante.
  (B) lantânio, diamante e vidro crown.
  (C) vidro crown, diamante e lantânio.
  (D) vidro crown, lantânio e diamante.
  (E) diamante, lantânio e vidro crown.
```

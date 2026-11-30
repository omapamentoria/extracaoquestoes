# Mutirão ssa_upe2 — casamento (1 questões)

A questão parece com uma que já está no banco, mas não igual. Diga se é a MESMA questão (_casa) ou outra (nada a fazer).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe2.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9914-Q043
- recorte: `_banco/pendentes/ssa_upe2/P9914-Q043.png`
- motivos: semelhança 0.942 com a questão 10183 do banco

```
Leia o texto a seguir.

Os traços de uma identidade social e política caracterizam uma dada coletividade perante as demais. É o conjunto dessas características sociais que orienta a interação dos membros dessa sociedade com relação às demais sociedades, bem como a diferencia das outras. São as características culturais, linguísticas, religiosas, musicais, culinárias, dentre outras, que representam os hábitos de uma comunidade.

A identidade social é política porque está vinculada ao pertencimento a uma comunidade política, formada/ expressa por um Estado-Nação, com bases legais próprias que regulam a interação do cidadão perante seu Estado e com os demais membros da comunidade.

{{fonte:1}}

O tema tratado no texto pode ser relacionado ao conceito sociológico de
  (A) cidadania plena.
  (B) liberdade individual.
  (C) identidade histórico-econômica.
  (D) alienação trabalhista.
  (E) disrupção econômica.
```

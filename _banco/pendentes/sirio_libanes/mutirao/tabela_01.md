# Mutirão sirio_libanes — tabela (1 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/sirio_libanes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7105-Q019
- recorte: `_banco/pendentes/sirio_libanes/P7105-Q019.png`
- motivos: tabela transcrita automaticamente — conferir

```
Na primeira semana de determinado mês, os menores tempos, em segundos, obtidos por 15 atletas de natação de certo clube estão registrados na tabela a seguir, com destaque para Etiene e Poliana, cujos resultados foram, respectivamente, 41 segundos e 40 segundos.

| 49 | 58 | 41 | 40 | 51 |
|---|---|---|---|---|
| 48 | 58 | 64 | 56 | 57 |
| 63 | 62 | 62 | 50 | 57 |

Na segunda semana desse mesmo mês, Poliana e Etiene novamente fizeram os menores tempos, sendo que o tempo de Etiene foi 2 segundos menor do que o tempo de Poliana. Considerando os resultados dos demais atletas, todos conseguiram baixar seus menores tempos, relativamente à semana anterior, em 3 segundos.

Se, na segunda semana desse mês, a média aritmética dos menores tempos desses 15 atletas foi igual a 52 segundos, o menor tempo obtido por Etiene nessa semana foi de
  (A) 40 s.
  (B) 41 s.
  (C) 38 s.
  (D) 39 s.
  (E) 42 s.
```

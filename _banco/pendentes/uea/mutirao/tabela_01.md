# Mutirão uea — tabela (2 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7884-Q058
- recorte: `_banco/pendentes/uea/P7884-Q058.png`
- motivos: tabela transcrita automaticamente — conferir

```
Foi solicitado a um grupo de 16 alunos que cada um deles atribuísse, a si mesmo, uma nota de 1 a 5, avaliando o próprio desempenho em uma atividade cultural. A nota que cada aluno atribuiu a si mesmo está registrada na tabela.

| 3 | 5 | 3 | 4 |
|---|---|---|---|
| 4 | 2 | 4 | 3 |
| 5 | 5 | 3 | 5 |
| 3 | 3 | 5 | 3 |

A média, a moda e a mediana dessas notas são, respectivamente,
  (A) 3; 3,5 e 3,75.
  (B) 3,75; 3,5 e 3.
  (C) 3,75; 3 e 4.
  (D) 3,75; 3 e 3,5.
  (E) 3,5; 4 e 3,75.
```

## P7895-Q042
- recorte: `_banco/pendentes/uea/P7895-Q042.png`
- motivos: tabela transcrita automaticamente — conferir

```
As ruas de um bairro estão representadas por uma malha quadriculada. Gustavo está na esquina G e quer caminhar até a casa de Elvia, que fica na esquina E, e, em seguida, até a casa de Fabrício, na esquina F. Para ir até Elvia, Gustavo só pode caminhar para baixo ou para a direita e, para ir até Fabrício, ele só pode caminhar para cima ou para a direita, não sendo permitidos caminhos diagonais. A figura ilustra uma possibilidade de trajeto completo.

|  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

O número de trajetos diferentes que Gustavo poderá fazer é
  (A) 25.
  (B) 50.
  (C) 75.
  (D) 150.
  (E) 300.
```

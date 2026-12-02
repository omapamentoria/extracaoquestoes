# Mutirão anhembi — tabela (1 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/anhembi.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6025-Q017
- recorte: `_banco/pendentes/anhembi/P6025-Q017.png`
- motivos: tabela transcrita automaticamente — conferir

```
As notas de 20 alunos de uma turma estão tabeladas a seguir:

| 4,8 | 5,0 | 9,1 | 3,7 | 9,1 | 3,7 | 9,1 | 8,6 | 7,1 | 4,8 |
|---|---|---|---|---|---|---|---|---|---|
| 9,7 | 9,1 | 7,0 | 7,4 | 9,9 | 6,3 | 8,9 | 8,0 | 6,3 | 9,1 |

A área do quadrilátero PQRS é

A nota de Beatriz corresponde à moda das notas dos alunos e a nota de Mariana corresponde à mediana dessas notas. Portanto, a nota de Beatriz é
  (A) menor que a nota de Mariana em 6,2 pontos.
  (B) menor que a nota de Mariana em 1,4 ponto.
  (C) maior que a nota de Mariana em 6,2 pontos.
  (D) igual à nota de Mariana.
  (E) maior que a nota de Mariana em 1,4 ponto.
```

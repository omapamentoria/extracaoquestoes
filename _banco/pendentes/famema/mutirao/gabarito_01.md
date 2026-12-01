# Mutirão famema — gabarito (2 questões)

Sem gabarito. NÃO invente: só marque _fora com o motivo se o gabarito oficial da mesma cor não traz a questão.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7780-Q015
- recorte: `_banco/pendentes/famema/P7780-Q015.png`
- motivos: sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
Em um programa de auditório, seis pessoas tiveram que listar em folhas de papel o maior número possível de objetos cujos nomes começavam com a letra A, no tempo de 1 minuto. Ao final desse tempo, cada participante apresentou quantidades diferentes de registros: 9, 10, 15, 18, 20 e 21 objetos.

Na conferência das listas apresentadas, os juízes do programa desclassificaram um dos participantes, o que fez com que a média aritmética do número de objetos, que havia sido calculada levando-se em consideração as quantidades de registros dos seis participantes, fosse 0,1 maior do que a média aritmética da quantidade de registros dos cinco participantes que permaneceram na disputa. Na situação descrita, o número de objetos listados inicialmente pelo participante que foi eliminado da disputa era igual a
  (A) 10.
  (B) 18.
  (C) 15.
  (D) 21.
  (E) 20.
```

## P7780-Q016
- recorte: `_banco/pendentes/famema/P7780-Q016.png`
- motivos: sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
De acordo com a relação de Euler, em qualquer poliedro convexo o número de arestas supera em 2 unidades a soma do número de faces com o número de vértices. Em um dodecaedro regular, que é um poliedro de 20 vértices e 12 faces regulares idênticas, suas faces são polígonos regulares de
  (A) 6 lados.
  (B) 12 lados.
  (C) 15 lados.
  (D) 10 lados.
  (E) 5 lados.
```

# Mutirão santa_casa — tabela (2 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/santa_casa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7048-Q079
- recorte: `_banco/pendentes/santa_casa/P7048-Q079.png`
- motivos: tabela transcrita automaticamente — conferir; tabela transcrita automaticamente — conferir

```
Observe a matriz M e sua representação gráfica na tela de um computador, com 0 representando pixel branco e 1 representando pixel verde.

{{img:1}}

|  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

Seja N a matriz dada por:

{{img:2}}

Considere a representação gráfica a seguir:

|  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

Uma operação matricial que resulta nessa representação é
  (A) M<sup>t</sup> - N
  (B) N - M<sup>t</sup>
  (C) M**<sup>–</sup>**<sup>1</sup> - N
  (D) M<sup>t</sup> + N
  (E) M**<sup>–</sup>**<sup>1</sup> + N
```

## P7075-Q054
- recorte: `_banco/pendentes/santa_casa/P7075-Q054.png`
- motivos: tabela transcrita automaticamente — conferir

```
Para o estudo de equilíbrio reacional foram realizados, separadamente, os experimentos 1, 2, 3 e 4, com reações químicas no estado gasoso em sistemas fechados. As condições experimentais são apresentadas na tabela.

| Condições do equilíbrio I | Condições do equilíbrio II |
|---|---|
| V = 10 L T = 125 oC P = 1,0 atm | V = 2 L T = 125 oC P = 5,0 atm |

As reações químicas dos experimentos são representadas nas equações a seguir:

{{img:1}}

Considerando-se separadamente cada um dos experimentos realizados, as reações que tiveram aumento da formação dos produtos ao se passar das condições do equilíbrio I para as condições do equilíbrio II são as dos experimentos
  (A) 3 e 4.
  (B) 2 e 3.
  (C) 1 e 4.
  (D) 1 e 3.
  (E) 2 e 4.
```

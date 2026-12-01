# Mutirão ufg — tabela (4 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufg.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8721-Q031
- recorte: `_banco/pendentes/ufg/P8721-Q031.png`
- motivos: tabela transcrita automaticamente — conferir; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Os agentes de trânsito dão comandos para condutores e pedestres usando o apito. Esses comandos são caracterizados por silvos curtos e/ou longos. Durante um turno de 6 horas, foi registrada a frequência do uso dos comandos conforme apresentado no quadro a seguir.

| Comandos | Frequências |
|---|---|
| 1 silvo curto | 84 |
| 2 silvos curtos | 126 |
| 1 silvo longo | 56 |
| 2 silvos longos | 42 |
| 1 silvo curto + 1 silvo longo | 112 |

A razão do total de comandos emitidos usando um único tipo de silvo pelo total de comandos dados é
  (A) {{img:1}}
  (B) \(\frac{7}{5}\)

{{img:2}}
  (C) \(\frac{8}{2}\)
  (D) \(\frac{3}{11}\)
  (E) 15
```

## P8728-Q033
- recorte: `_banco/pendentes/ufg/P8728-Q033.png`
- motivos: tabela transcrita automaticamente — conferir

```
O decibel é uma escala logarítmica que tem por objetivo comparar uma dada intensidade *I* de uma fonte sonora, em w/m<sup>2</sup>, com a menor intensidade de som que pode ser observada por um ser humano, o chamado limiar de audibilidade, cujo valor é *I<sub>0</sub>* = 10<sup>−12</sup> w/m<sup>2</sup>. A medida da intensidade de uma fonte sonora, em decibel, é dada por *dB* *= 10 log (I/I<sub>0</sub>)*. O quadro a seguir apresenta os valores em decibéis medidos em duas fontes sonoras.

| **Fonte** | **dB** |
|---|---|
| Música relaxante | 40 |
| Show de rock | 110 |

A medida de intensidade sonora *I*, em w/m<sup>2</sup>, nesse show de rock, é quantas vezes mais intensa que nessa música relaxante?
  (A) 1015.
  (B) 109.
  (C) 107.
  (D) 2,75.
  (E) 0,36.
```

## P8728-Q042
- recorte: `_banco/pendentes/ufg/P8728-Q042.png`
- motivos: tabela transcrita automaticamente — conferir

```
O quadro a seguir apresenta alguns minerais, a escala de Mohs (*M*) e a sua dureza absoluta *D(M)*.

| **Mineral** | ***M*** | ***D(M)*** |
|---|---|---|
| Calcita | 3 | 9 |
| Fluorita | 4 | 21 |
| Obsidiana | 5 | 48 |
| Jadeíta | 6 | 72 |
| Quartzo | 7 | 100 |

{{fonte:1}}

Considere a função *I(M)* definida por: *I(M) =*

Entre os

minerais apresentados no quadro, o que apresenta maior *I(M)* é o(a)
  (A) calcita.
  (B) fluorita.
  (C) obsidiana.
  (D) jadeíta.
  (E) quartzo.
```

## P8728-Q046
- recorte: `_banco/pendentes/ufg/P8728-Q046.png`
- motivos: tabela transcrita automaticamente — conferir

```
O álbum da Copa do Mundo de 2026 tem espaços destinados para colar 980 figurinhas, sendo 912 em papel couché e 68 metalizadas. Um colecionador registra em um aplicativo as figurinhas já coladas no álbum. O aplicativo mostra também um quadro com estatísticas sobre a quantidade de figurinhas já coladas. Num determinado dia, eram apresentadas as seguintes informações:

| **Tipo** | **Coladas** |
|---|---|
| papel couché | 480 |
| metalizadas | 17 |
| Total | 497 |

Então o colecionador compra vários pacotes de figurinhas, cola as faltantes no álbum e registra no aplicativo. Ele verifica que já colou 56,25% das figurinhas em papel couché e 55% do total de figurinhas. O número de figurinhas em papel couché e o número de metalizadas que foram coladas após essa última compra dos pacotes pelo colecionador, foram, respectivamente,
  (A) 33 e 9.
  (B) 33 e 26.
  (C) 42 e 9.
  (D) 42 e 26.
  (E) 71 e 9.
```

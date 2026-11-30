# Mutirão famerp — tabela (5 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7805-Q037
- recorte: `_banco/pendentes/famerp/P7805-Q037.png`
- motivos: tabela transcrita automaticamente — conferir

```
postos, com velocidades escalares constantes e iguais, de módulos 60 cm/s. No instante t = 0, a corda apresenta-se com a configuração representada na figura 1.

{{img:1}}

Após a superposição desses dois pulsos, a corda se apresentará com a configuração representada na figura 2.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Considerando a superposição apenas desses dois pulsos, a configuração da corda será a representada na figura 2, pela primeira vez, no instante
  (A) 1,0 s.
  (B) 1,5 s.
  (C) 2,0 s.
  (D) 2,5 s.
  (E) 3,0 s.
```

## P7810-Q052
- recorte: `_banco/pendentes/famerp/P7810-Q052.png`
- motivos: tabela transcrita automaticamente — conferir

```
Analise a tabela, que mostra a composição de alguns minerais de ferro.

| Mineral | Composição | Massa molar (g/mol) |
|---|---|---|
| goethita | Fe O .H O 2 3 2 | 178 |
| hematita | Fe O 2 3 | 160 |
| pirita | FeS<sub>2</sub> | 120 |
| siderita | FeCO<sub>3</sub> | 116 |

Os minerais que apresentam maior e menor porcentagem em massa de ferro são, respectivamente,
  (A) goethita e pirita.
  (B) hematita e siderita.
  (C) pirita e siderita.
  (D) hematita e pirita.
  (E) goethita e hematita.
```

## P7825-Q036
- recorte: `_banco/pendentes/famerp/P7825-Q036.png`
- motivos: tabela transcrita automaticamente — conferir

```
Analise os dados apresentados para uma determinada rocha.

| Solubilidade do mineral na água | Alta |
|---|---|
| Estrutura da rocha | Muito fraturada |
| Chuva | Alta |
| Temperatura | Quente |
| Espessura do perfil de solo | Espessa |
| Material orgânico no solo | Alto |

{{fonte:1}}

Considerando os dados do quadro, a rocha analisada apresenta
  (A) lento processo de erosão.
  (B) rápido afloramento em superfície.
  (C) lento processo de desagregação.
  (D) grande potencial orogenético.
  (E) rápida taxa de intemperização.
```

## P7825-Q046
- recorte: `_banco/pendentes/famerp/P7825-Q046.png`
- motivos: tabela transcrita automaticamente — conferir

```
No quadro, os números de 1 a 3 representam tipos de células encontrados em diferentes seres vivos. Os sinais (+) e (–) indicam, respectivamente, presença e ausência de algumas estruturas celulares.

| Estruturas celulares | 1 | 2 | 3 |
|---|---|---|---|
| Parede celular | + | – | + |
| Envoltório nuclear | + | + | – |
| Ribossomos | + | + | + |
| Mitocôndrias | + | + | – |
| Centríolos | – | + | – |

As células 1, 2 e 3 pertencem, respectivamente, aos seres vivos
  (A) euglena, avenca, ameba.
  (B) goiabeira, anfioxo, arquea.
  (C) lactobacilo, pinheiro, vírus.
  (D) musgo, clorofícea, bactéria.
  (E) cogumelo, rato, levedura.
```

## P7829-Q053
- recorte: `_banco/pendentes/famerp/P7829-Q053.png`
- motivos: tabela transcrita automaticamente — conferir

```
O ponto de ebulição das substâncias está relacionado com o tipo de interação existente entre suas moléculas e com a massa molecular. O quadro apresenta substâncias com massas moleculares próximas e suas respectivas fórmulas estruturais.

| OH | O | O OH |  |
|---|---|---|---|
| butan-1-ol | butanona | ácido butanoico | butano |

A ordem crescente de temperaturas de ebulição das substâncias apresentadas no quadro é
  (A) butanona – butano – butan-1-ol – ácido butanoico.
  (B) butan-1-ol – butanona – ácido butanoico – butano.
  (C) ácido butanoico – butan-1-ol – butanona – butano.
  (D) butano – ácido butanoico – butanona – butan-1-ol.
  (E) butano – butanona – butan-1-ol – ácido butanoico.
```

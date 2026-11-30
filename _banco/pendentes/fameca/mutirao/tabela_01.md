# Mutirão fameca — tabela (10 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fameca.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6385-Q016
- recorte: `_banco/pendentes/fameca/P6385-Q016.png`
- motivos: tabela transcrita automaticamente — conferir

```
Para verificar a digestão de alguns alimentos, foram colocadas diferentes secreções do tubo digestório humano em cinco tubos de ensaio. As soluções foram mantidas à temperatura de 38 ºC e em pH diferentes, conforme a tabela.

| tubo de ensaio | conteúdo | pH |
|---|---|---|
| A | carne + suco gástrico | 8 |
| B | carne + suco pancreático | 2 |
| C | amido de milho + saliva | 7 |
| D | amido de milho + saliva fervida | 7 |
| E | amido de milho + bile | 8 |

Sobre os ensaios realizados, é correto afirmar que
  (A) nos tubos A e B serão encontradas moléculas de peptídeos.
  (B) no tubo C serão encontradas moléculas de maltose.
  (C) nos tubos C e D serão encontradas moléculas de sacarose.
  (D) no tubo A serão encontradas moléculas de aminoácidos.
  (E) nos tubos D e E serão encontradas moléculas de monossacarídeos.
```

## P6385-Q019
- recorte: `_banco/pendentes/fameca/P6385-Q019.png`
- motivos: tabela transcrita automaticamente — conferir

```
A pelagem em cães labradores é determinada por dois pares de alelos que interagem conforme indicado na tabela.

| fenótipo | genótipo |
|---|---|
| amarelo | *eebb* |
| amarelo | *eeB_* |
| chocolate | *E_bb* |
| preto | *E_B_* |

Cruzou-se um macho di-híbrido com uma fêmea chocolate, cujo pai era amarelo. A proporção de descendentes preto, chocolate e amarelo será, respectivamente, de:
  (A) 3 : 3 : 2.
  (B) 9 : 3 : 4.
  (C) 4 : 1 : 3.
  (D) 9 : 6 : 1.
  (E) 4 : 2 : 2.
```

## P6385-Q058
- recorte: `_banco/pendentes/fameca/P6385-Q058.png`
- motivos: tabela transcrita automaticamente — conferir

```
Três ampolas seladas, rotuladas como 1, 2 e 3, contêm amostras das substâncias indicadas na tabela, não necessariamente nesta ordem.

| substância | ponto de fusão | ponto de ebulição |
|---|---|---|
| NO<sub>2</sub> | –11 <sup>o</sup>C | +21 <sup>o</sup>C |
| SO<sub>2</sub> | –75 <sup>o</sup>C | –10 <sup>o</sup>C |
| C H 3 8 | –188 <sup>o</sup>C | – 42 <sup>o</sup>C |

Para identificação das substâncias contidas nas ampolas, as amostras foram submetidas a duas etapas de resfriamento.

1.<sup>a</sup> etapa: T = –5 <sup>o</sup>C e P = 1 atm  
Resultado: as substâncias contidas nas ampolas 1, 2 e 3 apresentaram-se, respectivamente, nas fases gasosa, líquida e gasosa.

2.<sup>a</sup> etapa: T = –100 <sup>o</sup>C e P = 1 atm  
Resultado: as substâncias contidas nas ampolas 1, 2 e 3 apresentaram-se, respectivamente, nas fases sólida, sólida e líquida.

É correto afirmar que as substâncias NO<sub>2</sub>, SO<sub>2</sub> e C<sub>3</sub>H<sub>8</sub> estão, respectivamente, nas ampolas
  (A) 2, 3 e 1.
  (B) 2, 1 e 3.
  (C) 1, 3 e 2.
  (D) 3, 2 e 1.
  (E) 1, 2 e 3.
```

## P6385-Q059
- recorte: `_banco/pendentes/fameca/P6385-Q059.png`
- motivos: tabela transcrita automaticamente — conferir

```
Para neutralizar um resíduo de laboratório que contém ácido fosfórico (H<sub>3</sub>PO<sub>4</sub>), um professor de química tem à sua disposição cinco reagentes, indicados na tabela.

| reagentes | massa molar (g/mol) |
|---|---|
| NaOH | 40 |
| KOH | 56 |
| Ba(OH)<sub>2</sub> | 171 |
| Aℓ(OH)<sub>3</sub> | 78 |
| Ca(OH)<sub>2</sub> | 74 |

Consegue-se neutralizar o resíduo com a menor quantidade em massa do reagente
  (A) Ca(OH)<sub>2</sub>.
  (B) Ba(OH)<sub>2</sub>.
  (C) Aℓ(OH)<sub>3</sub>.
  (D) NaOH.
  (E) KOH.
```

## P6404-Q022
- recorte: `_banco/pendentes/fameca/P6404-Q022.png`
- motivos: tabela transcrita automaticamente — conferir

```
Duas secreções foram extraídas de diferentes órgãos do sistema digestório humano. As secreções foram misturadas e colocadas nos tubos A e B. Adicionou-se aos tubos a mesma quantidade de glicídios, glicerídios e peptídios. Os tubos A e B foram mantidos a 36 °C e 48 °C, respectivamente. O quadro mostra os resultados positivos e negativos para a ação das secreções nos dois tubos.

| Nutrientes | Tubo A (36 °C) | Tubo B (48 °C) |
|---|---|---|
| Glicídios | + | – |
| Glicerídios | + | + |
| Peptídios | + | – |

As secreções foram extraídas
  (A) do pâncreas e da glândula salivar.
  (B) do fígado e do estômago.
  (C) da glândula salivar e do estômago.
  (D) do estômago e do pâncreas.
  (E) do pâncreas e do fígado.
```

## P6414-Q010
- recorte: `_banco/pendentes/fameca/P6414-Q010.png`
- motivos: tabela transcrita automaticamente — conferir; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Considere a planificação de uma pirâmide reta de base quadrada.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

O volume dessa pirâmide é
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P6414-Q040
- recorte: `_banco/pendentes/fameca/P6414-Q040.png`
- motivos: tabela transcrita automaticamente — conferir

```
A figura mostra um objeto colocado em frente a um espelho plano E, inclinado em relação ao eixo vertical do objeto.

|  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

A imagem desse objeto, conjugada pelo espelho, é representada por:
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P6414-Q041
- recorte: `_banco/pendentes/fameca/P6414-Q041.png`
- motivos: tabela transcrita automaticamente — conferir; texto curto solto junto da imagem (“Diapasão”): pode ser rótulo da figura — conferir

```
Analise a tabela que apresenta as frequências aproximadas da 4<sup>a</sup> oitava das notas musicais.

| Notas | Frequência (Hz) |
|---|---|
| Dó | 264 |
| Ré | 300 |
| Mi | 330 |
| Fá | 352 |
| Sol | 396 |
| Lá | 440 |
| Si | 495 |

Um diapasão emite uma nota musical cuja amplitude sonora é descrita pelo gráfico.

Diapasão

{{img:1}}

De acordo com as informações fornecidas, a nota musical emitida pelo diapasão é
  (A) Lá.
  (B) Ré.
  (C) Sol.
  (D) Dó.
  (E) Mi.
```

## P6427-Q021
- recorte: `_banco/pendentes/fameca/P6427-Q021.png`
- motivos: tabela transcrita automaticamente — conferir

```
Em um experimento, pesquisadores dividiram uma popula­ ção de moscas em dois grupos (1 e 2). O grupo 1 foi mantido em seu habitat natural e o grupo 2 foi realocado para um ambiente com condições bióticas e abióticas adversas. Após duas décadas, os pesquisadores permitiram diferentes cru­ zamentos entres os grupos de moscas e os resultados estão indicados no quadro.

| Cruzamentos entre grupos | Descendentes |
|---|---|
| 1 x 1 | viáveis |
| 1 x 2 | inviáveis |
| 2 x 2 | viáveis |

De acordo com os resultados obtidos, conclui­se que ocorreu um fenômeno biológico chamado
  (A) especiação.
  (B) deriva genética.
  (C) convergência adaptativa.
  (D) biomagnificação.
  (E) sucessão ecológica.
```

## P6431-Q022
- recorte: `_banco/pendentes/fameca/P6431-Q022.png`
- motivos: tabela transcrita automaticamente — conferir

```
O quadro apresenta os anticódons relativos a quatro aminoácidos.

| Aminoácidos | Anticódons |
|---|---|
| Metionina | UAC |
| Lisina | UUU, UUC |
| Fenilalanina | AAG, AAA |
| Glicina | GCU, CCG, CCC, CCA |

Considere que um peptídeo é composto pela seguinte sequência de aminoácidos:

metionina – lisina – fenilalanina – glicina

O trecho de DNA que codificou esse peptídeo é composto pela sequência de bases nitrogenadas
  (A) ATGAAGTTTGGG.
  (B) TACTTTAACGGC.
  (C) TACTTCAAACCA.
  (D) ATGAAATTCCCC.
  (E) TACAAGTTGCGA.
```

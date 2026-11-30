# Mutirão puc_camp — tabela (9 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_camp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6577-Q031
- recorte: `_banco/pendentes/puc_camp/P6577-Q031.png`
- motivos: tabela transcrita automaticamente — conferir

```
s de números 31 a 35

considere o texto abaixo.

*Jeremy Nicholson, ao estudar a absorção do cádmio, um*

*metal que provoca câncer, pelas células vermelhas do sangue,*

*observou os metabólitos – assinaturas de todas as reações*

*químicas que ocorrem no organismo. Descobriu, também, que os*

*microorganismos do intestino representam um papel crucial na*

*saúde e nas doenças humanas.*

*Em suas pesquisas, ele combina os metabólitos com bactérias*

*específicas. Isso, porém, só foi possível recentemente, pois as*

*bactérias só sobrevivem em ambientes altamente ácidos e livres de*

*oxigênio. As novas tecnologias de seqüenciamento de DNA*

*possibilitam a identificação das cerca de mil espécies de bactérias*

*do intestino, permitindo o lançamento de um projeto com a meta de*

*descrever completamente a flora intestinal humana.*

(Adaptado de Jeremy Nicholson. **Scientific American**. Brasil. Agosto, 2007)

Considere a seguinte tabela de potenciais padrão de redução:

| **Semi-reações** | **E° (V)** |
|---|---|
| Al<sup>3</sup><sup>+</sup> + 3e<sup>−</sup> → Al | −1,67 |
| Fe<sup>2</sup><sup>+</sup> + 2e<sup>−</sup> → Fe | −0,44 |
| Cd<sup>2</sup><sup>+</sup> + 2e<sup>−</sup> → Cd | −0,40 |
| Co<sup>2</sup><sup>+</sup> + 2e<sup>−</sup> → Co | −0,28 |
| H<sup>+</sup> + e<sup>−</sup> → ½ H<sub>2</sub> | 0,0 |

O metal cádmio, apesar de ser cancerígeno, é utilizado como revestimento de certos parafusos. Das espécies químicas da tabela, promoverá a oxidação desse metal, SOMENTE,
  (A) Al<sup>3</sup><sup>+</sup> e Fe<sup>2</sup><sup>+</sup>
  (B) Fe<sup>2</sup><sup>+</sup> e Co<sup>2</sup><sup>+</sup>
  (C) Fe<sup>2</sup><sup>+</sup> e H<sup>+</sup>
  (D) Co<sup>2</sup><sup>+</sup> e Al<sup>3</sup><sup>+</sup>
  (E) Co<sup>2</sup><sup>+</sup> e H<sup>+</sup>
```

## P6581-Q012
- recorte: `_banco/pendentes/puc_camp/P6581-Q012.png`
- motivos: tabela transcrita automaticamente — conferir

```
A *água potável*, segundo a Portaria n<sup>o</sup> 518/2004 do Ministério da Saúde, deve conter nitrato e nitrito, nas seguintes concentrações máximas:

| **Parâmetro** | **Valor máximo permitido (mg . L**<sup>−</sup>**<sup>1</sup>)** |
|---|---|
| Nitrato (NO −) 3 | 10 |
| Nitrito (NO −) 2 | 1 |

De acordo com esses dados, a concentração máxima permitida para nitrato, em mol . L<sup>−</sup><sup>1</sup>, é, aproximadamente,
  (A) 2,7 × 10<sup>−</sup><sup>6</sup>
  (B) 1,6 × 10<sup>−</sup><sup>5</sup>
  (C) 2,8 × 10<sup>−</sup><sup>5</sup>
  (D) 1,6 × 10<sup>−</sup><sup>4</sup>
  (E) 8,0 × 10<sup>−</sup><sup>4</sup> ________________________________________________________________
```

## P6597-Q011
- recorte: `_banco/pendentes/puc_camp/P6597-Q011.png`
- motivos: tabela transcrita automaticamente — conferir

```
ã para produzir 100 discos de pele reconstituída a partir de uma* *amostra, num processo que dura 6 semanas.*

*1<sup>a</sup> etapa: Com uma biópsia, extrai-se um pequeno pedaço* *de pele do voluntário.*

*2*<u>*<sup>a</sup>*</u> *etapa: Um braço robótico corta a pele em pedacinhos.*

*3<sup>a</sup> etapa: Com a ajuda de enzimas, uma máquina separa* *dois tipos de células: os queratinócitos, da superfície, e os fibroblas-* *tos, que compõem a parte interna da pele.*

*4<sup>a</sup> etapa: Os dois tipos são cultivados em biorreatores e se* *replicam. As células produzem colágeno, proteína que ajuda a unir e* *fortalecer os tecidos.*

*5*<u>*<sup>a</sup>*</u> *etapa: Os fibroblastos são despejados em frascos onde* *formam a derme. Nutrientes são adicionados para ajudar no pro-* *cesso.*

*6<sup>a</sup> etapa: Por cima da derme são acrescentados os querati-* *nócitos, que ajudam a formar a epiderme.*

*7*<u>*<sup>a</sup>*</u> *etapa: Fica tudo numa incubadora a 37* °*C até a pele* *adquirir a forma final. O resultado tem as mesmas camadas que for-* *mam o tecido humano: derme, epiderme e subdivisões.*

(Adaptado: **Revista Galileu**, julho de 2011, p. 47)

{{img:1}}

As *enzimas* são catalisadores naturais que, para atuação adequada, dependem do pH, como indica a tabela seguinte:

| **Enzima** | **Faixa de pH ideal de atuação** |
|---|---|
| pepsina | 2 a 4 |
| ptialina | 6 a 8 |
| tripsina | 8 a 10 |

A maior velocidade de reação no estômago humano decorre da atuação SOMENTE da
  (A) pepsina.
  (B) ptialina.
  (C) tripsina.
  (D) pepsina e da ptialina.
  (E) ptialina e da tripsina. ________________________________________________________________
```

## P6597-Q027
- recorte: `_banco/pendentes/puc_camp/P6597-Q027.png`
- motivos: tabela transcrita automaticamente — conferir

```
Nas *medusas* o principal excreta é a *amônia,* eliminada basicamente por difusão através da superfície das células. Outros animais possuem especializações para a excreção, além de eliminarem diferentes excretas nitrogenados. Analise a tabela:

| **Grupo** | **Especialização** | **Principal excreta** |
|---|---|---|
| I | rins | ácido úrico |
| II | metanefrídeos | amônia |
| III | rins | ureia |
| IV | túbulos de Malpighi | ácido úrico |

Para completar corretamente a tabela acima, I, II, III e IV devem ser substituídos, respectivamente, por
  (A) lagartos, moluscos, mamíferos e insetos.
  (B) anfíbios, nematelmintes, tartarugas e aranhas.
  (C) crustáceos, miriápodes, carnívoros e aves.
  (D) artrópodes, planárias, peixes ósseos e miriápodes.
  (E) anuros, esponjas, peixes cartilaginosos e anelídeos.
```

## P6657-Q029
- recorte: `_banco/pendentes/puc_camp/P6657-Q029.png`
- motivos: tabela transcrita automaticamente — conferir

```
Uma padaria produz bolos de três tamanhos utilizando ovos, farinha e açúcar nas quantidades indicadas na tabela. Ao final do dia constatou-se que para a produção de bolos foram gastos 186 ovos, 9,3 kg de farinha e 5,35 kg de açúcar.

| **Bolo** | **Ovos** | **Farinha (g)** | **Açúcar (g)** |
|---|---|---|---|
| Pequeno | 4 | 200 | 100 |
| Médio | 6 | 300 | 150 |
| Grande | 8 | 400 | 300 |

O número de bolos grandes produzidos nesse dia foi:
  (A) 10
  (B) 15
  (C) 7
  (D) 12
  (E) 8
```

## P6664-Q026
- recorte: `_banco/pendentes/puc_camp/P6664-Q026.png`
- motivos: tabela transcrita automaticamente — conferir

```
A curcumina, substância presente no açafrão, pode ser utilizada como um indicador de pH, pois apresenta uma coloração amarela em solução ácida (pH < 7,4) e uma coloração vermelha em solução básica (pH > 8,6). Considere o quadro abaixo:

| **Material** | **Concentração de íons H+ (mol/L)** |
|---|---|
| limão | 10<sup>−</sup><sup>2</sup> |
| tomate | 10<sup>−</sup><sup>4</sup> |
| água de torneira | 10<sup>−</sup><sup>7</sup> |
| sabonete líquido | 10<sup>−</sup><sup>10</sup> |
| água de cal | 10<sup>−</sup><sup>12</sup> |

Apresentarão cor vermelha com esse indicador, dentre os materiais do quadro, APENAS
  (A) limão e tomate.
  (B) água de torneira e água de cal.
  (C) sabonete líquido e água de cal.
  (D) limão, tomate e água de torneira.
  (E) água de torneira, sabonete líquido e água de cal.
```

## P6664-Q029
- recorte: `_banco/pendentes/puc_camp/P6664-Q029.png`
- motivos: tabela transcrita automaticamente — conferir

```
**Matemática e Raciocínio Lógico** − **Física**

Em um torneio de xadrez, Ana, Bruno, Carla e Daniel se enfrentaram uma vez, ou seja, cada um deles participou de três jogos. Uma vitória vale 3 pontos, um empate vale 1 ponto, e uma derrota vale 0 ponto. Ao final do torneio os jogadores acabaram com a seguinte pontuação:

O número de empates nesse torneio foi:
  (A) 4
  (B) 1
  (C) 0
  (D) 3
  (E) 2

| **Jogador** | **Pontuação Final** |
|---|---|
| Ana | 7 |
| Bruno | 5 |
| Carla | 4 |
| Daniel | 0 |
```

## P6698-Q026
- recorte: `_banco/pendentes/puc_camp/P6698-Q026.png`
- motivos: tabela transcrita automaticamente — conferir

```
O quadro a seguir indica o número de enfermeiras e médicas que estão disponíveis para fazer plantão no fim de semana em um hospital.

| Enfermeiras | 34 |
|---|---|
| Médica Generalista | 12 |

O hospital necessita do serviço de 15 enfermeiras e 5 médicas, tanto no sábado quanto no domingo, sendo que o profissional que trabalha no sábado não pode trabalhar no domingo, e vice-versa.

O número máximo de grades de trabalho distintas que o hospital pode fazer para o fim de semana (sábado e domingo) com os profissionais que estão disponíveis é igual a
  (A) \(\frac{"\,∙\,\#*!\,∙\,!"!}{(!+!\,∙\,+!)5\,∙\,*!}\)
  (B) \(\frac{\#*!\,∙\,!"!}{(!+!\,∙\,+!)5\,∙\,*!\,∙\,"!}\)
  (C) \(\frac{*\,∙\,\#*!\,∙\,!"!}{*!\,∙\,"!}\)
  (D) \(\frac{"\,∙\,\#*!\,∙\,!"!}{*!\,∙\,"!}\)
  (E) \(\frac{\#*!\,∙\,!"!}{*!\,∙\,"!}\)
```

## P6698E-Q008
- recorte: `_banco/pendentes/puc_camp/P6698E-Q008.png`
- motivos: tabela transcrita automaticamente — conferir

```
Para proteger tubulações de ferro usa-se um metal de sacrifício como representado a seguir.

{{img:1}}

(Adaptado de: Metais de sacrifício » Oito Metais (8metais.com.br))

Dos metais apresentados no quadro a seguir.

| **Semirreação de redução** | **E**° **(V)** |
|---|---|
| Cu2<sup>+</sup> + 2 e<sup>−</sup> → Cu(s) | +0,34 |
| Pb<sup>2</sup><sup>+</sup> + 2 e<sup>−</sup> → Pb(s) | −0,13 |
| Fe2<sup>+</sup> + 2 e<sup>−</sup> → Fe(s) | −0,44 |
| Zn2<sup>+</sup> + 2 e<sup>−</sup> → Zn(s) | −0,76 |
| A 3<sup>+</sup> + 3 e<sup>−</sup> → A (s) | −1,66 |

Pode(m) ser usado(s) como metal de sacrifício, APENAS
  (A) Cu(s).
  (B) Pb(s).
  (C) Cu(s) e Pb(s).
  (D) Zn(s) e A (s).
  (E) Pb(s), Zn(s) e A (s).
```

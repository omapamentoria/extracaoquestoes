# Mutirão ssa_upe — tabela (14 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P4014-Q011
- recorte: `_banco/pendentes/ssa_upe/P4014-Q011.png`
- motivos: tabela transcrita automaticamente — conferir

```
O professor Simões, de Educação Física, fez uma pesquisa dos “pesos” médios de seus alunos do 2<sup>o</sup> Ano A – turno da manhã – do Ensino Médio do Colégio Monteiro Lobato no início do ano letivo de 2024. O quadro a seguir apresenta os resultados obtidos pelo professor Simões.

|  | “Peso” (kg) |  | 50 | 52 | 54 | 58 | 60 | 62 | 64 |
|---|---|---|---|---|---|---|---|---|---|
|  | N<sup>o</sup> de alunos |  | 6 | 4 | 6 | 7 | 5 | 4 | 8 |

Em seguida, o professor Simões fez o cálculo do “peso” médio da turma utilizando uma *média* *ponderada* e chegou ao resultado 57,45 Kg. Qual é o percentual aproximado de alunos que estão abaixo do “peso” médio da turma?
  (A) 58%
  (B) 54%
  (C) 50%
  (D) 44%
  (E) 40%
```

## P4014-Q017
- recorte: `_banco/pendentes/ssa_upe/P4014-Q017.png`
- motivos: tabela transcrita automaticamente — conferir

```
A taxa de variação é um conceito matemático que descreve a mudança de uma quantidade em relação a outra quantidade, comumente utilizado em álgebra, e, em especial, no estudo das funções para descrever a velocidade com que uma grandeza muda em relação a outra. É possível calcular a taxa de variação de uma função em um determinado ponto ou em um intervalo de valores.

A figura a seguir é a representação gráfica da relação entre duas grandezas y e x.

|  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |

Qual é a taxa de variação da grandeza y relativamente à grandeza x?
  (A) 25%
  (B) 35%
  (C) 40%
  (D) 50%
  (E) 60%
```

## P4074-Q017
- recorte: `_banco/pendentes/ssa_upe/P4074-Q017.png`
- motivos: tabela transcrita automaticamente — conferir

```
A tabela a seguir apresenta alguns dados sobre substâncias usadas como flavorizantes, para conferir odor e sabor agradáveis aos alimentos artificiais e medicamentos.

| **Substância** | **Fórmula Molecular** | **Sabor Característico** |
|---|---|---|
| Acetato de Pentila | C H 0 7 14 2 | Banana |
| Cinamaldeído | C H 0 9 8 | Canela |
| Anetol | C H 0 10 12 | Anis |

Considerando três amostras de pastilhas com sabores distintos, cada uma contendo 1,0 g da substância flavorizante, e que a única diferença entre as amostras é justamente essa substância, analise as afirmativas a seguir:

I. A maior massa de oxigênio é observada na pastilha sabor banana.

II. Em massa, a porcentagem das substâncias flavorizantes é a mesma nas três pastilhas, mas, em mols, o teor de acetato de pentila é o menor.

III. Para que as pastilhas de anis e canela tenham o mesmo número de mols da substância flavorizante, o teor em massa de anetol deve ser maior que o teor de cinamaldeído.

Dados: Massas atômicas (u): H = 1; C = 12; O = 16

Está **CORRETO** o que se afirma em
  (A) I, apenas.
  (B) II, apenas.
  (C) I e III, apenas.
  (D) II e III, apenas.
  (E) I, II e III.
```

## P4082-Q019
- recorte: `_banco/pendentes/ssa_upe/P4082-Q019.png`
- motivos: tabela transcrita automaticamente — conferir

```
As idades dos atletas que participaram da Seleção Brasileira Masculina de Basquete, convocados para a preparação dos Jogos Olímpicos 2016, variaram de 24 a 36 anos, como se pode observar na tabela a seguir:

| ***Idade (anos)*** | 24 | 26 | 28 | 30 | 32 | 33 | 35 | 36 |
|---|---|---|---|---|---|---|---|---|
| ***Número de atletas*** | 3 | 1 | 1 | 1 | 1 | 4 | 1 | 2 |

De acordo com a tabela, a *média*, a *mediana* e a *moda* dessas idades são, respectivamente:
  (A) 30,5; 32,5 e 33
  (B) 31; 32 e 33
  (C) 31,5; 31 e 33
  (D) 30,5; 31 e 24
  (E) 31; 24 e 33
```

## P4141-Q014
- recorte: `_banco/pendentes/ssa_upe/P4141-Q014.png`
- motivos: tabela transcrita automaticamente — conferir

```
Everton criou uma escala E de temperatura, com base na temperatura máxima e mínima de sua cidade durante determinado período. A correspondência entre a escala E e a escala Celsius (C) é a seguinte:

| **<sup>o</sup>E** | **<sup>o</sup>C** |
|---|---|
| 0 | 16 |
| 80 | 41 |

Em que temperatura, aproximadamente, ocorre a solidificação da água na escala E?
  (A) - 16<sup>o</sup> E
  (B) - 32<sup>o</sup> E
  (C) - 38<sup>o</sup> E
  (D) - 51<sup>o</sup> E
  (E) - 58<sup>o</sup> E
```

## P4142-Q011
- recorte: `_banco/pendentes/ssa_upe/P4142-Q011.png`
- motivos: tabela transcrita automaticamente — conferir

```
O glifosfato (C<sub>3</sub>H<sub>8</sub>NO<sub>5</sub>P) é bastante utilizado no cultivo da soja, um dos pilares do agronegócio mundial. Em 2015, a Organização Mundial de Saúde (OMS) classificou o produto como “provavelmente cancerígeno para seres humanos”, o que causou eventual efervescência no mercado e interferiu na legislação dos países. No Brasil, o limite de glifosfato aceito é de 10 ppm.

As concentrações de glifostato, informadas nos rótulos de três produtos comercializados para a cultura da soja, estão indicadas no quadro a seguir:

| Produto | Concentração de glifostato |
|---|---|
| I | 480 g/L |
| II | 2,80x10<sup>-4</sup> M |
| III | 0,9 g/mL |

Considerando que todos os produtos recomendam diluição de 1 para 100 L antes da aplicação na lavoura da soja, está(ão) de acordo com a legislação atual apenas

Dados: C = 12 g/mol; H = 1 g/mol; N = 14 g/mol; O = 16 g/mol; P = 31 g/mol
  (A) I.
  (B) II.
  (C) III.
  (D) I e II.
  (E) II e III.
```

## P4144-Q013
- recorte: `_banco/pendentes/ssa_upe/P4144-Q013.png`
- motivos: tabela transcrita automaticamente — conferir

```
De acordo com um comunicado emitido pela Academia Americana de Pediatria, em 2015, não existem problemas na higienização dos dentes dos bebês e das crianças com cremes dentais que contêm flúor em sua composição. No entanto, esses produtos devem apresentar uma concentração de flúor entre 0,054 e 0,13 (título em massa), para se obter uma proteção adequada contra as cáries.

Foram realizados testes de qualidade relativos à presença do flúor nos seguintes cremes dentais recomendados para bebês e crianças:

| **Creme dental** | **Concentração de flúor (ppm)** |
|---|---|
| I | 500 |
| II | 750 |
| III | 1000 |
| IV | 1350 |
| V | 1800 |

Passaram, no teste de qualidade, apenas os cremes dentais
  (A) I e II.
  (B) III e IV.
  (C) II e III.
  (D) III, IV e V.
  (E) II, III e IV.
```

## P4204-Q016
- recorte: `_banco/pendentes/ssa_upe/P4204-Q016.png`
- motivos: tabela transcrita automaticamente — conferir

```
Os compostos voláteis prioritários encontrados em polpas de algumas frutas são os principais responsáveis pelos seus aromas, conforme indicado a seguir:

| Abacaxi | Butanoato de etila |
|---|---|
| Banana | Acetato de 2-metilbutila |
| Maçã verde | Etanoato de butila |
| Mangaba | Acetato de 3-metil-3-butenila |
| Pera | Acetato de pentila |

Uma empresa produz uma dessas substâncias por meio da reação de um álcool, representado a seguir, com anidrido acético ((CH<sub>3</sub>CO)<sub>2</sub>O), na presença de um catalisador e sob aquecimento.

{{img:1}}

A substância produzida exibe um aroma presente na polpa de
  (A) abacaxi.
  (B) banana.
  (C) maçã verde.
  (D) mangaba.
  (E) pera.
```

## P9671-Q016
- recorte: `_banco/pendentes/ssa_upe/P9671-Q016.png`
- motivos: tabela transcrita automaticamente — conferir; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
O Índice de Adiposidade Corporal (IAC), que mede o excesso de gordura no organismo, é calculado utilizando o tamanho da circunferência do quadril e segue a seguinte lógica: quanto maior for o tamanho do quadril, em centímetros, em relação à altura, em metros, mais acima do peso a pessoa está. A fórmula do IAC é a seguinte:

{{img:1}}

A classificação, em função do IAC, para homens e mulheres é diferente. Veja a tabela:

|  | *Peso normal* | *Sobrepeso* | *Obesidade* |
|---|---|---|---|
| *Homens* | 8 a 20 | 21 a 25 | Acima de 25 |
| *Mulheres* | 21 a 32 | 33 a 38 | Acima de 38 |

{{img:2}}

Se o jovem Enzo tem 2,0 metros de altura e se encontra na classificação obeso por ter um IAC de  
32 %, quantos centímetros, no mínimo, ele tem que perder na medida do quadril para passar para a categoria ―peso‖ normal? Adote √
  (A) 33,6 cm
  (B) 36,4 cm
  (C) 38,2 cm
  (D) 50,4 cm
  (E) 67,2 cm
```

## P9687-Q017
- recorte: `_banco/pendentes/ssa_upe/P9687-Q017.png`
- motivos: tabela transcrita automaticamente — conferir

```
O quadro a seguir apresenta o número de casos diários verificados de Covid-19 em cinco cidades A, B, C, D e E, de 19/04/2021 a 22/04/2021, assim como a média e o desvio padrão para cada uma dessas cidades.

| **Cidade** | **Número de casos 19/04/2021** | **Número de casos 20/04/2021** | **Número de casos 21/04/2021** | **Número de casos 22/04/2021** | Média | **Desvio padrão** |
|---|---|---|---|---|---|---|
| **A** | 135 | 148 | 176 | 141 | 150 | 15,70 |
| **B** | 138 | 144 | 121 | 197 | 150 | 28,42 |
| **C** | 170 | 149 | 183 | 98 | 150 | 32,38 |
| **D** | 175 | 146 | 161 | 118 | 150 | 21,13 |
| **E** | 173 | 139 | 144 | 144 | 150 | 13,44 |

Fonte: dados fictícios.

Como a média de casos foi a mesma para todas as cidades e nenhuma delas manteve um rigoroso decrescimento do número de casos nesse período, um veículo de comunicação deseja reportar qual dentre essas cinco cidades apresentou a distribuição mais regular do número de casos no período considerado.

Qual cidade deve ser reportada por esse veículo de comunicação?
  (A) A
  (B) B
  (C) C
  (D) D
  (E) E
```

## P9694-Q003
- recorte: `_banco/pendentes/ssa_upe/P9694-Q003.png`
- motivos: tabela transcrita automaticamente — conferir

```
O *Índice de Massa Corporal* (IMC) de uma pessoa permite situá-la em diferentes categorias em relação ao

seu peso. Esse índice, que depende da massa (kg) e da medida da altura (m), pode ser calculado pela seguinte

relação matemática:

{{img:1}}

O quadro a seguir apresenta as categorias de uma pessoa em função do valor do seu IMC.

| **Categoria** | **IMC** |
|---|---|
| *Abaixo do peso* | IMC < 20 |
| *Peso normal* | 20 ≤ IMC < 25 |
| *Sobrepeso* | 25 ≤ IMC < 30 |
| *Obesidade leve* | 30 ≤ IMC < 35 |
| *Obesidade moderada* | 35 ≤ IMC < 40 |
| *Obesidade mórbida* | IMC ≥ 40 |

Considerando os dados apresentados, qual é a medida aproximada da massa de Renata, que tem 1,50 m de

altura e está na categoria *sobrepeso* com IMC igual a 28?
  (A) 63 kg
  (B) 68 kg
  (C) 72 kg
  (D) 76 kg
  (E) 80 kg
```

## P9694-Q015
- recorte: `_banco/pendentes/ssa_upe/P9694-Q015.png`
- motivos: tabela transcrita automaticamente — conferir

```
O professor Odilon, de Educação Física, fez um levantamento das massas aproximadas dos alunos do 8° Ano

A da Escola Santa Tereza no início do ano letivo 2022. A tabela a seguir apresenta os resultados obtidos pelo

professor Odilon.

|  | Massa (kg) |  | 46 | 48 | 50 | 54 | 55 | 60 | 65 |
|---|---|---|---|---|---|---|---|---|---|
|  | N<sup>o</sup> de alunos |  | 2 | 4 | 6 | 5 | 3 | 3 | 2 |

Assinale a alternativa que indica, respectivamente, o número de alunos cuja massa era inferior a 54 quilogramas

e a moda das massas dos alunos da turma, no início do ano.
  (A) 17 e 54 kg
  (B) 12 e 50 kg
  (C) 13 e 50 kg
  (D) 12 e 54 kg
  (E) 12 e 55 kg
```

## P9706-Q009
- recorte: `_banco/pendentes/ssa_upe/P9706-Q009.png`
- motivos: tabela transcrita automaticamente — conferir; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
com relação aos homens.

{{fonte:1}}

Como um texto mais monitorado, o **Texto 4** cumpre certos requisitos no que diz respeito à norma de referência da língua portuguesa e a sua própria configuração sintática. A seguir, alguns desses aspectos são organizados num quadro analítico. Assim, assinale a alternativa que registra a análise **CORRETA**.

|  | **§** | **EXCERTO** | **ANÁLISE** |
|---|---|---|---|
| a) | 1º | “[...] reafirmando no contexto da época a figura da ‘Eva sedutora’ [...]” | Há uma expressão adverbial que deveria vir entre vírgulas, por ser de maior extensão. |
| b) | 2º | “Valorizam a harmonia e o equilíbrio [...]” | O plural do verbo é justificado pela concordância com o sujeito composto, que vem posposto a ele. |
| c) | 2º | “Relevante exemplo, nesse cenário, é a imagem da virgem Maria [...]” | Observa-se um exemplo de oração em ordem direta da língua portuguesa |
| d) | 3º | “[...] como prostituta e a primeira testemunha [...]” | Deveria haver uma vírgula antes do ‘e’, já que há mudança de sujeito das orações coordenadas. |
| e) | 5º | “[...] confere ‘à bruxa ou à santa’ o lugar que lhe convém [...]” | O pronome ‘lhe’ deveria assumir a forma plural (lhes), já que substitui dois antecedentes. |

Em relação ao mercado de trabalho, as mulheres também enfrentam desafios diários em busca de reconhecimento e igualdade de oportunidades e salários. Sobre esse aspecto, encontramos alguns dados no **Texto 5**, um **infográfico**.

{{img:1}}

{{fonte:2}}

**Texto 5**

```

## P9706-Q022
- recorte: `_banco/pendentes/ssa_upe/P9706-Q022.png`
- motivos: tabela transcrita automaticamente — conferir

```
A Escola Aprender tem uma única turma do 3º Ano formada por 20 estudantes. Nas avaliações do último bimestre, a média das notas e o desvio padrão da turma estão apresentados no quadro a seguir.

Em qual área avaliada a dispersão foi maior?
  (A) Linguagens
  (B) Redação
  (C) Ciências Humanas e Sociais
  (D) Ciências da Natureza
  (E) Matemática

| Área Avaliada | Média | Desvio Padrão |
|---|---|---|
| Linguagens | 7,8 | 0,69 |
| Redação | 8,5 | 0,78 |
| Ciências Humanas e Sociais | 9,5 | 0,80 |
| Ciências da Natureza | 6,5 | 0,50 |
| Matemática | 8,2 | 0,85 |
```

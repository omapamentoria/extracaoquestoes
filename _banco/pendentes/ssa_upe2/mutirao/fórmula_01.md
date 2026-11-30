# Mutirão ssa_upe2 — fórmula (21 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe2.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9910-Q017
- recorte: `_banco/pendentes/ssa_upe2/P9910-Q017.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “desnível;” e “é” na linha “onde é a inclinação da rampa, expressa em porcentagem (%); h é a altur” — ; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Encaixar uma rampa pode ser um pesadelo na hora do projeto. Mas só quem já precisou subir uma rampa inclinada, de cadeira de rodas, ou empurrar alguém sentiu na pele que um bom projeto faz toda a diferença nessa hora. O primeiro passo é aprender a calcular sua inclinação através da equação simples:

{{img:1}}

onde é a inclinação da rampa, expressa em porcentagem (%); h é a altura do desnível; é o comprimento da projeção horizontal. As rampas devem ter inclinação máxima de 8,33%. Em reformas, quando não existe a possibilidade de atender a essa inclinação máxima, é permitida a utilização de inclinações de até 12,5%.

{{fonte:1}}

Em uma reforma, na qual não foi possível atender a inclinação máxima de 8,33%, uma rampa deve vencer uma altura 17,5 metros menor que o comprimento da sua projeção horizontal, utilizando a inclinação máxima permitida.

Qual a medida da altura, em metros, dessa rampa?
  (A) 2,0
  (B) 2,4
  (C) 2,5
  (D) 3,5
  (E) 4,2
```

## P9918-Q016
- recorte: `_banco/pendentes/ssa_upe2/P9918-Q016.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
O texto a seguir traz uma curiosa história sobre o matemático francês De Moivre.

Há uma lenda interessante envolvendo a morte de De Moivre. Segundo ela, De Moivre teria revelado, certa ocasião, que daí para a frente teria que dormir, em cada dia, quinze minutos mais do que no dia precedente. E quando essa progressão aritmética atingiu 24 horas ele de fato teria morrido.

{{fonte:1}}

Supondo que, após a revelação de De Moivre, tenham-se passado xdias até a sua morte, quantas horas ele havia dormido no dia em que fez tal revelação?
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P9918-Q018
- recorte: `_banco/pendentes/ssa_upe2/P9918-Q018.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Partículas elementares e as forças da natureza.**

[...] a força eletromagnética entre dois elétrons é cerca de um milhão de milhões de milhões de milhões de milhões de milhões de milhões de vezes maior do que a força gravitacional.

{{fonte:1}}

A partir do exposto, a razão entre a força eletromagnética entre dois elétrons e a força gravitacional é cerca de
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P9922-Q002
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q002.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Leia o texto a seguir.

**Pesquisadores usarão receptores acústicos e transmissores para monitorar tubarões no litoral do Recife.**

[...] além dos dez novos receptores anunciados [...] pelo governo do estado, o investimento prevê a compra de 40 transmissores para o acompanhamento de tubarões que se aproximarem do litoral da Região Metropolitana do Recife. [...] o transmissor é o aparelho colocado no animal depois que ele é capturado e passa a emitir informações sobre o percurso dele na água. Já o receptor acústico é instalado num ponto fixo na orla e recebe sinais quando o animal está se aproximando da praia, num raio de 500 metros.

{{fonte:1}}

{{img:1}}

Tendo em vista o alcance dos instrumentos descritos no texto, qual é a área total, em metros quadrados, coberta por cada receptor acústico? Considere
  (A) 500
  (B) 3.140
  (C) 250.000
  (D) 785.000
  (E) 1.570.000
```

## P9922-Q017
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q017.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Texto para a questão 17.

Na construção de uma grade metálica para o portão de uma casa, um serralheiro idealizou uma sucessão de quadrados com 10 cm de lado inscritos em circunferências secantes entre si. Na figura a seguir, é possível observar essa composição, assim como a figura de uma flor em destaque, limitada por arcos dessas circunferências.

{{img:1}}

Qual é a medida do perímetro dessa figura formada pela flor, em centímetros?
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) 10
  (E) 20
```

## P9922-Q019
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q019.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Um arquiteto especialista em construir torres de cartas deu uma amostra da sua habilidade ao criar uma estrutura de 4 andares utilizando 30 cartas idênticas em apenas 20 segundos, conforme a figura a seguir, que representa a vista frontal dessa torre de cartas.

{{img:1}}

{{img:2}}

Qual é a medida da altura **h**, em centímetros, dessa torre de cartas? Considere
  (A) 28,56
  (B) 30,45
  (C) 35,25
  (D) 42,30
  (E) 43,50
```

## P9922-Q035
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q035.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
No comércio, encontramos água mineral natural e água mineral gaseificada, sendo esta última produzida dissolvendo gás carbônico, sob alta pressão e baixa temperatura. Todavia, o gás carbônico naturalmente presente na atmosfera também se dissolve na água mineral natural. Na produção da água gaseificada, a pressão parcial do gás carbônico é 300 vezes maior que a pressão parcial desse mesmo gás na natureza. A dissolução do gás carbônico na água desencadeia os dois equilíbrios equacionados a seguir.

**CO**  
**+ H O**  
**H CO**  
**2(g)**  
**2 (l)** ⇌

**2 3(aq)**

**-**  
**+**

**-7**  
**H CO**  
**+ H O**

**HCO**

**+ H O**

**K = 4,0 x 10**  
**3 (aq)**  
**2 3(aq)**  
**2 (l)**  
**3 (aq)**

{{img:1}}

Considerando apenas a dissolução do gás carbônico na água mineral e os dados apresentados, assinale a alternativa **CORRETA**.
  (A) O pH da água mineral tem a mesma ordem de grandeza, seja ela natural ou gaseificada.
  (B) O pH da água mineral que tem concentração molar de H<sub>2</sub>CO<sub>3</sub> igual a 2,5 x 10<sup>–</sup><sup>6</sup> M é igual a 6.
  (C) O pH da água mineral gaseificada é pelo menos duas unidades maior que o pH da água mineral natural.
  (D) As duas formas de água mineral apresentadas são alcalinas por causa da dissolução do gás carbônico.
  (E) A água mineral gaseificada com concentração molar de H<sub>2</sub>CO<sub>3</sub> igual a 2,5 x 10<sup>–</sup><sup>3</sup> M é alcalina com pH igual a 9.
```

## P9926-Q001
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q001.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Leia o texto a seguir.

**Jogos do Brasil criam feriadão de 5 dias em cidade da Paraíba**

Aniversário da emancipação de Sapé coincidiu com as partidas da seleção brasileira na Copa do Catar. A "folga" estendida uniu o feriado de aniversário da cidade, com jogos da Seleção Brasileira na Copa do Mundo do Catar e o fim de semana.

A cidade de Sapé fica a 40 km de João Pessoa, conforme representado no mapa a seguir, elaborado pelo portal G1.

{{img:1}}

{{fonte:1}}

{{img:2}}

Se, no mapa, a distância entre Sapé e João Pessoa for representada por um segmento medindo , então qual é a escala utilizada na construção desse mapa?
  (A) 1:40
  (B) 1:8
  (C) 1:50
  (D) 1:5000
  (E) 1:500000
```

## P9926-Q006
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q006.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; texto curto solto junto da imagem (“Considere”): pode ser rótulo da figura — conferir

```
{{img:2}}

Uma equipe de técnicos, após um estudo detalhado de um fenômeno periódico, construiu um

{{img:1}}

Interessados em conhecer o comportamento desse fenômeno no ponto de abscissa calculou corretamente a sua imagem

. Qual é, aproximadamente, o valor obtido?

{{img:3}}

{{img:4}}

Considere
  (A) 2,87
  (B) 2,75
  (C) 2,68
  (D) 2,55
  (E) 2,38
```

## P9926-Q010
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q010.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

Leia o texto a seguir.

**PE3D: mapeamento digital do território de Pernambuco é liberado ao público;**  
**saiba como acessar**

O Governo de Pernambuco liberou para acesso ao público o Pernambuco Tridimensional (PE3D), primeiro mapeamento digital feito em três dimensões de todo o território do Estado. Os mapas podem ser acessados no *site* do projeto. O grupo mapeou inteiramente o Estado, com ortofotos e perfilamento a laser, na escala 1:5.000 e, em 17 das cidades, na escala 1:1.000 — que tem maior precisão e menor margem de erro.

{{fonte:1}}

{{fonte:2}}

O trecho de uma estrada de Pernambuco foi mapeado utilizando, entre as duas escalas, a de maior precisão, que resultou no mapa em um segmento de

. Todavia, verificou-se que o uso da escala com maior precisão, nesse caso, foi um erro, substituindo-a logo em seguida pela outra opção.

Após a mudança de escala, a estrada passou a ter no mapa um comprimento de quantos centímetros?
  (A) 1,3
  (B) 1,6
  (C) 1,8
  (D) 2,1
  (E) 2,4
```

## P9926-Q011
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q011.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
A equipe responsável por uma corrida de rua definiu que os corredores percorrerão a via AB, no sentido de A para B, e concluirão o trajeto no ponto C. Para isso, devem decidir a melhor trajetória: seguir em frente até D e, em seguida, entrar na via DC ou seguir em frente apenas até B e entrar na via BC.

{{img:1}}

A fim de auxiliar na decisão, calcularam corretamente a razão entre as medidas dos segmentos BC e DC, com o intuito de determinar quantas vezes um percurso é maior do que o outro. Qual é o valor dessa razão?
  (A) {{img:2}}
  (B) {{img:4}}
  (C) 
  (D) {{img:5}}
  (E) {{img:3}}
```

## P9926-Q020
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q020.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; texto curto solto junto da imagem (“em que”): pode ser rótulo da figura — conferir

```
{{img:2}}

{{img:3}}

Em 1802, Joseph Gay-Lussac verificou que, se a temperatura fosse medida pela escala Kelvin, a pressão (P) e a temperatura (T) apresentariam variação proporcional. Da mesma forma, à temperatura constante, o volume (V) ocupado pelo gás é inversamente proporcional à pressão exercida. Relacionando essas três variáveis matematicamente, obtemos uma relação denominada equação geral dos gases:

{{img:1}}

em que

e indicam as condições iniciais de pressão, volume e temperatura do gás, e

indicam as condições de pressão, volume e temperatura do mesmo gás, após ser submetido a algum tipo de transformação.

{{fonte:1}}

Após ser submetido a um aumento de pressão, um gás passa a ter o dobro da pressão inicial enquanto a temperatura cai para um quarto da inicial.

{{img:4}}

{{img:5}}

O novo volume do gás é igual a quanto por cento do seu volume inicial ?
  (A) 50%
  (B) 42%
  (C) 30%
  (D) 12,5%
  (E) 10%
```

## P9930-Q002
- recorte: `_banco/pendentes/ssa_upe2/P9930-Q002.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Com o aumento do uso de aplicativos de navegação, muitas pessoas passaram a confiar totalmente nos cálculos de distância fornecidos por esses sistemas. Em uma caminhada ecológica, uma equipe de estudantes utilizou um aplicativo que mostrava as trilhas por meio de coordenadas em um sistema unidimensional, ou seja, uma reta real, onde cada ponto representa uma posição medida em quilômetros a partir do ponto de partida.

{{img:1}}

Durante o percurso, três pontos de parada foram definidos nas coordenadas -2, e 3 km. Para analisar o deslocamento entre os pontos, um estudante decidiu ordenar os pontos na reta real e calcular a distância total percorrida se o trajeto fosse feito do menor para o maior valor de coordenada.

{{img:2}}

Considerando que ≈ 1,41, qual a distância total percorrida, aproximadamente, em quilômetros, seguindo esse critério?
  (A) 4,82
  (B) 5,00
  (C) 5,12
  (D) 5,59
  (E) 6,00
```

## P9930-Q018
- recorte: `_banco/pendentes/ssa_upe2/P9930-Q018.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 8 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma empresa de tecnologia desenvolve algoritmos complexos para processamento de dados em nuvem. A eficiência (E) de um novo algoritmo e o tempo de resposta (T) de outro algoritmo são modelados por expressões algébricas que dependem da quantidade de dados processados (x) e da complexidade da tarefa (y).

As expressões para a eficiência e o tempo de resposta são dadas, respectivamente, por:

{{img:1}}

Para otimizar o desempenho geral do sistema, os engenheiros precisam calcular um Índice de Produtividade Combinada (IPC), que é definido pela seguinte relação:

{{img:2}}

Para a Eficiência, o Tempo de Resposta e para o Índice de Produtividade, temos que *m* e *n* são números reais e

{{img:3}}

Considerando que x e y são números reais positivos, qual é a expressão simplificada que corresponde ao Índice de Produtividade Combinada (IPC)?
  (A) {{img:4}}
  (B) {{img:5}}
  (C) {{img:6}}
  (D) {{img:7}}
  (E) {{img:8}}
```

## P9938-Q004
- recorte: `_banco/pendentes/ssa_upe2/P9938-Q004.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Se dois dados idênticos e não viciados forem lançados, qual é a probabilidade de a soma dos pontos obtidos ser igual a um número primo?
  (A) {{img:1}}
  (B) {{img:2}}

{{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P9938-Q008
- recorte: `_banco/pendentes/ssa_upe2/P9938-Q008.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Qual é a medida, aproximada, das ***diagonais*** do quadrilátero OPRQ?

{{img:1}}

Adote = 2,24.
  (A) 5,9
  (B) 6,0
  (C) 6,7
  (D) 7,0
  (E) 7,7
```

## P9938-Q020
- recorte: `_banco/pendentes/ssa_upe2/P9938-Q020.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

Um teodolito é um instrumento ótico usado para medir ângulos horizontais e verticais com alta precisão, fundamental em trabalhos como levantamentos topográficos, construção civil e navegação. Ele permite calcular distâncias inacessíveis e determinar diferenças de nível entre pontos. Um topógrafo coloca seu teodolito à margem de um rio, onde observa uma torre sob um ângulo de 60º. Recuando 30 metros da posição em que está, ele vê a mesma torre sob um ângulo de 30º.

Sabendo que a luneta do teodolito está a 1,80 metros do solo, qual é aproximadamente a altura em metros do poste? Use = 1,73.
  (A) 15
  (B) 18,75
  (C) 20
  (D) 22,25
  (E) 27,75
```

## P9942-Q007
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q007.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “3” e “m” na linha “a) 3 m” — transcrever lendo a imagem; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 4 alternativas encontradas (esperado 5)

```
Durante um teste, um robô parte de um ponto inicial A e executa a seguinte sequência de comandos:

1º comando: Avançar 8 metros em linha reta.  
2º comando: Parar.  
3º comando: Girar 120° para a direita.  
4º comando: Avançar 5 metros em linha reta até o ponto B.

5º comando: Desligar.

Qual deve ser a medida do comprimento do deslocamento necessário para que o robô retorne do ponto B diretamente para o ponto A em linha reta?

\(\frac{1}{2}\)

{{img:1}}

Para esse problema, use: sen (60°) = ↔<sub>2</sub><sup>\(\widehat{3}\)</sup>, cos (60°) = , tg (60°) = .
  (A) 3 m
  (B) 7 m
  (C) 11 m
  (D) 13

{{img:2}}
```

## P9942-Q009
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q009.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

{{img:2}}

{{img:3}}

{{img:4}}

{{img:5}}

Uma empresa utiliza um triângulo isósceles, preenchido por uma arte gráfica, como logomarca. No projeto original, a área da figura ocupa 40 cm², e os dois lados congruentes do triângulo medem 10 cm.

Para estampar essa logomarca em *ecobags* encomendadas, a arte foi ampliada conforme o ilustrado na imagem ao lado, em que se representam a nova logomarca (ABC) e a original (ADE) compartilhando o mesmo ângulo no vértice A. Sabe-se, ainda, que m =m( )+5cm e m =m( )+5cm.

Qual é, então, a medida da área do triângulo ABC, no projeto da logomarca ampliada?
  (A) 45 cm²
  (B) 60 cm²
  (C) 75 cm²
  (D) 90 cm²
  (E) 100 cm²
```

## P9942-Q020
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q020.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma rede de internet está testando uma nova antena de transmissão capaz de distribuir o sinal em um raio de 10 km. A empresa que representa essa rede de internet mapeou a cidade utilizando o plano cartesiano ortogonal e considerando a sua localização na origem, ou seja, em .

{{img:1}}

Os técnicos da empresa se deslocaram 5 km para o norte e, em seguida, 4 km para o oeste, fixando-se nas coordenadas

. Nesse ponto, instalaram a nova antena de transmissão.

{{img:2}}

Qual equação da circunferência indica o limite máximo do alcance do sinal dessa antena?
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P9942-Q030
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q030.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Leia o texto a seguir.

{{img:1}}

“Muitos de nós mais ao sul do país temos no imaginário coletivo a aatinga como uma área pobre, de solos rachados e cactos, onde a vida quase não é possível”, diz Hugo Fernandes, professor da Universidade Federal do Ceará (UFC).

{{fonte:1}}

A Caatinga é o único bioma exclusivamente brasileiro, cobrindo 10% do todo território. A vegetação apresenta adaptações marcadas pela aridez, como a perda de folhas na estação seca (caducifólia) e estruturas para armazenamento de água e redução de transpiração (xerófita). Ao contrário do que se pensou por muito tempo, abriga uma grande biodiversidade e um alto índice de endemismo. Apesar de sua importância ecológica, o bioma vem enfrentando severa degradação devido às atividades humanas, como a exploração desenfreada de madeira (para lenha) e a degradação dos solos pelas atividades agropecuárias. Diante desse cenário, estratégias eficazes de conservação são urgentes.

Qual alternativa apresenta uma característica ecológica da Caatinga e uma medida alinhada com a conservação de sua biodiversidade?
  (A) A homogeneidade climática da Caatinga dispensa a criação de corredores ecológicos, sendo o foco da conservação a reintrodução de espécies exóticas para aumentar a produtividade primária.
  (B) As plantas da Caatinga dependem da manutenção da cobertura vegetal nativa para a proteção do solo contra a erosão, tornando a criação de Unidades de Conservação de Proteção Integral uma estratégia fundamental para resguardar refúgios ecológicos.
  (C) Devido à alta resiliência do bioma às queimadas antrópicas, as práticas tradicionais de monocultura intensiva de cana-de-açúcar são recomendadas para enriquecer os solos semiáridos e reter umidade.
  (D) A desertificação observada em algumas áreas da Caatinga decorre exclusivamente da escassez natural de chuvas, sem relação com práticas humanas de uso do solo, não havendo necessidade de proteção.
  (E) O extrativismo mineral nos leitos dos rios atua como um fator positivo no bioma, pois expõe o lençol freático e facilita o acesso da fauna endêmica à água durante os longos períodos de estiagem.
```

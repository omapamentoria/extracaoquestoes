# Mutirão ssa_upe — fórmula (22 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P4012-Q020-ING
- recorte: `_banco/pendentes/ssa_upe/P4012-Q020-ING.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
,</u> guiding visitors past beautiful parks, regal estates, lively districts, hidden cafes, and some of the most cramped bridge underpasses you’ve ever pedaled beneath.

4 Hey, this is 1820’s London we’re talking about, here. You’ll have to forgive them for not putting the newly invented bicycle front and center in their construction plans. Though it’s not uncommon for residents to use the canal as a direct, traffic-free means of transportation from Point A to Point B, if you’re a first timer you’ll probably want to take your time to explore some of the unique stops along the way.

5 Take Granary Square, for example. This trendy addition to King’s Cross is marked by its telltale tiered green steps that descend down to the canal, but just above you’ll find terraced restaurants, cafes, and a series of choreographed fountains you can control from an app on your smartphone. On warm summer afternoons and evenings, consider this plaza a must see.

[…]  
6 In all, though there are no dedicated bike lanes and you’ll more than likely have to contend with a few crowded stretches, the Regent’s Canal is undeniably one of the highlights of the London cycling scene. Check out Spinlister’s detailed bike map to get oriented, then give yourself a day to come experience this hidden gem for yourself.

By John Wachunas@Spinlister

{{fonte:1}}

{{img:3}}

In the excerpt: “*On warm summer afternoons and evenings, consider this* <u>*plaza*</u> *a must see*

paragraph), the underlined word refers to
  (A) the Regent’s Canal.
  (B) the Paddington subway station.
  (C) Little Venice.
  (D) Granary Square.
  (E) King’s Cross railway station.
```

## P4013-Q008
- recorte: `_banco/pendentes/ssa_upe/P4013-Q008.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
A função a seguir, que está definida por mais de uma sentença, é conhecida como função de Dirichlet (1805 – 1859):

*“Uma função f(x) é tal que: f(x) = 0, se x é racional e f(x) = 1, se x é irracional”*

Pela definição dada, que expressa a correspondência entre duas variáveis e utiliza a teoria de conjuntos para expressar tal correspondência, vê-se que, dependendo da natureza do número real (racional ou irracional), a sua imagem poderá ser igual a 1 ou igual a 0.

Considerando a função de Dirichlet, qual é o valor da expressão?

{{img:1}}

*4 × f( + 3 × f(2) + 6 × f(1/2) + 10 × f(π)?*
  (A) 16
  (B) 15
  (C) 14
  (D) 10
  (E) 8
```

## P4013-Q013
- recorte: `_banco/pendentes/ssa_upe/P4013-Q013.png`
- motivos: imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Na reta real representada a seguir, as divisões são em partes iguais. Os pontos **A** e **B** têm abscissas, respectivamente, iguais a 0 e 2*n*, sendo *n* um número real.

{{img:1}}

Nessas condições, qual é a abscissa do ponto Q indicado pela seta?
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P4014-Q004
- recorte: `_banco/pendentes/ssa_upe/P4014-Q004.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

{{img:2}}

A transmissão de calor por condução entre dois pontos separados por um determinado meio é regida pela Lei de Fourier. Consideremos uma barra metálica de comprimento L, seção transversal A. O fluxo de calor ao longo da barra é dado pela fórmula  
na qual K é uma constante positiva, e a variação de temperatura entre as extremidades da barra.

{{img:3}}

{{fonte:1}}

{{img:4}}

Se a seção transversal da barra metálica é um círculo, é **CORRETO** afirmar que, ao triplicar o seu raio, sem modificar nenhuma das outras variáveis nem o material da barra, o fluxo de calor será multiplicado por quanto?

```

## P4014-Q006
- recorte: `_banco/pendentes/ssa_upe/P4014-Q006.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Toras de madeira são pedaços de madeira bruta com mais de 2,50 metros de comprimento, conforme ilustrado na imagem a seguir. Elas são importantes para os setores de decoração e de fabricação de móveis e casas, pois podem ser utilizadas de diversas formas, graças à sua aparência natural e rústica.

{{img:1}}

Um marceneiro está montando portas de um armário escolar a partir de toras de madeira com secção circular de comprimento igual a 62,8 centímetros. Qual é, aproximadamente, a medida da maior secção quadrada que o marceneiro pode obter dessas toras?

{{img:2}}

Adote π = 3,14 e = 1,4.
  (A) 14 cm
  (B) 13 cm
  (C) 12 cm
  (D) 11 cm
  (E) 10 cm
```

## P4014-Q010
- recorte: `_banco/pendentes/ssa_upe/P4014-Q010.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Saturno tem uma lua gelada relativamente pequena (com um raio de 504 km), chamada Enceladus, que tem um oceano interno graças ao aquecimento das marés resultante da interação com a lua maior, chamada Dione.

{{fonte:1}}

Um cientista, a fim de obter uma estimativa para o volume da Enceladus, considerou seu raio igual a 500 km e

{{img:1}}

Qual é o volume encontrado por ele em Km<sup>3</sup>?
  (A) 5,4 x 10<sup>8</sup>
  (B) 5,0 x 10<sup>8</sup>
  (C) 5,4 x 10<sup>6</sup>
  (D) 5,0 x 10<sup>6</sup>
  (E) 5,4 x 10<sup>-4</sup>
```

## P4014-Q013
- recorte: `_banco/pendentes/ssa_upe/P4014-Q013.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Na introdução do estudo dos logaritmos, os autores de livros didáticos do Ensino Médio costumam, de início, apresentar a seguinte definição:

*“Sendo a e b números reais, com b > 0 e 0 < a ≠ 1, o logaritmo de b na base a é definido assim*

{{img:1}}

E, durante o estudo desse importante conceito matemático, oficializam que, quando a base de um logaritmo for 10, não é necessário escrever a base.

{{img:2}}

Agora, ciente da definição de logaritmo e desse detalhe da base 10, assinale a alternativa que corresponde ao resultado da seguinte potência:
  (A) 16
  (B) 32
  (C) 160
  (D) 256
  (E) 260
```

## P4073-Q016
- recorte: `_banco/pendentes/ssa_upe/P4073-Q016.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Larissa construiu um cubo e, em cada face, colou uma figura diferente. Observe o cubo de Larissa em três posições diferentes.

{{img:1}}

{{img:2}}

Nesse cubo, qual figura aparece na face oposta àquela em que aparece a figura ?
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P4083-Q015
- recorte: `_banco/pendentes/ssa_upe/P4083-Q015.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
No triângulo retângulo ABC representado a seguir, o lado AB mede 5 cm a mais que o lado AC. Sendo

{{img:1}}

{{img:2}}

, quais são as medidas do perímetro e da área desse triângulo, respectivamente?
  (A) 65 cm e 155 cm<sup>2</sup>
  (B) 60 cm e 150 cm<sup>2</sup>
  (C) 55 cm e 145 cm<sup>2</sup>
  (D) 60 cm e 140 cm<sup>2</sup>
  (E) 65 cm e 145 cm<sup>2</sup>
```

## P4091-Q021
- recorte: `_banco/pendentes/ssa_upe/P4091-Q021.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; 2 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

Um engenheiro cartográfico fixa seu teodolito no solo e, por meio dele, observa o topo de uma árvore sob um ângulo de 60<sup>0</sup>. Após certo tempo, ele recua 30 metros e vê o topo dessa mesma árvore sob um ângulo de 30<sup>0</sup>. Se a luneta desse teodolito está a 1,80 metros do solo, qual é aproximadamente a altura da árvore observada pelo engenheiro? Use = 1,73
  (A) 24 m
  (B) 26 m c) 29 m d) 32 m e) 35 m
```

## P4143-Q019
- recorte: `_banco/pendentes/ssa_upe/P4143-Q019.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Numa aula de matemática, o professor pediu que seus alunos construíssem argumentos, envolvendo conhecimentos sobre probabilidade, a partir do seguinte enunciado: ―Um saco contém fichas idênticas, mas com cores diferentes, sendo 2 vermelhas, 4 verdes, 6 amarelas e 3 pretas‖. Foram apresentados três argumentos, presentes nas afirmativas a seguir:

I. Mariana falou que, se uma ficha fosse retirada ao acaso, a probabilidade de ela ser preta seria

de .

II. Antônia afirmou que, se forem retiradas duas fichas do saco ao acaso, a probabilidade de elas

serem vermelhas ou verdes seria de .

III.

{{img:1}}

Bruna disse: Caso sejam retiradas 3 fichas ao acaso, uma a uma, sem reposição, a

probabilidade de sair uma amarela, uma verde e uma vermelha, nessa ordem, será de

{{img:2}}

Analisando as afirmativas das três alunas, é **CORRETO** afirmar que
  (A) apenas I é verdadeira.
  (B) apenas I e II são verdadeiras.
  (C) apenas II e III são verdadeiras.
  (D) I, II e III são verdadeiras.
  (E) I, II e III são falsas.
```

## P4144-Q030
- recorte: `_banco/pendentes/ssa_upe/P4144-Q030.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “e” e “onas” na linha “brasileira. randes bordéis e onas de meretrício foram construídos e fr” — trans; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “pens” e “es” na linha “várias classes sociais. Os lugares de prostitui o, tais como cabarés, ” — tran; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “gigol” e “s,” na linha “série de personagens artistas, músicos, coristas, dan arinas, boêmios,” — tra; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “gar” e “ons,” na linha “diversas nacionalidades, clientes, choferes, gar ons, arrumadeiras, co” — tra; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

{{img:2}}

{{img:3}}

{{img:4}}

No final do século  
e início do século , a prostitui o ganhou espa o na sociedade brasileira. randes bordéis e onas de meretrício foram construídos e frequentados por homens de várias classes sociais. Os lugares de prostitui o, tais como cabarés, cafés-encontros, pens es chiques, teatros e restaurantes, estabeleceram uma grande rede de sociabilidade, mantida por uma série de personagens artistas, músicos, coristas, dan arinas, boêmios, gigol s, prostitutas de diversas nacionalidades, clientes, choferes, gar ons, arrumadeiras, co inheiras, manicures, costureiras, porteiros e meninos de recados.

{{fonte:1}}

O texto apresenta o bordel como meio de entretenimento para a população brasileira do século XIX, que possuía como uma de suas principais características sociais
  (A) a vasta limitação à liberdade sexual imposta pelo padrão conservador.
  (B) a ampla diversidade de gênero e liberdade sexual.
  (C) a legalização da diversidade de gênero por intermédio da constituição.
  (D) o aumento da repressão policial às prostitutas consideradas subversivas.
  (E) o desenvolvimento da prostituição masculina, mais aceita pela sociedade.
```

## P4147-Q023
- recorte: `_banco/pendentes/ssa_upe/P4147-Q023.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; semelhança 0.814 com a questão 9340 do banco

```
**FÍSICA**

***Nas questões com respostas numéricas, considere*** **a temperatura de fusão do chumbo como TFC = 327 °C, o calor específico do chumbo como c<sub>C</sub> = 0,03 cal/g°C, o calor latente de fusão do chumbo como LFC = 6,0 cal/g, o coeficiente de expansão térmica do latão igual a 20 x 10<sup>-6</sup> °C<sup>-1</sup>, 1**

***1/2***  
**cal = 4,2 J e** ***utilize (3) = 1,7.***

{{img:1}}

{{img:2}}

Um gás ideal está confinado dentro de um cilindro de comprimento H e área de seção transversal A. Dentro do cilindro, n moles do gás são mantidos a uma temperatura constante T. A base do cilindro é condutora e possui comprimento H, com condutividade térmica k. A outra extremidade do cilindro está conectada a um reservatório térmico mantido a uma temperatura T<sub>0</sub> T. O pistão, de massa desprezível, é movido de forma que o fluxo de calor na barra é constante. Considere a constante universal dos gases perfeitos igual a R. Então, o módulo da velocidade do pistão após ele ter percorrido uma distância igual a H/2 é
  (A) kA (1 – T<sub>0</sub>/T)/nR
  (B) kA (1 – T<sub>0</sub>/T)/2nR
  (C) kA (1 – T<sub>0</sub>/T)/4nR
  (D) 2kA (T<sub>0</sub>/T – 1)/nR
  (E) 4kA (T<sub>0</sub>/T – 1)/nR
```

## P4151-Q017
- recorte: `_banco/pendentes/ssa_upe/P4151-Q017.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Nos jogos internos da Escola do Futuro, a comissão de avaliação das competições de ginástica será formada por três professores, dentre os seis que compõem a equipe de educadores físicos da escola: Rui, Ana, Bete, Carol, Paulo e Tito. Sabendo-se que Tito não pertence à comissão, qual a probabilidade de Bete pertencer a ela?
  (A) 
  (B) 
  (C) 
  (D) {{img:1}}
  (E) {{img:2}}
```

## P4216-Q013
- recorte: `_banco/pendentes/ssa_upe/P4216-Q013.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; 2 alternativas encontradas (esperado 5); alternativa vazia; alternativas fora do padrão A–E

```
Um ciclista estabeleceu a meta de percorrer a distância entre duas cidades durante três dias. No primeiro dia, percorreu um terço da distância. No dia seguinte, mais um terço do que faltava. Que fração da distância ele necessita percorrer no terceiro dia para atingir sua meta?

2  
c)
  (A) 
  (B) d) e)

{{img:1}}
```

## P4216-Q014
- recorte: `_banco/pendentes/ssa_upe/P4216-Q014.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; 1 alternativas encontradas (esperado 5); texto curto solto junto da imagem (“b)”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
Nos jogos internos de uma escola, 8 estudantes foram classificados para a final da corrida dos 100 metros livres: 6 do Ensino Médio (3 estudantes do 1º ano; 1 estudante do 2º ano; 2 estudantes do 3º ano) e 2 do Ensino Fundamental (1 estudante do 9º ano; 1 estudante do 8º ano). Considerando que todos são ótimos atletas e que possuem iguais condições de ganhar uma medalha entre os três primeiros colocados, qual é a probabilidade de que pelo menos um dos estudantes do 3º ano esteja entre os três melhores atletas no final da corrida?

{{img:1}}

b)
  (A) e)

c) d)

{{img:2}}

{{img:3}}
```

## P4216-Q017
- recorte: `_banco/pendentes/ssa_upe/P4216-Q017.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; há alternativas com texto idêntico — conferir

```
{{img:1}}

{{img:2}}

{{img:3}}

Qual é o valor da expressão √<sub>(</sub>
  (A) 0
  (B) 4
  (C) 2
  (D) 4
  (E) 2 + 2
```

## P4221-Q019
- recorte: `_banco/pendentes/ssa_upe/P4221-Q019.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 3 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Ninguém sabe ao certo quando o dominó foi inventado e começou a ser jogado**.** Esse jogo é composto de peças retangulares formadas pela junção de dois quadrados. Em cada quadrado, existe a indicação de um número, representado por uma certa quantidade de bolinhas, que variam de nenhuma a seis. O número total de combinações possíveis no dominó é de 28 peças, conforme apresentado na figura ao lado.

Retirando-se uma peça qualquer do jogo de dominó, qual a probabilidade de, ao menos, um dos dois números da face da referida peça ser ímpar?
  (A) {{img:1}}
  (B) d) e)

{{img:2}}
  (C) {{img:3}}

{{img:4}}

{{img:5}}
```

## P4221-Q023
- recorte: `_banco/pendentes/ssa_upe/P4221-Q023.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 3 alternativas encontradas (esperado 5); texto curto solto junto da imagem (“e)”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
Se considerarmos um quadrado de lados de medida “a”, qual será a área de um triângulo equilátero formado com lados cujas medidas são do mesmo valor da diagonal desse quadrado?

d) a2 \(\widehat{√}\)

{{img:1}}

e)
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
```

## P4231-Q016
- recorte: `_banco/pendentes/ssa_upe/P4231-Q016.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “(” e “)” na linha “( )” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “)” e “.” na linha “e ( ) ( ) . Qual é o menor valor de k para o qual a função é não-” — transcrever l; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; palavra dividida no fim da linha com hífen incerto — conferir; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:2}}

{{img:3}}

{{img:4}}

Sendo *k* um número real, as funções quadráticas e são definidas, respectivamente, por

{{img:1}}

( )  
e ( ) ( ) . Qual é o menor valor de *k* para o qual a função é não-negativa em todo o seu domínio?
  (A) – 3
  (B) 1/4
  (C) – 1/4
  (D) 0
  (E) – 12
```

## P4231-Q020
- recorte: `_banco/pendentes/ssa_upe/P4231-Q020.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Durante a manutenção do site de uma loja de eletrodomésticos, os preços de todos os produtos receberam, indevidamente, um aumento de ***a*****%**. Após ser informado do problema, o gerente programou o sistema para que os preços dos produtos, após sofrerem um desconto de ***d*****%**, retornem aos seus valores originais. Qual é a expressão que representa o valor ***d*** em função de ***a***?
  (A) 
  (B) {{img:1}}
  (C) {{img:2}}
  (D) {{img:3}}
  (E) {{img:4}}
```

## P9671-Q017
- recorte: `_banco/pendentes/ssa_upe/P9671-Q017.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); texto curto solto junto da imagem (“e)”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
A figura a seguir traz a representação gráfica de cinco retângulos e de parte da parábola y = 0,2x + k, na qual k é um número real.

{{img:1}}

Se a soma das medidas das áreas dos retângulos é igual a 14, então qual o valor de k?

a)

b) c)

d)

{{img:2}}

{{img:3}}

{{img:4}}

e)

```

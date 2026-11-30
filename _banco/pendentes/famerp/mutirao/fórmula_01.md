# Mutirão famerp — fórmula (30 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7801-Q005
- recorte: `_banco/pendentes/famerp/P7801-Q005.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A figura representa uma pirâmide com base quadrada ABCD

{{img:1}}

Se o volume dessa pirâmide é igual a 54 cm<sup>3</sup>, x é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7801-Q007
- recorte: `_banco/pendentes/famerp/P7801-Q007.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma fábrica de móveis vende mesas de madeira em dois tamanhos (médio e grande), e de quatro tipos diferentes de madeira (mogno, pinus, cedro e grápia). As matrizes a seguir indicam preços unitários de venda (em reais) de cada modelo de mesa nessa fábrica nos meses de julho (matriz X) e agosto (matriz Y) de 2014.

{{img:1}}

No mês de setembro desse mesmo ano, a fábrica entrou em liquidação e deu desconto de 5% sobre o preço de agosto de todos os modelos de mesa. Admitindo-se que um lojista tenha comprado uma mesa de cada modelo nos meses de julho e agosto, e duas mesas de cada modelo no mês de setembro, uma matriz que representa o total de gastos desse lojista nesses três meses, por modelo de mesa adquirida da fábrica, pode ser obtida por meio da operação matricial
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7801-Q038
- recorte: `_banco/pendentes/famerp/P7801-Q038.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; tabela transcrita automaticamente — conferir

```
{{img:1}}

Uma carga puntiforme Q<sub>1</sub>, positiva, encontra-se fixa no plano cartesiano indicado na figura. Ela gera um campo elétrico ao seu redor, representado pelos vetores e , nos pontos F e G, respectivamente.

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
|  |  |  |  |  |  |  |  |  |

Uma segunda carga puntiforme Q<sub>2</sub>, também positiva, com Q<sub>1</sub> = Q<sub>2</sub>, deve ser fixa no mesmo plano, de maneira que o campo elétrico resultante no ponto P, devido às presenças de Q<sub>1</sub> e Q<sub>2</sub>, seja nulo. Para que se consiga esse efeito, a carga Q<sub>2</sub> deve ser fixa no ponto
  (A) 3.
  (B) 4.
  (C) 5.
  (D) 2.
  (E) 1.
```

## P7801-Q060
- recorte: `_banco/pendentes/famerp/P7801-Q060.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; há texto depois das alternativas (“A primeira manifestação surrealista aconteceu em 1”): conferir se é desta questão

```
Considere o equilíbrio químico representado por

{{img:1}}

C (*s*) + CO<sub>2</sub> (*g*) 2CO (*g*) ; ∆H = + 88 kJ / mol de CO (*g*) O rendimento em CO (*g*) desse equilíbrio aumenta com o aumento da

, com a diminuição da

e não se altera pela adição de

.

{{fonte:1}}

As lacunas do texto são, correta e respectivamente, preenchidas por:
  (A) temperatura – pressão – catalisador.
  (B) temperatura – pressão – CO<sub>2</sub> (*g*).
  (C) pressão – temperatura – catalisador.
  (D) pressão – temperatura – CO<sub>2</sub> (*g*).
  (E) pressão – temperatura – C (*s*). Leia o texto de Marilda Rebouças para responder às questões **61** e **62**.
```

## P7805-Q003
- recorte: `_banco/pendentes/famerp/P7805-Q003.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

De acordo com a Organização Mundial da Saúde, a população adulta deveria consumir, no máximo, até 2 gramas de sódio por dia, o que equivale, para cada indivíduo adulto, a uma colher de chá rasa de sal de cozinha refinado por dia.

{{fonte:1}}

Considerando-se que a população adulta brasileira consuma, em média, uma colher de sopa rasa de sal de cozinha refinado por dia, o que equivale a de uma colher de chá rasa

por indivíduo, é correto afirmar que a estimativa do consumo médio diário de sódio da população adulta brasileira, em gramas, é igual a
  (A) 4,8.
  (B) 3,6.
  (C) 2,4.
  (D) 1,2.
  (E) 0,8.
```

## P7805-Q005
- recorte: `_banco/pendentes/famerp/P7805-Q005.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “=” e “,” na linha “que sen α = , a área da região colorida na figura é” — transcrever lendo a imagem; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
{{img:2}}

Em uma circunferência trigonométrica de centro C e origem dos arcos em O, foram marcados os pontos P e Q, sendo que

{{img:1}}

Sabendo-se que Q’ é a projeção ortogonal de Q sobre o eixo

y, que λ é uma semicircunferência de diâmetro que sen α = , a área da região colorida na figura é
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) 
```

## P7805-Q006
- recorte: `_banco/pendentes/famerp/P7805-Q006.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:2}}

O banco de sangue de um hospital possui 100 bolsas de sangue, cada uma obtida de um doador diferente. As bolsas estão distribuídas por grupo sanguíneo, conforme mostra a tabela.

{{img:1}}

Dois dos 100 doadores das bolsas indicadas na tabela pretendem voltar ao hospital para fazer nova doação de uma bolsa de sangue cada um. Considerando que os dados da tabela não tenham se alterado até que essas duas pessoas voltem a fazer sua doação, a probabilidade de que a proporção de bolsas do grupo sanguíneo AB, desse hospital, passe

a ser igual a do total de bolsas após essas duas novas doações é de
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P7805-Q007
- recorte: `_banco/pendentes/famerp/P7805-Q007.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A figura mostra os gráficos de duas funções polinomiais do 1<u><sup>o</sup></u> grau, f e g, num mesmo sistema cartesiano ortogonal, sendo que o gráfico de f passa pela origem.

{{img:1}}

Sabendo-se que f(5) = g(5) e g(f(0)) = 14, é correto afirmar que g(6) é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7805-Q010
- recorte: `_banco/pendentes/famerp/P7805-Q010.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Em 1996, 25% da energia produzida por um país era obtida de usinas hidrelétricas. Em 2016, essa produção passou a ser de 40%. Admitindo-se que de 25%, em 1996, para 40%, em 2016, o crescimento anual da porcentagem foi geométrico, é correto afirmar que o fator constante de crescimento anual foi igual a
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7805-Q034
- recorte: `_banco/pendentes/famerp/P7805-Q034.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Durante uma partida de sinuca, um jogador, impossibilitado de atingir diretamente a bola vermelha com a bola branca, decide utilizar a tabela da mesa. Ele dá uma tacada na bola branca, que, seguindo a trajetória tracejada indicada na figura, com velocidade escalar constante de módulo v, acerta a bola vermelha.

{{img:1}}

Sendo m a massa da bola branca, o módulo da variação da quantidade de movimento sofrida por essa bola na colisão contra a tabela da mesa foi igual a
  (A) {{img:2}}
  (B) 
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7805-Q038
- recorte: `_banco/pendentes/famerp/P7805-Q038.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Quatro cargas elétricas puntiformes, Q<sub>1</sub>, Q<sub>2</sub>, Q<sub>3</sub> e Q<sub>4</sub>, estão fixas nos vértices de um quadrado, de modo que |Q<sub>1</sub>| = |Q<sub>2</sub>| = |Q<sub>3</sub>| = |Q<sub>4</sub>|. As posições das cargas e seus respectivos sinais estão indicados na figura.

{{img:1}}

Se E for o módulo do campo elétrico no ponto P, centro do quadrado, devido à carga Q<sub>1</sub>, o campo elétrico resultante no ponto P, devido à presença das quatro cargas, terá módulo
  (A) 
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7810-Q064
- recorte: `_banco/pendentes/famerp/P7810-Q064.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um satélite de massa m foi colocado em órbita ao redor da Terra a uma altitude h em relação à superfície do planeta, com velocidade angular ω.

{{img:1}}

{{fonte:1}}

Para que um satélite de massa 2·m possa ser colocado em órbita ao redor da Terra, na mesma altitude h, sua velocidade angular deve ser
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7810-Q072
- recorte: `_banco/pendentes/famerp/P7810-Q072.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A figura indica um prisma reto triangular e uma pirâmide regular de base quadrada. A altura desses sólidos, em relação ao plano em que ambos estão apoiados, é igual a 4 cm, como indicam as figuras.

{{img:1}}

Se os sólidos possuírem o mesmo volume, a aresta da base da pirâmide, em centímetros, será igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7810-Q075
- recorte: `_banco/pendentes/famerp/P7810-Q075.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
As figuras indicam uma sequência de empilhamentos de cubos de 1 cm<sup>3</sup>. Da primeira pilha em diante, os volumes das pilhas, em cm<sup>3</sup>, são iguais a 1, 5, 14, 30, 55, e assim sucessivamente.

{{img:1}}

Sabe-se que a soma 1 + 2<sup>2</sup> + 3<sup>2</sup> + 4<sup>2</sup> + 5<sup>2</sup> + ... + x<sup>2</sup> é um polinômio do terceiro grau, dado por P(x) = mx<sup>3</sup> + nx<sup>2</sup> + px, com m, n e p racionais. Portanto, P(1) = 1, P(2) = 5, P(3) = 14, P(4) = 30 e assim por diante. Nas condições dadas, m é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7810-Q077
- recorte: `_banco/pendentes/famerp/P7810-Q077.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

Sabendo-se que uma das raízes da equação algébrica 2x<sup>3</sup> – 3x<sup>2</sup> – 72x – 35 = 0 é , a soma das outras duas

raízes é igual a
  (A) 3.
  (B) 1.
  (C) 2.
  (D) –2.
  (E) –3.
```

## P7810-Q079
- recorte: `_banco/pendentes/famerp/P7810-Q079.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, C, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:2}}

As tomografias computadorizadas envolvem sobreposição de imagens e, em algumas situações, é necessário conhecer a área da região de intersecção das imagens sobrepostas. Na figura, um triângulo equilátero ABC se sobrepõe a um círculo de centro N e raio NB = NC = NM, com M e N sendo

{{img:1}}

Sendo a área de triângulo equilátero de lado l igual a e a área de círculo de raio r igual a πr<sup>2</sup>, se o lado do triângulo ABC medir 4 cm, então, a área de intersecção entre o triângulo e o círculo, em cm<sup>2</sup>, será igual a
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P7810-Q080
- recorte: `_banco/pendentes/famerp/P7810-Q080.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Observe os gráficos das funções reais f e g, definidas por f(x) = 2<sup>sen</sup> <sup>x</sup> e g(x) = 4<sup>cos</sup> <sup>x</sup>.

{{img:1}}

Considere P(x<sub>p</sub>, y<sub>p</sub>) um ponto comum aos gráficos das funções f e g tal que x<sub>p</sub>, em radianos, é um ângulo do primeiro quadrante. Nessas condições, cos x<sub>p</sub> é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7815-Q070
- recorte: `_banco/pendentes/famerp/P7815-Q070.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Três ímãs idênticos, em forma de barra, estão dispostos com uma de suas extremidades equidistantes de um ponto P, como mostra a figura.

{{img:1}}

O campo de indução magnética resultante da ação dos três ímãs no ponto P é representado pelo vetor
  (A) {{img:2}}
  (B) {{img:3}}
  (C) 
  (D) 
  (E) {{img:4}}
```

## P7815-Q073
- recorte: `_banco/pendentes/famerp/P7815-Q073.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Considere os pontos da malha quadriculada da figura.

{{img:1}}

Se a soma das áreas dos polígonos indicados em vermelho é igual a 16 cm<sup>2</sup>, então a medida do segmento de reta indicado em verde é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7815-Q074
- recorte: `_banco/pendentes/famerp/P7815-Q074.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

O gráfico de uma função polinomial do 1<u><sup>o</sup></u> grau f: → , dada por f(x) = ax + b, é uma reta de coeficiente angular positivo. Sabe-se ainda que f(f(x)) = 25x + 9. Assim, a intersecção do gráfico de f com o eixo y se dá em um ponto de ordenada
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7815-Q078
- recorte: `_banco/pendentes/famerp/P7815-Q078.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “em” e “,” na linha “em , cujas leis são, respectivamente, f(x) = 4log x” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

A figura indica os gráficos das funções f e g, definidas de

em , cujas leis são, respectivamente, f(x) = 4log x e g(x) = 3log x.

{{img:2}}

O valor de m, indicado na figura, é igual a
  (A) log 7
  (B) 2<sup>0,75</sup>
  (C) 2<sup>0,25</sup>
  (D) log 12
  (E) 2<sup>1,25</sup>
```

## P7815-Q080
- recorte: `_banco/pendentes/famerp/P7815-Q080.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
{{img:2}}

{{img:1}}

codificada. A mensagem decodificada é a matriz quadrada

, tal que M<sup>–</sup><sup>1</sup> é a inversa da matriz M. Sendo

assim, o valor de x + y + z + w é
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) 
```

## P7821-Q057
- recorte: `_banco/pendentes/famerp/P7821-Q057.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

A decomposição térmica do carbonato de zinco (ZnCO<sub>3</sub>) em seus óxidos tem uma entalpia positiva de 71,5 kJ/mol de ZnCO<sub>3</sub>. A equação termoquímica que representa essa reação é
  (A) ZnCO<sub>3</sub> (*s*) ZnO (*s*) + CO (*g*) + O<sub>2</sub> (*g*) + 71,5 kJ
  (B) ZnCO<sub>3</sub> (*s*) + 71,5 kJ ZnO (*s*) + CO (*g*) + O<sub>2</sub> (*g*)

{{img:2}}
  (C) ZnCO<sub>3</sub> (*s*) + 71,5 kJ ZnO<sub>2</sub> (*s*) + CO (*g*)
  (D) ZnCO<sub>3</sub> (*s*) ZnO (*s*) + CO<sub>2</sub> (*g*) + 71,5 kJ
  (E) ZnCO<sub>3</sub> (*s*) + 71,5 kJ ZnO (*s*) + CO<sub>2</sub> (*g*)
```

## P7821-Q072
- recorte: `_banco/pendentes/famerp/P7821-Q072.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Dois cubos idênticos, de aresta igual a 1 dm, foram unidos com sobreposição perfeita de duas das suas faces. P é vértice de um dos cubos, Q é vértice do outro cubo e R é vértice compartilhado por ambos os cubos, conforme indica a figura.

{{img:1}}

A área do triângulo de vértices P, Q e R é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7821-Q074
- recorte: `_banco/pendentes/famerp/P7821-Q074.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Em um plano cartesiano, dois vértices de um triângulo equilátero estão sobre a reta de equação y = 2x – 2. O terceiro vértice desse triângulo está sobre a reta de equação y = 2x + 2. A altura desse triângulo, na mesma unidade de medida dos eixos cartesianos ortogonais, é igual a
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7821-Q076
- recorte: `_banco/pendentes/famerp/P7821-Q076.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
{{img:1}}

Seja k um número real e

um sistema de equações nas incógnitas x e y. Os valores de k para que a solução gráfica desse sistema pertença ao interior do terceiro quadrante do plano cartesiano são dados pelo intervalo
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) 
```

## P7825-Q073
- recorte: `_banco/pendentes/famerp/P7825-Q073.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

A facilidade com que uma doença se espalha é medida usando o “número de reprodução”, R<sub>0</sub>, isto é, o número médio de pessoas que contraem a doença a partir de uma mesma pessoa infectada. O R<sub>0</sub> para a covid-19 é estimado entre 2 e 3. A gripe comum, em comparação, tem um R<sub>0</sub> de 1,3, enquanto o sarampo, que é muito mais contagioso, tem um R<sub>0</sub> de 18. O valor de R<sub>0</sub> permite calcular a porcentagem mínima de indivíduos imunizados (por terem contraído a doença ou estarem vacinados) necessária para proteger toda a população. Essa condição, conhecida como limiar de imunidade de rebanho, é calculada por ← .

{{fonte:1}}

Admita um país em que 88 milhões de seus 160 milhões de habitantes tenham que estar imunes ao vírus SARS-CoV-2 para que seja atingida a imunidade de rebanho em relação à covid-19. Nesse país, o número médio de pessoas que contraem covid-19 de uma mesma pessoa infectada ultrapassa 2 em
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7825-Q075
- recorte: `_banco/pendentes/famerp/P7825-Q075.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

Na figura, ABCD é um paralelogramo e ABCE é um trapézio

retângulo, com ângulo reto em E. Sabe-se que o ângulo mede 135º, AB = 12 cm e AE = 6 cm.

{{img:2}}

A área do paralelogramo ABCD, em cm<sup>2</sup>, é igual a
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P7825-Q080
- recorte: `_banco/pendentes/famerp/P7825-Q080.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um recipiente tem a forma de pirâmide regular de base hexagonal, como mostra a figura. Sabe-se que FE = 80 cm e que a distância do vértice Q ao plano que contém a base hexagonal FAMERP é igual a 30 cm.

{{img:1}}

A área de cada face externa lateral desse recipiente, em cm<sup>2</sup>, é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7846-Q071
- recorte: `_banco/pendentes/famerp/P7846-Q071.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

A progressão aritmética (a<sub>1</sub>, a<sub>2</sub>, ..., a<sub>35</sub>), em que a<sub>1</sub> = 8 e a<sub>2</sub> = , tem 35 termos. O número de termos negativos

nessa progressão aritmética é
  (A) 25.
  (B) 27.
  (C) 26.
  (D) 28.
  (E) 24.
```

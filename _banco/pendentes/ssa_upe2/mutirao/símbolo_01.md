# Mutirão ssa_upe2 — símbolo (11 questões)

Há símbolo desenhado ou sem tradução no texto. Leia o recorte e escreva o símbolo certo (fórmula em KaTeX entre \( \)).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe2.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9910-Q018
- recorte: `_banco/pendentes/ssa_upe2/P9910-Q018.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “com” e “cômodos,” na linha “18. Uma residência conta com cômodos, cada um com uma lâmpada em perfe” —; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma residência conta com cômodos, cada um com uma lâmpada em perfeito estado de funcionamento. A depender da necessidade, as lâmpadas podem estar ligadas ou não.

De quantas maneiras distintas as lâmpadas dessa residência podem ser utilizadas, desde que, pelo menos, uma esteja acesa?
  (A) 16
  (B) 56
  (C) 128
  (D) 255
  (E) 256
```

## P9922-Q012
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q012.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “ângulo” e “em” na linha “Qual é a medida do ângulo em função de n ?” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Na praça Duque de Caxias, no município de Bezerros, em Pernambuco, há um chafariz limitado por uma circunferência. Durante as festividades do carnaval, decidiu-se fechar o acesso ao chafariz, circunscrevendo-o com barracas, desde que fossem todas congruentes e que cada barraca encostasse em outras duas, a fim de não haver passagem para o chafariz. Na figura a seguir, é possível observar uma representação simplificada da vista superior do chafariz para os diferentes casos em que se opte por 3, 4, 5 ou 6 barracas. Todos os quadriláteros são retângulos.

{{img:1}}

abertura entre os limites de duas barracas adjacentes, conforme a figura.

Qual é a medida do ângulo em função de **n**?
  (A) -30n+150
  (B) 6n²-48n+162
  (C) 45n
  (D) 180/n
  (E) 360/n
```

## P9922-Q022
- recorte: `_banco/pendentes/ssa_upe2/P9922-Q022.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “para” e “?” na linha “utilizou 3 como aproximação para ?” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Leia o texto a seguir.

Uma esfera de metal misteriosa com cerca de 1,5 metro de diâmetro apareceu na areia da praia de Enshuhama, na cidade japonesa de Hamamatsu, depois de ter sido trazida pelo mar. Depois da descoberta, a polícia isolou a área e acionou o esquadrão antibombas, segundo a mídia estatal japonesa NHK. A análise feita pelo esquadrão usando um aparelho de raio-x constatou que a esfera é oca e não representa ameaça para a comunidade, mas não foi possível determinar o que ela é ou qual sua origem.

{{fonte:1}}

A fim de ilustrar a dimensão do espaço ocupado por essa esfera, um noticiário divulgou corretamente a medida aproximada do seu volume, em litros.

Qual é a medida do volume da esfera veiculado pelo noticiário, em litros, sabendo que a equipe utilizou 3 como aproximação para ?
  (A) 1.687,5
  (B) 2.250,0
  (C) 5.062,5
  (D) 13.500,0
  (E) 40.500,0
```

## P9926-Q003
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q003.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “dia” e “do” na linha “3. A duração da luz solar em Ancara, na Turquia, em horas, no dia do a” — trans; imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A duração da luz solar em Ancara, na Turquia, em horas, no dia do ano, pode ser modelada pela

{{img:1}}

{{fonte:1}}

De acordo com o modelo apresentado, a luz solar atinge duração máxima em Ancara em qual mês do ano?
  (A) Maio
  (B) Junho
  (C) Julho
  (D) Agosto
  (E) Setembro
```

## P9926-Q004
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q004.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “com” e “e” na linha “é o diâmetro do sol, P é a pinhole, e é o comprimento da imagem projet” — transc; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Leia o texto a seguir.

**Imagens de eclipse solar total 'multiplicado' no chão chamam a atenção;**  
**ciência explica fenômeno**

Pequenos círculos, com o centro escuro e as bordas claras, se movimentam pelo chão. Imagens que mostram esse efeito curioso do eclipse solar total na sombra das árvores chamaram a atenção nas redes sociais. O que acontece é que a passagem de luz através das folhas das árvores projeta a imagem do eclipse no chão, agindo como uma "câmera pinhole" (na tradução literal do inglês, "buraco de alfinete") – semelhante àquele experimento comum nos anos iniciais da escola, feito com uma caixa e um pequeno buraco, para projetar a imagem do outro lado.

{{img:1}}

{{fonte:1}}

O esquema a seguir é uma representação, com base na explicação anterior, fora de escala, na qual  
é o diâmetro do sol, P é a pinhole, e é o comprimento da imagem projetada por P, com e

{{img:2}}

De maneira simplificada, a distância da Terra ao

{{img:3}}

Sol é 107 vezes maior do que o diâmetro do Sol.
  (A) 3,22 cm
  (B) 4,67 cm
  (C) 8,43 cm
  (D) 5,35 cm
  (E) 21,4 cm
```

## P9926-Q012
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q012.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “eixos” e “e” na linha “intercepta os eixos e nos pontos A e B de coordenadas não negativas, r” — tran; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

{{img:2}}

No projeto de um engenheiro, a circunferência de equação  
intercepta os eixos e nos pontos A e B de coordenadas não negativas, respectivamente. É do interesse desse engenheiro determinar a equação da reta secante a essa circunferência que passa pelos pontos A e B.

Qual é a equação dessa reta?
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P9926-Q013
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q013.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “de” e “o” na linha “massa da semana anterior para não ser eliminado do reality . Chamemos ” — transcr; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “de” e “?” na linha “Qual equação permite calcular corretamente o valor de ?” — transcrever lendo a im; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
O *reality show* Além do Peso, veiculado pela rede Record de televisão entre os anos de 2013 e 2015, unia um grupo de pessoas que tinham o interesse em emagrecer e estabelecer um novo estilo de vida. Toda semana ocorria uma pesagem eliminatória: era necessário reduzir pelo menos 1% da massa da semana anterior para não ser eliminado do *reality*. Chamemos de o tempo máximo, em semanas, para que um participante reduza em 20% a sua massa, sem ser eliminado do *reality*.

Qual equação permite calcular corretamente o valor de ?
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P9926-Q015
- recorte: `_banco/pendentes/ssa_upe2/P9926-Q015.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “negativo” e “um” na linha “valor real não negativo um valor .” — transcrever lendo a imagem; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um programador representou, por meio do fluxograma a seguir, um algoritmo que associa a cada valor real não negativo um valor .

{{img:1}}

{{img:2}}

Qual dos seguintes gráficos representa adequadamente os resultados desse algoritmo para
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P9942-Q022
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q022.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “variável” e “.” na linha “22. O fluxograma a seguir descreve um algoritmo aplicado sobre uma var” — t; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

{{img:2}}

O fluxograma a seguir descreve um algoritmo aplicado sobre uma variável .
  (A) 0
  (B) 1
  (C) 2
  (D) 3
  (E) 4
```

## P9942-Q025
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q025.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “local” e “10,0” na linha “posições iniciais? Adote a gravidade local 10,0 m/s 2 e o valor de” — trans; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Em um parque, duas crianças iniciam simultaneamente o movimento em dois balanços de comprimentos diferentes, *L*<sub>1</sub> = 160,0 cm e *L*<sub>2</sub> = 250,0 cm. Ambas são soltas do repouso a partir da mesma amplitude angular, isto é, do mesmo ângulo em relação à vertical.

Considere que cada conjunto criança-balanço possa ser modelado como um pêndulo simples de comprimento igual ao do respectivo balanço. Despreze os efeitos do atrito e da resistência do ar.

{{img:1}}

{{img:2}}

Qual é o menor intervalo de tempo após o qual as duas crianças retornarão simultaneamente às suas posições iniciais? Adote a gravidade local 10,0 m/s<sup>2</sup> e o valor de
  (A) 10,8 s
  (B) 12,6 s
  (C) 14,0 s
  (D) 15,7 s
  (E) 17,9 s
```

## P9942-Q046
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q046.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “3” e “,” na linha “resistências elétricas de 10Ω e 20Ω e uma bateria de 3 , é uma represe” — transcre; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Os resistores desempenham papel crucial em diversas aplicações, tal como o controle da passagem de corrente elétrica em chuveiros elétricos e LEDs. O circuito da figura a seguir, composto por resistências elétricas de 10Ω e 20Ω e uma bateria de 3 , é uma representação simplificada de como podemos controlar a intensidade de corrente elétrica e, consequentemente, a potência total dissipada pelo circuito.

{{img:1}}

Nesse circuito o fechamento da chave
  (A) triplica a corrente total do circuito e mantém a potência total dissipada.
  (B) reduz a corrente total do circuito e reduz a potência total dissipada.
  (C) não altera a corrente total, mas aumenta a potência total dissipada.
  (D) triplica a corrente total do circuito e triplica a potência total dissipada.
  (E) duplica a corrente total do circuito e quadruplica a potência total dissipada.
```

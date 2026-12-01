# Mutirão famema — figura (16 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7769-Q013
- recorte: `_banco/pendentes/famema/P7769-Q013.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
A figura representa uma arquibancada com degraus de mesma altura (x metros) e mesma extensão (y metros).

{{img:1}}

*fora de escala*

O valor de x + y será igual a
  (A) 1,80 m.
  (B) 1,75 m.
  (C) 1,85 m.
  (D) 1,95 m.
  (E) 1,90 m.
```

## P7769-Q035
- recorte: `_banco/pendentes/famema/P7769-Q035.png`
- motivos: texto curto solto junto da imagem (“(www.wehatetowaste.com)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(www.wehatetowaste.com)

A imagem faz parte de uma campanha sobre
  (A) o desperdício de alimentos.
  (B) o consumo de alimentos orgânicos.
  (C) a arrecadação de alimentos entre americanos.
  (D) a importância de uma alimentação saudável.
  (E) o impacto do consumo excessivo de calorias na saúde.
```

## P7769-Q040
- recorte: `_banco/pendentes/famema/P7769-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** O direito ao esquecimento é o dir”): conferir se é desta questão

```
Para ilustrar as relações entre as grandezas básicas da eletrodinâmica, um professor construiu um teste de habilidade motora para seus alunos. Trata-se de um brinquedo cujo desafio é fazer um anel condutor passear ao longo de um fio resistivo e desencapado, sem tocá-lo. Como estímulo, o professor avisou que os alunos que não conseguissem evitar que o anel tocasse o fio deveriam explicar as leis de Ohm aos colegas que faltaram à aula. Na figura, é representado o momento em que um aluno toca o fio resistivo com o anel, a 4 cm do ponto A, fazendo o amperímetro indicar 0,05 A.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Os fios utilizados e seus conectores, a fonte de tensão de 3 V, o amperímetro e o anel com seu suporte podem ser considerados ideais, sendo que o fio resistivo ligado entre os pontos A e B é ôhmico, mede 60 cm, tem área de secção transversal constante e está montado em uma base isolante. Os dados obtidos nessa brincadeira permitem encontrar o valor da resistência elétrica de todo o comprimento do fio resistivo. Esse valor é
  (A) 450 Ω.
  (B) 600 Ω.
  (C) 900 Ω.
  (D) 300 Ω.
  (E) 150 Ω. **RedAçãO**
```

## P7771-Q017
- recorte: `_banco/pendentes/famema/P7771-Q017.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

(B) 0,866. (C) 0,896. (D) 0,912. (E) 0,944.

```

## P7771-Q030
- recorte: `_banco/pendentes/famema/P7771-Q030.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir; há texto depois das alternativas (“**READ THE FOLLOWING TEXT AND ANSWER THE QUESTIONS”): conferir se é desta questão

```
Em 2015, o Banco Mundial apresentou, a prováveis investidores, as condições para realizar negócios em 189 economias do mundo. O documento enfatizou o avanço dos processos de desregulamentação e das facilidades de acesso ao comércio internacional.

A respeito do papel do Estado na economia global do século XXI, avalie as afirmativas a seguir.

I. Os Estados Nacionais continuam sendo peças estratégicas da globalização econômica e financeira porque é no interior da máquina estatal que são gestados os mecanismos monetários, cambiais, comerciais e fiscais que conectam o mundo.

II. O papel do Estado na economia continua relevante, na contramão do receituário neoliberal, sobretudo nas economias do leste asiático, como a China, que ultrapassou o Japão e a Alemanha tornando-se a fábrica do mundo.

III. A globalização gerou uma menor interdependência entre sistemas econômicos nacionais, de modo que o funcionamento dos mercados em cada país responde às crises econômicas negociando a inadimplência ou investimentos bilateralmente, como no caso de nações da zona do euro.  
É correto o que se afirma em
  (A) I, somente.
  (B) II, somente.
  (C) I e II, somente.
  (D) II e III, somente
  (E) I, II e III. **Língua Inglesa**
```

## P7774-Q040
- recorte: `_banco/pendentes/famema/P7774-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** No Brasil, o comércio feito pela ”): conferir se é desta questão

```
Um circuito construído com elementos ideais possibilita a conexão de um resistor entre os pontos X e Y.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Deseja-se que a intensidade da corrente elétrica que passa pelo resistor de 20 Ω seja de 2 A. Para que isso ocorra, entre os pontos X e Y deve ser conectado um resistor de
  (A) 40 Ω.
  (B) 18 Ω.
  (C) 24 Ω.
  (D) 16 Ω.
  (E) 36 Ω. **RedAçãO**
```

## P7780-Q021
- recorte: `_banco/pendentes/famema/P7780-Q021.png`
- motivos: texto curto solto junto da imagem (“(www.noticias.portaldaindustria.com.br)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(www.noticias.portaldaindustria.com.br)

Considerando conhecimentos sobre os acordos comerciais internacionais, a imagem faz referência ao acordo firmado entre
  (A) ZCLCA e NAFTA, um exemplo de unilateralismo.
  (B) Mercosul e ALCA, um exemplo de regionalismo.
  (C) Mercosul e União Europeia, um exemplo de multilateralismo.
  (D) USMCA e União Europeia, um exemplo de bipolaridade.
  (E) ALCA e APEC, um exemplo de união monetária.
```

## P7780-Q035
- recorte: `_banco/pendentes/famema/P7780-Q035.png`
- motivos: texto curto solto junto da imagem (“(www.gocomics.com)”): pode ser rótulo da figura — conferir

```
Read the comic strip by Jim Davis.

{{img:1}}

(www.gocomics.com)

The sentence in the third panel expresses the idea of
  (A) a proportionate increase.
  (B) a specific purpose.
  (C) a probable alternative.
  (D) an unlikely possibility.
  (E) a reasonable cause.
```

## P7786-Q011
- recorte: `_banco/pendentes/famema/P7786-Q011.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“0,252525252525…”): pode ser rótulo da figura — conferir

```
A tabela apresenta três frações e as doze primeiras casas decimais correspondentes às representações decimais dessas frações:

{{img:1}}

0,252525252525…

0,857142857142…

0,123123123123…

Para as três frações apresentadas, a primeira casa decimal é, respectivamente, 2, 8 e 1; a segunda casa decimal é, respectivamente, 5, 5 e 2; e considere que a centésima casa decimal seja representada, respectivamente, pelas letras x, y e z. O valor de x + y + z é igual a
  (A) 10.
  (B) 8.
  (C) 11.
  (D) 7.
  (E) 12.
```

## P7786-Q015
- recorte: `_banco/pendentes/famema/P7786-Q015.png`
- motivos: texto curto solto junto da imagem (“figura é”): pode ser rótulo da figura — conferir

```
No plano, um lado de um retângulo está sobre a reta r. Um ponto P, sobre a reta r, é tal que o segmento de reta que liga P a um dos vértices do retângulo forma, com um de seus lados, um ângulo α, conforme mostra a figura.

{{img:1}}

figura é
  (A) 30 cm<sup>2</sup>.
  (B) 21 cm<sup>2</sup>.
  (C) 24 cm<sup>2</sup>.
  (D) 27 cm<sup>2</sup>.
  (E) 18 cm<sup>2</sup>.
```

## P7786-Q030
- recorte: `_banco/pendentes/famema/P7786-Q030.png`
- motivos: texto curto solto junto da imagem (“(https://imagohistoria.blogspot.com)”): pode ser rótulo da figura — conferir

```
Analise o cartaz divulgado no contexto da Guerra Fria.

{{img:1}}

(https://imagohistoria.blogspot.com)

O cartaz faz propaganda de um plano
  (A) político para dominar as nações recém-libertas do neocolonialismo.
  (B) diplomático para aproximar os territórios capitalistas dos socialistas.
  (C) econômico para reestruturar a Europa Ocidental pós- -Segunda Guerra.
  (D) ideológico para formar uma “cortina de ferro” contra o avanço da URSS.
  (E) social para incentivar a construção civil nos EUA após a Grande Depressão.
```

## P7786-Q040
- recorte: `_banco/pendentes/famema/P7786-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** O que é permitido e proibido dura”): conferir se é desta questão

```
O circuito da figura foi construído usando-se elementos ideais. Por meio da manipulação do reostato, que é um resistor variável e funciona conforme esquematizado, é possível controlar a corrente elétrica que se estabelece nesse circuito.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Deseja-se que uma corrente elétrica de 4 A passe pelo amperímetro do circuito. Para isso, o valor da resistência elétrica R<sub>x</sub> deverá ser de
  (A) 5 Ω.
  (B) 6 Ω.
  (C) 4 Ω.
  (D) 8 Ω.
  (E) 9 Ω. **RedAçãO**
```

## P7791-Q025
- recorte: `_banco/pendentes/famema/P7791-Q025.png`
- motivos: texto curto solto junto da imagem (“(https://en.climate-data.org)”): pode ser rótulo da figura — conferir

```
Analise o climograma que apresenta as características anuais de precipitação e de temperatura de um dado clima.

{{img:1}}

(https://en.climate-data.org)

Para a região em que atua o clima retratado, é conveniente a construção de
  (A) curvas de nível, para a ampliação do escoamento da água de chuva.
  (B) composteiras, para a germinação e o crescimento de cultivos.
  (C) muros de arrimo, para a formação de barreiras contra a circulação atmosférica.
  (D) cisternas, para a coleta e o armazenamento de água de chuva.
  (E) biorreatores, para o controle da amplitude térmica.
```

## P7791-Q040
- recorte: `_banco/pendentes/famema/P7791-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** O órgão regulador *Arizona State ”): conferir se é desta questão

```
Considere que, durante uma tempestade, um raio atinja o solo e que, em determinado intervalo de tempo em que ocorre esse raio, seja registrada a corrente elétrica associada a ele, I, e a diferença de potencial, U, entre a nuvem que o gerou e o solo, conforme mostra o gráfico.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Sabendo que a potência elétrica é dada pelo produto entre a corrente, I, e a diferença de potencial, U, o valor máximo da potência associada a esse raio, no intervalo de tempo representado no gráfico, é
  (A) 6,0 × 10<sup>6</sup> W.
  (B) 3,0 × 10<sup>8</sup> W.
  (C) 2,4 × 10<sup>9</sup> W.
  (D) 3,6 × 10<sup>12</sup> W.
  (E) 1,2 × 10<sup>11</sup> W. **RedAçãO**
```

## P7794-Q037
- recorte: `_banco/pendentes/famema/P7794-Q037.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
A figura ilustra duas situações nas quais o Sol, a Terra e Vênus ficam alinhados. Também estão representadas, na figura, as distâncias aproximadas desses planetas ao Sol.

{{img:1}}

*fora de escala*

Considere que as órbitas da Terra e de Vênus sejam circulares,

concêntricas e coplanares. Sabendo que a intensidade da força

de atração gravitacional entre dois astros de massas M<sub>1</sub> e M<sub>2</sub>,

separados por uma distância d, é dada por F = \(\frac{G\,⋅M_{1}\,⋅M_{2}}{d^{2}}\) ,

em que G é a constante universal da gravitação, a razão

\(\frac{F_{1}}{F_{2}}\) entre as intensidades dessa força entre a Terra e Vênus

nas situações 1 e 2 é, aproximadamente,
  (A) 32,6.
  (B) 42,3.
  (C) 13,0.
  (D) 6,5.
  (E) 26,0.
```

## P7794-Q040
- recorte: `_banco/pendentes/famema/P7794-Q040.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Se uma equipe entra em campo com ”): conferir se é desta questão

```
O gráfico mostra a intensidade da corrente elétrica que se estabelece em um capacitor, em função do tempo, enquanto o capacitor é eletricamente carregado.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

{{fonte:5}}

A área S sob a curva do gráfico, em destaque na imagem, é numericamente igual à
  (A) resistência elétrica média do capacitor durante a carga.
  (B) corrente elétrica média que se estabeleceu no capacitor.
  (C) energia elétrica armazenada no capacitor.
  (D) potência elétrica do capacitor.
  (E) carga elétrica armazenada no capacitor.  
**REDAÇÃO**
```

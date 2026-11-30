# Mutirão santa_casa — fórmula (10 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/santa_casa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7075-Q075
- recorte: `_banco/pendentes/santa_casa/P7075-Q075.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
No plano cartesiano, as retas r, de equação y = – x + 3, e s, de equação y = – 2x + 4 delimitam, com os eixos coordenados, a região destacada em verde na figura:

{{img:1}}

A área da região destacada em verde é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) 
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7080-Q061
- recorte: `_banco/pendentes/santa_casa/P7080-Q061.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:2}}

A figura mostra o velocímetro de um veículo, em que os valores de velocidade estão indicados em km/h. Considere que, em determinado percurso, esse veículo partiu do repouso e atingiu a velocidade de 90 km/h.

{{img:1}}

Sabendo que, nesse movimento do veículo, o ponteiro do velocímetro girou com velocidade angular constante de

rad/s, a aceleração escalar média desse veículo foi de
  (A) 1,50 m/s<sup>2</sup>.
  (B) 1,00 m/s<sup>2</sup>.
  (C) 0,75 m/s<sup>2</sup>.
  (D) 0,50 m/s<sup>2</sup>.
  (E) 1,25 m/s<sup>2</sup>.
```

## P7080-Q064
- recorte: `_banco/pendentes/santa_casa/P7080-Q064.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Determinada massa constante de gás ideal sofre a transformação ABC mostrada no diagrama pressão × volume, em que a transformação AB é isotérmica e a transformação BC é isobárica.

{{img:1}}

Sendo T<sub>B</sub> e T<sub>C</sub> as temperaturas, medidas na escala kelvin,

{{img:2}}

dos estados B e C, a razão → é igual a:
  (A) {{img:3}}
  (B) 
  (C) {{img:4}}
  (D) {{img:5}}
  (E) 
```

## P7080-Q067
- recorte: `_banco/pendentes/santa_casa/P7080-Q067.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um bloco de massa 200 g está apoiado em repouso sobre uma superfície plana e horizontal, preso a duas molas ideais idênticas de constantes elásticas 8 N/m, que se encontram relaxadas, com comprimentos naturais de 1,0 m cada uma, conforme a figura 1. Esse bloco é deslocado para uma posição em que uma das molas fica comprimida de 0,5 m, conforme a figura 2.

{{img:1}}

O bloco é abandonado do repouso nessa nova posição e passa a oscilar em movimento harmônico simples. Desprezando o atrito e a resistência do ar, o módulo da máxima velocidade escalar atingida por esse bloco, em seu movimento oscilatório, é de:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7080-Q068
- recorte: `_banco/pendentes/santa_casa/P7080-Q068.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

A figura mostra uma onda estacionária estabelecida em uma corda de massa m e comprimento L, submetida a uma tração de intensidade constante T. De acordo com a equação de Taylor, a velocidade de propagação de uma onda por uma corda tracionada pode ser calculada por v = , em que µ

representa a densidade linear de massa dessa corda.

{{img:2}}

Sendo f a frequência dessa onda, a intensidade da tração T à qual a corda está submetida é:
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P7080-Q070
- recorte: `_banco/pendentes/santa_casa/P7080-Q070.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A figura mostra um solenoide de comprimento L, constituído por N espiras circulares dispostas lateralmente. Quando esse solenoide é percorrido por uma corrente elétrica de intensidade i, surge um campo magnético de intensidade B ao longo do eixo desse solenoide.

{{img:1}}

{{fonte:1}}

Se dois solenoides, idênticos a esse, fossem unidos por uma de suas extremidades, de modo que ambos fossem percorridos por uma corrente elétrica de mesma intensidade i, surgiria, ao longo do eixo comum a esses dois solenoides, um campo magnético de intensidade:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7080-Q075
- recorte: `_banco/pendentes/santa_casa/P7080-Q075.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
No plano, o ponto D pertence ao lado CE do triângulo BCE e o lado BE desse triângulo intersecta o retângulo ABCD no ponto F, conforme mostra a figura.

{{img:1}}

Sabendo que a área do trapézio BCDF é 38,4 cm<sup>2</sup>, o valor da tg α é igual a:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7080-Q077
- recorte: `_banco/pendentes/santa_casa/P7080-Q077.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Renato trabalha na recepção de um hotel e fez anotações de pedidos de lanches dos quartos 1, 2, 3, 4, 5 e 6. Quando chegou à cozinha do hotel para encomendar os pedidos, Renato deu-se conta de que havia esquecido as anotações. No entanto, ele lembrava-se de que cada quarto havia pedido apenas um lanche e que os pedidos foram ou pão com queijo ou cachorro-quente. Renato lembrava-se também de que havia pelo menos um pedido de pão com queijo, pelo menos um pedido de cachorro quente e de que haviam mais pedidos de pão com queijo do que de cachorro-quente. A probabilidade de Renato acertar o pedido dos quartos baseado apenas nessas lembranças é:
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7080-Q079
- recorte: `_banco/pendentes/santa_casa/P7080-Q079.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Considere o plano coordenado representado pela figura, em que são dadas as medidas dos lados do triângulo ABC, tal que A = (8, 5).

{{img:1}}

e considerando que a inclinação da reta AC é positiva e que o lado AB do triângulo é paralelo ao eixo x, a equação da reta AC é:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7086-Q068
- recorte: `_banco/pendentes/santa_casa/P7086-Q068.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

Uma partícula eletrizada com carga elétrica q < 0 é lançada

com velocidade \(\overline{v}\)<sub>0</sub> na região entre duas placas metálicas, A e B, paralelas entre si. Nessa região, atua um campo elétrico uniforme E, representado por suas linhas de força, como mostra a figura.

{{img:2}}

Considerando os vetores numerados de 1 a 5, a força elétrica devida à interação entre a partícula e o campo elétrico, na região entre as placas, é indicada pelo vetor de número
  (A) 5.
  (B) 2.
  (C) 3.
  (D) 1.
  (E) 4.
```

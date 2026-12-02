# Mutirão uft — fórmula (5 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uft.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9309-Q014
- recorte: `_banco/pendentes/uft/P9309-Q014.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Considere a seguinte equação, na qual x ≠ 2:

{{img:1}}

É **CORRETO** afirmar que o conjunto solução da equação dada é:
  (A) {-1,4}
  (B) {-1,3}
  (C) {1,-4}
  (D) {1,-3}
```

## P9318-Q022
- recorte: `_banco/pendentes/uft/P9318-Q022.png`
- motivos: imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

uma mola, de constante elástica igual a

Nos trechos A-B e B-C não existe atrito entre o bloco e a superfície, enquanto que no trecho C-D há atrito entre o bloco e a superfície. No trecho A-B-C o bloco se movimenta até uma altura *h* = 10*m*. No trecho C-D o bloco percorre uma distância

{{img:2}}

Considere que o bloco sempre manterá contato com a superfície e despreze a resistência do ar. A figura é meramente ilustrativa e não está em escala.

{{img:3}}

Sobre este sistema, analise as afirmativas a seguir:

I. A velocidade do bloco ao atingir o ponto C é de 20*m s*.

II. O trabalho da força de atrito no trecho C-D é de

{{img:4}}

III. O módulo da força de atrito no trecho C-D é de 20 *N* .

Assinale a alternativa **CORRETA.**
  (A) Apenas a alternativa I é verdadeira.
  (B) Apenas as alternativas I e II são verdadeiras.
  (C) Apenas as alternativas I e III são verdadeiras.
  (D) Apenas as alternativas II e III são verdadeiras.
```

## P9318-Q023
- recorte: `_banco/pendentes/uft/P9318-Q023.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:2}}

O gráfico que segue representa a velocidade em função do tempo para o velocista Usain Bolt no mundial de Berlin – 2009.

{{img:1}}

Sobre este gráfico, analise as afirmativas a seguir:

I. A aceleração média do velocista nos primeiros que a aceleração média entre os tempos *t* = 2*s* e

.

II. A força resultante média sobre o velocista entre os tempos

{{img:3}}

III. A aceleração média do velocista após

{{img:4}}

Assinale a alternativa **CORRETA.**
  (A) Apenas a alternativa II é verdadeira.
  (B) Apenas as alternativas I e II são verdadeiras.
  (C) Apenas as alternativas I e III são verdadeiras.
  (D) Apenas as alternativas II e III são verdadeiras.

{{img:5}}
```

## P9318-Q025
- recorte: `_banco/pendentes/uft/P9318-Q025.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativa vazia; alternativa vazia

```
{{img:1}}

O circuito divisor de tensão consiste em uma montagem que permite obter diferenças de potencial variáveis, entre 0 e o valor máximo da fonte disponível. Para testar esta montagem tem-se um kit contendo uma fonte de tensão de , um LED amarelo,

um resistor de resistência *R* = 50Ω e uma resistência de

chuveiro (divisor de tensão).

Considere que o LED irá acender com brilho ideal para tensão de 2*V* e corrente de 20 *mA* e que a resistência *r* do divisor

de tensão é muito menor que a resistência *R* do resistor ( *r* << *R*).

{{img:2}}

A alternativa que representa a configuração **CORRETA** do circuito divisor de tensão, de forma que o LED acenda com o brilho ideal, é:
  (A) 
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
```

## P9318-Q026
- recorte: `_banco/pendentes/uft/P9318-Q026.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um brinquedo de tiro certo tem como objetivo acertar o alvo, que se move numa linha horizontal, por um projétil disparado perpendicularmente a ele, conforme figura que segue. O alvo se move entre os pontos A e B com velocidade constante

{{img:1}}

. O projétil é lançado de uma distância

{{img:2}}

{{img:3}}

Despreze a resistência do ar e a queda do projétil devido à gravidade.

{{img:4}}

A alternativa **CORRETA** que corresponde à posição do alvo no momento do disparo, em metro, é
  (A) {{img:5}}
  (B) {{img:6}}
  (C) 0,75
  (D) {{img:7}}
```

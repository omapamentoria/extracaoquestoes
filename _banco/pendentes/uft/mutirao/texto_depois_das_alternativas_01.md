# Mutirão uft — texto depois das alternativas (6 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uft.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9309-Q010
- recorte: `_banco/pendentes/uft/P9309-Q010.png`
- motivos: há texto depois das alternativas (“**PROVA DE MATEMÁTICA**”): conferir se é desta questão

```
Leia o texto II para responder as questões **09** e **10**.

**Texto II**

{{img:1}}

{{fonte:1}}

Em relação à leitura dos textos I e II, assinale a alternativa **CORRETA**.
  (A) O texto I apresenta uma mescla do uso da linguagem verbal e não verbal.
  (B) O texto II apresenta uma mescla do uso da linguagem verbal e não verbal.
  (C) A característica predominante do texto I é a não verbal.
  (D) A característica predominante do texto II é a verbal.
```

## P9309-Q020
- recorte: `_banco/pendentes/uft/P9309-Q020.png`
- motivos: há texto depois das alternativas (“Se precisar, consulte a tabela periódica no final ”): conferir se é desta questão

```
O hormônio que estimula a secreção do suco gástrico no processo de digestão que ocorre nos seres humanos é chamado de:
  (A) Gastrina.
  (B) Secretina.
  (C) Colecistocinina.
  (D) Inibidor gástrico.  
**PROVA DE QUÍMICA**
```

## P9309-Q025
- recorte: `_banco/pendentes/uft/P9309-Q025.png`
- motivos: há texto depois das alternativas (“**PROVA DE FÍSICA**”): conferir se é desta questão

```
A expressão da constante de equilíbrio é utilizada para estudar o comportamento de equilíbrios químicos.

Sobre esta constante assinale a alternativa **INCORRETA**:
  (A) Sólidos e solventes líquidos não entram no cálculo da constante de equilíbrio.
  (B) A constante de equilíbrio é uma grandeza adimensional.
  (C) Catalisadores alteram a constante de equilíbrio ao acelerar a formação de produtos.
  (D) A expressão da constante de equilíbrio pode ser expressa em termos de pressão parcial para equilíbrios em fase gasosa.
```

## P9314-Q020
- recorte: `_banco/pendentes/uft/P9314-Q020.png`
- motivos: há texto depois das alternativas (“**CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS**”): conferir se é desta questão

```
{{img:1}}

{{fonte:1}}

Ao analisar os dados presentes nos quadros acima, assinale a alternativa **CORRETA**.
  (A) As desigualdades de classe e raça, no Brasil, são consequências dos esforços individuais.
  (B) As desigualdades de classe e raça têm diminuído no Brasil, pois a distribuição de renda tem se efetivado.
  (C) As desigualdades de classe e raça são estruturais no Brasil e têm se acentuado no decorrer dos anos.
  (D) Desigualdades de classe e raça, no Brasil, expressam as características dos grupos sociais.
```

## P9320-Q017
- recorte: `_banco/pendentes/uft/P9320-Q017.png`
- motivos: há texto depois das alternativas (“**BIOLOGIA**”): conferir se é desta questão

```
A obtenção de cálcio metálico pode ser realizada por meio da eletrólise de sais de cálcio fundido, conforme a equação abaixo:

Ca<sup>2+</sup> (*l*) + 2 e<sup>-</sup> → Ca (*s*)

Em uma eletrólise de um sal de cálcio, uma corrente elétrica de 9,65 A é aplicada durante 16 minutos e 40 segundos.

Dado: Constante de Faraday = 96.500 C

Sobre a massa de cálcio, em gramas, que se deposita após a eletrólise, assinale a alternativa **CORRETA**.
  (A) 2,0 g.
  (B) 4,0 g.
  (C) 20,0 g.
  (D) 40,0 g.
```

## P9321-Q017
- recorte: `_banco/pendentes/uft/P9321-Q017.png`
- motivos: há texto depois das alternativas (“**FÍSICA**”): conferir se é desta questão

```
No mês de setembro muitas pessoas procuram praias e cachoeiras no Estado do Tocantins para minimizar a sensação de calor e a baixa umidade. Um dos locais mais visitados é o Rio Azuis. Possuindo uma beleza exuberante, este rio é uma das atrações turísticas do município de Aurora do Tocantins, que faz parte das Serras Gerais. Com apenas 147 metros de extensão, é o menor rio da América Latina e o terceiro menor rio do mundo. O menor é o Rio Reprua, com 27 metros de comprimento, que fica na Geórgia e deságua no Mar Negro.

{{img:1}}

{{fonte:1}}

Considerando as informações apresentadas é **CORRETO** afirmar que a razão entre o comprimento do Rio Reprua e o comprimento do Rio Azuis é de, aproximadamente
  (A) 0,184
  (B) 0,207
  (C) 0,388
  (D) 0,544
```

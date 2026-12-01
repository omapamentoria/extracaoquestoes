# Mutirão ufg — fórmula (4 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufg.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8721-Q026
- recorte: `_banco/pendentes/ufg/P8721-Q026.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
Durante a montagem da iluminação de um palco para um evento ao ar livre, foi necessário instalar uma haste vertical AB com um holofote em sua extremidade A. O comprimento dessa haste é de 15 m e, para melhor iluminação do ponto C no palco, a inclinação do holofote foi ajustada de modo

{{img:1}}

A distância, em metro, do ponto B ao ponto C é
  (A) 2,5.
  (B) 5,0.
  (C) 5

{{img:2}}
  (D) 5√2.
  (E) 10√.3.
```

## P8721-Q030
- recorte: `_banco/pendentes/ufg/P8721-Q030.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

{{img:2}}

Para o controle do acesso ao sistema de pagamentos, uma agência desenvolveu um algoritmo que gera um número de verificação, a partir da multiplicação do número de

{{img:3}}

{{img:4}}

por ele mesmo. Um dos usuários, inscrição do usuário,<sub>𝑣𝑣</sub> ao acessar esse𝑛𝑛 , sistema,<sub>𝑖𝑖</sub> notou que o seu era igual a
  (A) 𝑛𝑛<sup>𝑖𝑖</sup>66625.
  (B) 66665.
  (C) 66675.
  (D) 66765.
  (E) 66865.
```

## P8721-Q036
- recorte: `_banco/pendentes/ufg/P8721-Q036.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (caractere que o PDF não traduz: chave, parêntese grande ou sinal de fórmula) na linha “\(\frac{�^{𝑎𝑎}}{𝑎𝑎1}\)” — transcrever l; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; caractere estranho no texto

```
{{img:1}}

{{img:2}}

Um agricultor deseja instalar dois pontos de irrigação, P<sub>1</sub> e P<sub>2</sub>, em uma horta plana. As alturas em relação ao solo desses pontos são e , respectivamente. Considere que as áreas irrigadas por<sub>1</sub> esses<sub>2</sub> pontos são as bases dos cones circulares retos 𝑎𝑎C<sub>1</sub>, 𝑎𝑎C<sub>2</sub>, com vértices P<sub>1</sub> e P<sub>2</sub>, respectivamente, que não se intersectam. Nesses cones, as medidas dos ângulos entre cada eixo e a respectiva geratriz são iguais.

A razão da área de cobertura de irrigação de P<sub>1</sub> pela área de cobertura de P<sub>2</sub>, em função de e , é dada pela expressão
  (A) \(\frac{�^{𝑎𝑎}}{𝑎𝑎1}\)

{{img:3}}
  (B) \(\frac{𝑎𝑎2}{𝑎𝑎2}\)
  (C) {{img:4}}
  (D) {{img:5}}
  (E) 𝑎𝑎2

{{img:6}}
```

## P8721-Q053
- recorte: `_banco/pendentes/ufg/P8721-Q053.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “Terra,” e “a” na linha “sendo a massa da Terra, a distância 𝐷𝐷” — transcrever lendo a imagem; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; texto curto solto junto da imagem (“𝐷𝐷”): pode ser rótulo da figura — conferir

```
{{img:1}}

{{img:2}}

{{img:4}}

{{img:6}}

{{img:7}}

{{img:8}}

Desde a Antiguidade, o fascinante fenômeno das marés foi objeto de observação e estudo. Só em 1726, no Livro III do Principia, Sir Isaac Newton conseguiu explicar as marés a partir da teoria da gravitação universal. É de conhecimento geral que a atração gravitacional da Lua é o principal fator que determina as marés. Por outro lado, muitos ignoram que a atração gravitacional do Sol também contribui para o fenômeno. Newton incluiu, pela primeira vez, as contribuições solares e introduziu o conceito de “força de maré”, , exercida por um corpo celeste de massa sobre a Terra, conforme apresentado a seguir:

{{img:3}}

sendo a massa da Terra, a distância𝐷𝐷

entre a Terra e o corpo celeste,<sub>𝑇𝑇</sub>  
a constante de gravitação universal e o

{{img:5}}

𝐷𝐷

raio terrestre.𝑀𝑀  
A força de maré𝐺𝐺é uma consequência da força de gravitação𝐺𝐺 universal e se deve ao fato de a Terra ser um corpo extenso e não puntiforme. Considerando: 1) e como as massas do Sol e da Lua, respectivamente;<sub>𝑆𝑆</sub> 2) e como as distâncias Terra-Sol e Terra-Lua, respectivamente;𝑀𝑀 𝑀𝑀<sub>𝑆𝑆</sub><sup>𝐿𝐿</sup> <sub>𝐿𝐿</sub> e 3) os valores aproximados

, qual é o percentual<sub>𝑠𝑠</sub> da<sub>𝐿𝐿</sub>contribuição7 solar

lunar nas𝑀𝑀 marés,⁄𝑀𝑀 = 3,2em×termos10 da razão𝐷𝐷 ⁄𝐷𝐷 entre= 4,0as× 10respectivas forças de maré?

Dado: calor específico da
  (A) 0,02%. água = 4,2 J/g∙°C
  (B) 2,0%.
  (C) 20%.
  (D) 50%.
  (E) 200%.
```

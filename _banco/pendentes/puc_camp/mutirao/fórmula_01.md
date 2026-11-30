# Mutirão puc_camp — fórmula (8 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_camp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6585-Q021
- recorte: `_banco/pendentes/puc_camp/P6585-Q021.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
O pH determina a dureza total − quantidade de sais de cálcio e magnésio dissolvidos − num aquário. Considerando o equilíbrio químico a seguir, em pH = 6,8,

+ +  
+  
+

{{img:1}}

Ca<sup>2</sup> (aq) 2 HCO<sub>3</sub><sup>_</sup> (aq) CaCO<sub>3</sub> (s) H<sub>2</sub>O (l) CO<sub>2</sub> (g)

e a adequação do pH para 7,2 para abrigar um peixe betta, conclui-se que ocorrerá
  (A) aumento da dureza.
  (B) aumento de íons H<sup>+</sup> na solução.
  (C) diminuição da formação de CaCO<sub>3</sub>.
  (D) diminuição dos íons OH<sup>−</sup> na solução.
  (E) diminuição da dureza. ________________________________________________________________
```

## P6686-Q022
- recorte: `_banco/pendentes/puc_camp/P6686-Q022.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; texto lido por OCR (o PDF não tem texto confiável): conferir palavra por palavra com a imagem da página

```
{{img:1}}

Considere fatos ocorridos em agosto de 2022.

I. O Paquistão está experimentando um sério problema

mente 86.600 quilômetros quadrados de áreas inundadas

Dois terços das áreas inundadas são terras agrícolas. estão potencialmente expostas a essas inundações.

II. As inundações e deslizamentos de terra causados pelas  
ambiental há muito tempo. Os satélites detectaram aproximada-

cumulativas no Paquistão, cerca de 10% da área total do país.

As Nações Unidas estimam que trinta e três milhões de pessoas

(Disponível em: **https://g1.globo.com.** Adaptado)

chuvas na Índia já deixaram pelo menos 50 mortos nos últimos

três dias, segundo informações divulgadas ontem por autoridades locais.

(Disponível em: **https://www.uol.com.br.** Adaptado) Os fatos divulgados estão relacionados
  (A) aos ventos alísios de verão que ocorrem entre o planalto do Tibete e o litoral asiático devido às diferenças de temperatura e pressão atmosférica.
  (B) ao fenômeno das monções de verão, circulação atmosférica que ocorre pela diferença de pressão atmosférica entre o oceano Indico e o continente.
  (C) ao ciclo de inverno dos alísios de nordeste que se formam nas áreas úmidas dos litorais e se dirigem para o interior mais frio, provocando condensação e chuvas fortes.
  (D) aos ventos de montanha que se desenvolvem em períodos de forte insolação no interior do continente e consequente processo de rápida evaporação e chuvas torrenciais.
  (E) à formação de ciclones tropicais que se originam no oceano Índico e se dirigem para o continente durante o outono e o inverno do hemisfério Norte.
```

## P6686-Q026
- recorte: `_banco/pendentes/puc_camp/P6686-Q026.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; texto lido por OCR (o PDF não tem texto confiável): conferir palavra por palavra com a imagem da página

```
Atenção: Para responder às questões de números 26 e 27, considere o texto abaixo.

**Terremoto** de **magnitude** 7,6 **atinge o México**

Um terremoto de magnitude 7,6 na escala Richter atingiu a costa oeste do México nesta segunda-feira (19/set/2022), danificou

prédios e causou cortes de energia. Na Cidade do México, que fica a aproximadamente 440 km do epicentro do terremoto desta

segunda, testemunhas disseram que sentiram os prédios tremerem. A prefeita Claudia Sheinbaum disse que não houve relatos

imediatos de danos na capital após os tremores.

(Disponível em: **https://g1.globo.com)**

1935, é uma escala logarítmica que mede a magnitude (em graus) de produzidas pela liberação de energia de um terremoto e é dada por:

A-log Ag,

referência. Se compararmos um terremoto de magnitude de 7,6 graus

{{img:1}}

A escala Richter (M), desenvolvida por Charles Richter em um terremoto. A magnitude depende da amplitude das ondas

M=log

em que M: magnitude, A: amplitude máxima, Ag: amplitude de

com um de 8,6 graus, na escala Richter, podemos corretamente afirmar que as amplitudes das ondas do terremoto de 8,6 graus são
  (A) 10 vezes maiores do que as amplitudes das ondas do terremoto de 7,6 graus.
  (B) 100 vezes maiores do que as amplitudes das ondas do terremoto de 7,6 graus.
  (C) 5 vezes maiores do que as amplitudes das ondas do terremoto de 7,6 graus.
  (D) 1.000 vezes maiores do que as amplitudes das ondas do terremoto de 7,6 graus.
  (E) 50 vezes maiores do que as amplitudes das ondas do terremoto de 7,6 graus.
```

## P6695-Q002
- recorte: `_banco/pendentes/puc_camp/P6695-Q002.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; texto lido por OCR (o PDF não tem texto confiável): conferir palavra por palavra com a imagem da página; texto curto solto junto da imagem (“JH  
UMA”): pode ser rótulo da figura — conferir

```
essa é a

maneira que Deus encontrou de dotar os humanos de livre-arbítrio. Se não houvesse mal, os humanos não poderiam escolher entre o

bem e o mal; por conseguinte, não haveria livre-arbítrio.

Com efeito, muitos escolhem o mal, e, de acordo com o relato monoteísta padrão, essa escolha deve ter como consequência a

punição divina. Se Deus escolhesse de antemão que determinada pessoa usaria seu livre-arbítrio para escolher o mal, e que, em

consequência, ela seria punida por isso, por que Deus a criaria? Os teólogos escreveram inúmeros livros para responder a tais

perguntas. Alguns consideram as respostas convincentes. Outros

com o problema do mal.

Para os dualistas, é fácil explicar o mal. Coisas ruins

governado tão somente por um Deus bom. Há um poder maligno  
não. O que é inegável é que os monoteístas têm dificuldade de lidar

acontecem até mesmo para pessoas boas porque o mundo não é

independente à solta no mundo. O poder maligno faz coisas ruins.

Outro conceito dualista essencial era a nítida distinção entre corpo e alma, entre matéria e espírito. Afirma-se que o Deus bom

criou o espírito e a alma, ao passo que a matéria e o corpo foram criação do Deus mau. O homem, de acordo com essa visão, serve

como um campo de batalha entre a alma boa e o corpo mau.

(Adaptado de: HARARI, Yuval Noah. Sapiens. Uma breve história da humanidade. Trad. Janaína Marcoantonio. Porto Alegre, L&PM, 2018, p. 228-229)

1. Com base no primeiro parágrafo do texto, deve-se concluir que
  (A) os dualistas não reconhecem o poder relativo de um Deus bom.
  (B) o monoteísmo enxerga o mal como proveniente de uma entidade maligna.
  (C) os dualistas creem que a existência do mal ocorre a partir de um poder autônomo.
  (D) o monoteísmo derivou sua crença em Deus diretamente das teses dualistas.
  (E) o monoteísmo e o dualismo divergem quanto à existência mesma do mal.
```

## P6695-Q025
- recorte: `_banco/pendentes/puc_camp/P6695-Q025.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “(B)” e “5” na linha “(B) 5” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “D)” e “——” na linha “D) ——” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; texto lido por OCR (o PDF não tem texto confiável): conferir palavra por palavra com a imagem da página; 2 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
JJMAIA NAUM

Um estoquista preencheu com 32 caixas os compartimentos dessa estante, exceto aquele cuja classificação ergonômica é “Não recomendado”. As caixas eram idênticas em massa, forma e tamanho, distinguindo-se apenas na cor, sendo 29 de cor branca e 3 de cor preta. Se o preenchimento das caixas nos compartimentos foi feito de forma aleatória, a probabilidade de que, no processo de retirada das três caixas pretas da estante, o estoquista leve 3 segundos é igual a:
  (A) {{img:1}}
  (B) 5

D) —— (D) 4960 3 (E) 2480

{{img:2}}
```

## P6704-Q025
- recorte: `_banco/pendentes/puc_camp/P6704-Q025.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativa vazia; alternativa vazia

```
Uma empresa de bicicletas elétricas compartilhadas acompanha diariamente as bicicletas que retornam às estações. Em determinada estação, a bicicleta que chega pode precisar de recarga da bateria. Segundo dados dessa estação pela manhã, sabe-se que:

− em 30% das devoluções de bicicletas, a bateria está abaixo do nível necessário para o próximo usuário;

− quando a bateria está abaixo do nível mínimo necessário, um sensor instalado na bicicleta emite um alerta luminoso com probabilidade de 80%;

− quando a bateria está em nível adequado, o mesmo alerta é acionado indevidamente em 10% das vezes.

Certa manhã, uma bicicleta da estação foi escolhida aleatoriamente entre as que retornaram e que o sensor emitiu alerta. A probabilidade de que a bateria dessa bicicleta esteja realmente abaixo do nível necessário e precise de carga é igual a
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) 
```

## P6704-Q028
- recorte: `_banco/pendentes/puc_camp/P6704-Q028.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas B são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A figura indica os gráficos das funções trigonométricas y = 2 − 3sen(2x) e y = 1 − 2sen(x)cos(x) no plano cartesiano, sendo P um ponto em uma das intersecções dos gráficos das funções.

{{img:1}}

A abscissa do ponto P, indicado no gráfico, é
  (A) π 3
  (B) {{img:2}}
  (C) {{img:3}}
  (D) 4π 9
  (E) π
```

## P6704E-Q008
- recorte: `_banco/pendentes/puc_camp/P6704E-Q008.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; 2 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
O gálio-68 é um isótopo emissor de pósitrons, tipicamente usado em exames PET (tomografia por Emissão de Pósitrons) devido à sua meia-vida curta de 68 minutos. O átomo formado na desintegração do gálio-68 e o tempo mínimo necessário, em horas, para que o isótopo Ga-68 chegue a, aproximadamente, 3% de sua atividade são, respectivamente,
  (A) {{img:1}}
  (B) (E) Cu e 6,8

{{img:2}}
```

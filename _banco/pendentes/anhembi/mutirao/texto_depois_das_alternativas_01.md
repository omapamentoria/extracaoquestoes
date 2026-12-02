# Mutirão anhembi — texto depois das alternativas (14 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/anhembi.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6004-Q002
- recorte: `_banco/pendentes/anhembi/P6004-Q002.png`
- motivos: há texto depois das alternativas (“*A história mostra-nos que há séculos o homem tem ”): conferir se é desta questão; linha da página 3 não entrou em nenhuma questão: “Leia a tira para responder às questões de números 01 e 02 .”; linha da página 3 não entrou em nenhuma questão: “(www.tirinhasdoze.com)”

```
{{fonte:1}}

Do ponto de vista da norma-padrão da língua, ocorre um erro de
  (A) grafia em *ele quiz dizer*.
  (B) acentuação em *há muito tempo*.
  (C) concordância em *eu mesmo a tive*.
  (D) regência em *com isso*.
  (E) flexão verbal em *eu sei*. Para responder às questões de números **03** a **05**, leia o texto publicado em 1995, na *Revista de Saúde Pública*.
```

## P6004-Q005
- recorte: `_banco/pendentes/anhembi/P6004-Q005.png`
- motivos: há texto depois das alternativas (“Leia o trecho de *Inocência* para responder às que”): conferir se é desta questão

```
{{fonte:1}}

Em *muito se recebeu*, no segundo parágrafo, a partícula *se* tem função apassivadora, de modo semelhante à que ocorre em:
  (A) Precisa-se de um tratamento que incorpore produtos da natureza.
  (B) Sobressaem-se práticas religiosas desprovidas de cientificidade.
  (C) Queixam-se de preconceitos, quando empregam ritos religiosos.
  (D) Vive-se, na atualidade, em meio a tratamentos muito distintos.
  (E) Usam-se técnicas, práticas e conhecimentos populares variados.
```

## P6004-Q008
- recorte: `_banco/pendentes/anhembi/P6004-Q008.png`
- motivos: há texto depois das alternativas (“*As terapias complementares são aplicadas para ali”): conferir se é desta questão

```
{{fonte:1}}

No trecho – *que se apoderam de uma alma,* ***a*** *enleiam por toda* *a parte,* ***a*** *prendem de mil modos e* ***a*** *sufocam –*, a repetição do pronome oblíquo *a*
  (A) evidencia a ambiguidade da frase, reforçando o caráter literário do texto.
  (B) revela um vocabulário específico da região em que se passa a trama.
  (C) expõe problemas relacionados ao emprego adequado dos conectivos.
  (D) serve para “amarrar” as partes da frase, garantindo-se a coesão do texto.
  (E) colabora para tornar objetiva uma passagem eminentemente subjetiva. Leia o texto para responder às questões de números **09** e **10**.
```

## P6004-Q010
- recorte: `_banco/pendentes/anhembi/P6004-Q010.png`
- motivos: há texto depois das alternativas (“*Supporting a losing sports team ‘bad for health’*”): conferir se é desta questão

```
{{fonte:1}}

{{fonte:2}}

O plural *opiniões* (terceiro parágrafo) é formado a partir de alteração no corpo de sua forma singular. A mesma espécie de mudança, na passagem para o plural, ocorre em
  (A) convencional.
  (B) toque.
  (C) eficaz.
  (D) complementar.
  (E) passado. Leia o texto para responder às questões de números **11** a **14**.
```

## P6004-Q036
- recorte: `_banco/pendentes/anhembi/P6004-Q036.png`
- motivos: há texto depois das alternativas (“Leia o texto para responder às questões de números”): conferir se é desta questão; texto curto solto junto da imagem (“(www.sobiologia.com.br)”): pode ser rótulo da figura — conferir

```
A figura representa um diagrama floral de uma angiosperma pentâmera.

{{img:1}}

(www.sobiologia.com.br)

A flor é uma estrutura reprodutiva, geralmente com simetria radial, onde se localizam, do centro para a periferia, as porções feminina, masculina, pétalas e sépalas.

{{fonte:1}}

A produção de pólen, néctar e a formação da semente ocorre, respectivamente,
  (A) no cálice, na corola e no estame.
  (B) no pistilo, no estame e no cálice.
  (C) no estame, no pistilo e na corola.
  (D) na corola, no cálice e no estame.
  (E) no estame, na corola e no pistilo.
```

## P6007-Q003
- recorte: `_banco/pendentes/anhembi/P6007-Q003.png`
- motivos: há texto depois das alternativas (“O sonho da psicanálise Um dia, imaginava Freud, um”): conferir se é desta questão; linha da página 3 não entrou em nenhuma questão: “O resultado é um texto denso e persuasivo, ainda que por”; linha da página 3 não entrou em nenhuma questão: “vezes difícil.”; linha da página 3 não entrou em nenhuma questão: “Tentando resolver uma questão que desde Darwin intriga”; linha da página 3 não entrou em nenhuma questão: “pesquisadores, Tomasello sustenta que o que diferencia a”; linha da página 3 não entrou em nenhuma questão: “cognição humana da de chimpanzés é a intencionalidade”; linha da página 3 não entrou em nenhuma questão: “conjunta, ou seja, a disposição que nós apresentamos – e”; linha da página 3 não entrou em nenhuma questão: “eles não – para cooperar com os semelhantes.”; linha da página 3 não entrou em nenhuma questão: “Não é que os grandes macacos sejam seres antisso-”; linha da página 3 não entrou em nenhuma questão: “ciais, incapazes de colaborar uns com os outros. Eles caçam”; linha da página 3 não entrou em nenhuma questão: “juntos e até guerreiam, mas o fazem com uma mentalidade”; linha da página 3 não entrou em nenhuma questão: “bastante individualista. Já humanos revelam desde a mais”; linha da página 3 não entrou em nenhuma questão: “tenra idade uma inteligência social bem mais cooperativa,”; linha da página 3 não entrou em nenhuma questão: “que os leva a compartilhar estados mentais e pensamentos”; linha da página 3 não entrou em nenhuma questão: “com seus parceiros a fim de coordenar ações. Foi essa pro-”; linha da página 3 não entrou em nenhuma questão: “pensão, diz Tomasello, que deu origem à linguagem, com a”; linha da página 3 não entrou em nenhuma questão: “qual desenvolvemos a capacidade de refletir sobre nossas”; linha da página 3 não entrou em nenhuma questão: “próprias ideias, criar normas e tudo o que se seguiu.”; linha da página 3 não entrou em nenhuma questão: “( Folha de S.Paulo , 10.08.2014. Adaptado.)”; linha da página 3 não entrou em nenhuma questão: “* acachapante: irrefutável, indiscutível.”

```
{{fonte:1}}

Um dos propósitos do texto de Hélio Schwartsman é
  (A) detalhar como foram realizados os experimentos que Michael Tomasello relata em seu livro.
  (B) mostrar o caráter revolucionário e inédito das revelações do livro de Michael Tomasello.
  (C) contestar as principais ideias defendidas por Michael Tomasello em seu novo livro.
  (D) fazer uma apresentação do livro de Michael Tomasello a partir da síntese de seu conteúdo.
  (E) criticar a maneira densa e sistemática com que Michael Tomasello redigiu seu livro. Leia o texto de Moacyr Scliar para responder às questões de números **04** e **05**.
```

## P6007-Q006
- recorte: `_banco/pendentes/anhembi/P6007-Q006.png`
- motivos: há texto depois das alternativas (“Leia o poema de Álvaro de Campos para responder às”): conferir se é desta questão

```
{{fonte:1}}

Assinale a alternativa cuja frase está redigida em conformidade com a norma-padrão da língua portuguesa e adequada a uma situação de uso formal da escrita no Brasil.
  (A) A gente não deve se sentir culpado por nada.
  (B) Nós não devemos nos sentir culpado por nada.
  (C) A gente não deve nos sentir culpados por nada.
  (D) Nós não devemos se sentir culpados por nada.
  (E) Nós não devemos nos sentir culpados por nada.
```

## P6007-Q007
- recorte: `_banco/pendentes/anhembi/P6007-Q007.png`
- motivos: há texto depois das alternativas (“Feliz! Deitado no alto do carro de feno… com os br”): conferir se é desta questão

```
{{fonte:1}}

No poema, percebe-se uma reflexão de caráter
  (A) metalinguístico, porque o eu lírico se questiona a respeito da natureza daquilo que escreve.
  (B) memorialista, na medida em que o eu lírico narra os momentos felizes vivenciados por ele.
  (C) religioso, já que o eu lírico afirma que a felicidade resulta da crença em uma divindade.
  (D) pessimista, pois o eu lírico se recusa a crer que ideias felizes possam ser expressas verbalmente.
  (E) político, uma vez que o eu lírico critica o jogo de interesses inscrito nas relações interpessoais. Leia o poema de Mario Quintana para responder às questões de números **08** e **09**.
```

## P6007-Q011
- recorte: `_banco/pendentes/anhembi/P6007-Q011.png`
- motivos: há texto depois das alternativas (“Leia o texto para responder às questões de números”): conferir se é desta questão; texto curto solto junto da imagem (“(http://einformed.net)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(http://einformed.net)

{{fonte:1}}

According to the cartoon,
  (A) people, as a rule, are overstressed.
  (B) the solution proposed demands little effort.
  (C) the doctor is trying to promote a new medication.
  (D) patients should practice some physical activity.
  (E) health problems are a result of lifestyle.
```

## P6009-Q008
- recorte: `_banco/pendentes/anhembi/P6009-Q008.png`
- motivos: há texto depois das alternativas (“Leia o poema de Fernando Pessoa para responder às ”): conferir se é desta questão

```
 vinha preocupando o problema da minha estatura. Os anos passavam, e para cima eu não ia. Aos quinze, encalhei para sempre em um metro e quarenta e cinco.

Tinha apenas essa idade e altura, quando meus pais me largaram sozinho no mundo. Morreram quase ao mesmo tempo. E eu fiquei a pensar: como conciliar tão mesquinho tamanho com as exigências da vida moderna? Como enfrentar a luta? Ah! Por que não puxei a meu pai, tipo enorme?... Será que não sou filho dele?

Tive então que lutar dobradamente para compensar-me do que me faltava. Enquanto isso, homens altos e serenos passavam pela rua.

E dizer que éramos da mesma raça!...

Desde criança achava que devia ser bom parecer com eles. Perderia a leveza, é claro; mas ia ocupar todo o vão da porta, impor-me aos outros, olhar de cima.

Foi no jogo de *volley*, quando pulava para cortar a bola e recebia aplausos, que comecei a sentir os primeiros efeitos de viver nas alturas.

Até então admirava os gigantes que à tarde deslizavam pela calçada. Depois, quando perdi a esperança de crescer, tomei raiva deles.

{{fonte:1}}

Considere o emprego de “para” nas seguintes passagens do texto.

• Tive então que lutar dobradamente **para** compensar-me do que me faltava. (3<sup>o</sup> parágrafo)

• Foi no jogo de *volley*, quando pulava **para** cortar a bola e recebia aplausos, que comecei a sentir os primeiros efeitos de viver nas alturas. (6<u><sup>o</sup></u> parágrafo)

{{fonte:2}}

Em ambas as passagens, o termo “para” estabelece relação de
  (A) finalidade.
  (B) conformidade.
  (C) causa.
  (D) consequência.
  (E) proporção.
```

## P6011-Q060
- recorte: `_banco/pendentes/anhembi/P6011-Q060.png`
- motivos: há texto depois das alternativas (“**T 1** **exTo** Princesas da Disney são, há décad”): conferir se é desta questão

```
Em uma urna há 15 bolas grandes e 15 bolas pequenas, cada bola de uma cor, branca ou preta. As bolas de mes­ mo tamanho, independentemente das cores, possuem igual probabilidade de serem sorteadas, mas uma bola grande tem o triplo da probabilidade de ser sorteada em relação à bola pequena.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Dado que das 15 bolas grandes 9 são brancas e 6 são pretas, para que a probabilidade de sortear uma bola branca seja igual à de sortear uma bola preta, o número de bolas pretas pequenas deve ser igual a
  (A) 14.
  (B) 9.
  (C) 15.
  (D) 12.
  (E) 10. **redação**
```

## P6025-Q006
- recorte: `_banco/pendentes/anhembi/P6025-Q006.png`
- motivos: há texto depois das alternativas (“Leia o soneto do poeta parnasiano Olavo Bilac, par”): conferir se é desta questão

```
Exatamente.

— Aí o sapo olhou para trás e, já meio grogue, disse:

“Mas como, escorpião? Por que você está me matando, mesmo sabendo que assim morre também?” E o escorpião respondeu: “Ora, sapo. Me admira você. Você sabe que eu não posso contrariar minha natureza.” E os dois afundaram no rio.

— Que coisa. E a nossa história, igualzinha. Os diálogos,

tudo. Incrível!

Os dois estavam agora no meio do rio.

— Para nós, os sapos, a história mostra como os sapos

são progressistas e liberais, e acreditam na disposição de todos de se regenerarem. E como os escorpiões são irracionais, retrógrados e destrutivos.

— Veja você — disse o escorpião, filosoficamente — como

uma mesma história pode ter interpretações completamente diferentes... Para nós, os escorpiões, a história mostra como os sapos são ingênuos, e líricos, e se recusam a aprender com a experiência.

O sapo diminuiu suas braçadas, já prevendo o pior. Perguntou:

— E para vocês, os escorpiões, o gesto do escorpião

demonstra o quê?

— Autenticidade, apego a valores tradicionais e exemplar

coerência ideológica.

E deu uma ferroada na cabeça do sapo. O sapo olhou para trás e, já meio grogue, disse:

— Mas como, escorpião? E como fica a nossa aliança?  
— Nós combinamos que cada um mantinha a própria

identidade.

E os dois afundaram no rio.

{{fonte:1}}

{{img:1}}

“— Confere — disse o escorpião.” (11<sup>o</sup> parágrafo)

{{fonte:2}}

Ao se transpor esse trecho para o discurso indireto, a forma verbal resultante será:
  (A) tinha conferido.
  (B) estava conferido.
  (C) conferira.
  (D) conferiu.
  (E) conferia.
```

## P9970-Q005
- recorte: `_banco/pendentes/anhembi/P9970-Q005.png`
- motivos: há texto depois das alternativas (“Leia o trecho de um artigo de Fernando Reinach par”): conferir se é desta questão

```
Apesar das deturpações, com o

, os principais gêneros literários e a crítica fixaram uma fisionomia própria, afeiçoaram seus instrumentos, aprimoraram suas técnicas, revalorizaram o artesanato, consolidaram uma consciência crítica e profissional, incorporaram definitivamente a temática brasileira, emprestando ao conjunto da literatura uma autonomia estética e nacional e uma indisfarçável maioridade.

{{fonte:1}}

{{fonte:2}}

O termo que completa a lacuna é
  (A) Romantismo.
  (B) Arcadismo.
  (C) Naturalismo.
  (D) Modernismo.
  (E) Realismo.
```

## P9970-Q040
- recorte: `_banco/pendentes/anhembi/P9970-Q040.png`
- motivos: há texto depois das alternativas (“**T 1** **exTo** Estátuas de figuras ligadas de al”): conferir se é desta questão

```
Dois ímãs, A e B, de formatos e dimensões idênticos, sofrem rupturas das quais se obtêm dois pedaços de cada um deles.

Após a ruptura dos ímãs, verifica-se que entre as faces resultantes da fratura do ímã A ocorre atração, enquanto que entre as faces resultantes do ímã B ocorre repulsão, como mostra a figura.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

De acordo com esses resultados, os ímãs A e B poderiam encontrar-se magnetizados, entre outras possibilidades, como mostrado em:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) **redaçÃo**

{{img:6}}
```

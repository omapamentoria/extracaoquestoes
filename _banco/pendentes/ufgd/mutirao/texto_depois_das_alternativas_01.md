# Mutirão ufgd — texto depois das alternativas (4 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8731-Q002-ESP
- recorte: `_banco/pendentes/ufgd/P8731-Q002-ESP.png`
- motivos: há texto depois das alternativas (“**LEIA O TEXTO A SEGUIR PARA RESPONDER AS** **QUES”): conferir se é desta questão

```
Leia atentamente os seguintes períodos extraídos do texto.

[...] La adquisición de inteligencia depende de muchos factores, factores que conciernen no sólo al individuo, sino al ambiente en el que vive. (2º parágrafo).

[...] Y no está muy lejos el concepto que de ella se tiene en la actualidad. (3º parágrafo).

{{fonte:1}}

Sobre o uso de *muy* e *mucho* em espanhol, assinale a alternativa correta.
  (A) O adjetivo determinativo *mucho* é gramaticalmente uma apócope.
  (B) *Muy* é um advérbio de intensidade utilizado antes de substantivos, adjetivos, advérbio e locução adverbial.
  (C) A diferença entre o uso de *muy* e *mucho* é estabelecida pela função gramatical das palavras que os cercam.
  (D) De acordo com os períodos apresentados (2º e 3º parágrafos), é correto classificar as palavras sublinhadas *muchos* factores e *muy* lejos como adjetivo e locução adverbial, respectivamente.
  (E) *Mucho* é um adjetivo determinativo quantificador usado antes de substantivos e adjetivos e depois de verbos ou advérbios.
```

## P8731-Q005-ING
- recorte: `_banco/pendentes/ufgd/P8731-Q005-ING.png`
- motivos: há texto depois das alternativas (“**¿LA INTELIGENCIA, SE ADQUIERE O SE HEREDA?** Sup”): conferir se é desta questão

```
{{img:1}}

{{fonte:1}}

{{fonte:2}}

Which of the following best expresses the information presented in the cartoon above?
  (A) According to the cartoon, the character wanted to give the whole world to his lover, but his mind went blank.
  (B) According to the cartoon, the character decided to give up on writing a love letter because he realized that words could not represent totally his feelings.
  (C) According to the cartoon, it is very easy to forget words when you are writing a love letter to express your emotions.
  (D) According to the cartoon, the character decided to write a love letter but then he gave up on this activity because he realized that his typewriter had broken down.
  (E) According to the cartoon, the character decided to give up on his relationship because he could not remember the words to describe it. **LEIA O TEXTO A SEGUIR PARA RESPONDER AS QUESTÕES 1 E 2.**
```

## P8733-Q034
- recorte: `_banco/pendentes/ufgd/P8733-Q034.png`
- motivos: há texto depois das alternativas (“CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS QUESTÕES D”): conferir se é desta questão

```
No curta-metragem Meu Amigo Nietzsche, dirigido por Fáuston da Silva, o estudante Lucas, personagem principal da trama, experimenta o dilema de não ter um bom desempenho em leitura. De acordo com sua professora, caso não se esforce o suficiente, poderá “repetir o ano”. Sua trajetória de “fracasso” é interrompida após encontrar por acaso em um lixão um dos livros do filósofo alemão Friedrich Wilhelm Nietzsche, Assim falou Zaratustra (1883). Do mesmo modo que o personagem central da obra nietzscheana, Lucas vive a desconfiança daqueles que estão em seu entorno. Levando em consideração o curta, bem como os pressupostos da filosofia de Nietzsche e o título do livro, assinale a alternativa que expressa o sentido da principal descoberta de Lucas.
  (A) O reconhecimento do valor da leitura.
  (B) O questionamento dos valores socialmente instituídos.
  (C) A escola e os problemas de ensino-aprendizagem.
  (D) A importância dos valores familiares.
  (E) A relevância de ser reconhecido por seus professores e colegas de escola.
```

## P8735-Q052
- recorte: `_banco/pendentes/ufgd/P8735-Q052.png`
- motivos: há texto depois das alternativas (“MATEMÁTICA E SUAS TECNOLOGIAS QUESTÕES DE 53 A 60”): conferir se é desta questão

```
Observe os seguintes pares de compostos orgânicos.

{{img:1}}

Assinale a alternativa correta.
  (A) O par 1 é isômeros ópticos; o par 2 é compostos idênticos; e o par 3 é isômeros de função.
  (B) O par 1 é isômeros de posição; o par 2 é isômeros óticos; e o par 3 é enantiomêros.
  (C) O par 1 é isômeros de função; o par 2 é diastereoisômeros; e o par 3 é isômeros de posição.
  (D) O par 1 é isômeros de cadeia; o par 2 é compostos idênticos; e o par 3 é isômeros de função.
  (E) O par 1 é isômeros geométricos; o par 2 é isômeros de posição; e o par 3 é enantiômeros.
```

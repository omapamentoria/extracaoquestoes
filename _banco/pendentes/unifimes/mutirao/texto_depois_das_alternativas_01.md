# Mutirão unifimes — texto depois das alternativas (3 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unifimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7190-Q007
- recorte: `_banco/pendentes/unifimes/P7190-Q007.png`
- motivos: há texto depois das alternativas (“A minha mãe é a única que deve ter razão sobre ess”): conferir se é desta questão

```
Leia a tirinha de Fernando Gonsales para responder às questões **06** e **07**.

{{img:1}}

(www.niquel.com.br)

{{fonte:1}}

O termo “CARNATAL” é formado pelo mesmo processo que a palavra
  (A) aguardente.
  (B) empobrecer.
  (C) infelicidade.
  (D) micro-ondas.
  (E) folhagem. Leia o trecho do conto “As mãos dos pretos”, do escritor moçambicano Luís Bernardo Honwana, para responder às questões de **08** a **10**.
```

## P7215-Q001
- recorte: `_banco/pendentes/unifimes/P7215-Q001.png`
- motivos: há texto depois das alternativas (“Leia o poema de Manuel Bandeira para responder às ”): conferir se é desta questão

```
Examine a tirinha de Níquel Náusea, publicada em 09.06.2024 no perfil @depositodetirinhas, no Instagram, para responder à questão.

{{img:1}}

{{fonte:1}}

A interpretação da tirinha pode ser traduzida pelo seguinte dito popular:
  (A) Mentira tem perna curta.
  (B) Quem conta um conto aumenta um ponto.
  (C) As aparências enganam.
  (D) Para bom entendedor, meia palavra basta.
  (E) A pressa é a inimiga da perfeição.
```

## P7245-Q007
- recorte: `_banco/pendentes/unifimes/P7245-Q007.png`
- motivos: há texto depois das alternativas (“Leia um trecho da letra de canção “Samurai”, compo”): conferir se é desta questão

```
s do curral ou metia-se no mato, impaciente, enxotava os mosquitos sacudindo as orelhas murchas, agitando a cauda pelada e curta, grossa na base, cheia de roscas, semelhante a uma cauda de cascavel.

Então Fabiano resolveu matá-la. Foi buscar a espingarda de pederneira, lixou-a, limpou-a com o saca-trapo e fez tenção de carregá-la bem para a cachorra não sofrer muito.

[...]  
Ao chegar às catingueiras, modificou a pontaria e puxou o gatilho. A carga alcançou os quartos traseiros e inutilizou uma perna de Baleia, que se pôs a latir desesperadamente.

[...]  
5 Uma sede horrível queimava-lhe a garganta. Procurou ver as pernas e não as distinguiu: um nevoeiro impedia-lhe a visão. Pôs-se a latir e desejou morder Fabiano. Realmente não latia: uivava baixinho, e os uivos iam diminuindo, tornavam-se quase imperceptíveis.

[...]  
A tremura subia, deixava a barriga e chegava ao peito de Baleia. Do peito para trás era tudo insensibilidade e esquecimento. Mas o resto do corpo se arrepiava, espinhos de mandacaru penetravam na carne meio comida pela doença.

[...]  
Baleia queria dormir. Acordaria feliz, num mundo cheio de preás. E lamberia as mãos de Fabiano, um Fabiano enorme. As crianças se espojariam com ela, rolariam com ela num pátio enorme, num chiqueiro enorme. O mundo ficaria todo cheio de preás, gordos, enormes.

{{fonte:1}}

A oração “As chagas da boca e a inchação dos beiços dificultavam-lhe a comida e a bebida”, quando transposta para a voz passiva, assume a seguinte forma:
  (A) A comida e a bebida lhe são dificultadas pelas chagas da boca e pela inchação dos beiços.
  (B) A comida e a bebida lhe seriam dificultadas pelas chagas da boca e pela inchação dos beiços.
  (C) A comida e a bebida lhe eram dificultadas pelas chagas da boca e pela inchação dos beiços.
  (D) A comida e a bebida lhe foram dificultadas pelas chagas da boca e pela inchação dos beiços.
  (E) A comida e a bebida lhe serão dificultadas pelas chagas da boca e pela inchação dos beiços.
```

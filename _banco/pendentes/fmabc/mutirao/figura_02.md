# Mutirão fmabc — figura (20 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmabc.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6288-Q028
- recorte: `_banco/pendentes/fmabc/P6288-Q028.png`
- motivos: texto curto solto junto da imagem (“(https://www.publichealth.hscni.net)”): pode ser rótulo da figura — conferir

```
Read the poster used in a campaign by the Public Health Agency in Northern Ireland.

{{img:1}}

(https://www.publichealth.hscni.net)

The campaign aims to
  (A) show that adults should not smoke in non-smoking areas.
  (B) bring attention to effective tobacco cessation treatments.
  (C) raise awareness of the harmful effects of passive smoking.
  (D) explain that smoking while driving can lead to serious car accident injuries.
  (E) highlight that some types of antismoking ads may be more effective than others.
```

## P6288-Q039
- recorte: `_banco/pendentes/fmabc/P6288-Q039.png`
- motivos: texto curto solto junto da imagem (“(www.embrapa.br)”): pode ser rótulo da figura — conferir

```
A região conhecida como Matopiba, acrônimo criado com as iniciais dos Estados do Maranhão, Tocantins, Piauí e Bahia, é caracterizada pela expansão de uma fronteira agrícola identificada pelo emprego de tecnologias de alta produtividade inseridas a partir da segunda metade da década de 1980.

{{img:1}}

(www.embrapa.br)

A expansão da fronteira agrícola na região de Matopiba impacta majoritariamente o bioma
  (A) Cerrado.
  (B) Amazônico.
  (C) Pantanal.
  (D) Caatinga.
  (E) Pampa.
```

## P6288-Q044
- recorte: `_banco/pendentes/fmabc/P6288-Q044.png`
- motivos: texto curto solto junto da imagem (“(https://www.goconqr.com)”): pode ser rótulo da figura — conferir

```
O esquema mostra a passagem de determinado soluto através da membrana plasmática, pelo processo de difusão simples.

{{img:1}}

(https://www.goconqr.com)

O processo de difusão simples, essencial para a manutenção da homeostase de diversos sistemas fisiológicos humanos, ocorre intensamente
  (A) na hematose alveolar realizada pelo epitélio pulmonar.
  (B) na endocitose de partículas infecciosas promovida pelos macrófagos.
  (C) no bombeamento de íons pelas proteínas da membrana celular.
  (D) na propagação dos impulsos elétricos pelo neurônio.
  (E) no transporte de moléculas de glicose para dentro da célula.
```

## P6288-Q045
- recorte: `_banco/pendentes/fmabc/P6288-Q045.png`
- motivos: texto curto solto junto da imagem (“(https://midia.atp.usp.br)”): pode ser rótulo da figura — conferir

```
A figura ilustra uma das etapas do processo de divisão celular meiótica que ocorre nos animais.

{{img:1}}

(https://midia.atp.usp.br)

Os cromossomos presentes na figura indicam que a célula- -mãe que iniciou o processo de meiose apresentava ploidia
  (A) 2n = 2.
  (B) n = 4.
  (C) 2n = 8.
  (D) n = 2.
  (E) 2n = 4.
```

## P6288-Q047
- recorte: `_banco/pendentes/fmabc/P6288-Q047.png`
- motivos: texto curto solto junto da imagem (“(https://pt.wikipedia.org)”): pode ser rótulo da figura — conferir

```
A imagem mostra as anteras da flor de uma angiosperma.

{{img:1}}

(https://pt.wikipedia.org)

Localizadas na porção superior dos estames, as anteras são responsáveis pela formação
  (A) do saco embrionário e dos núcleos polares masculinos.
  (B) do estróbilo masculino, o esporófito reduzido.
  (C) dos anterozoides, os gametas masculinos flagelados.
  (D) dos esporos masculinos que geram os grãos de pólen.
  (E) dos soros masculinos que liberam os esporos.
```

## P6288-Q066
- recorte: `_banco/pendentes/fmabc/P6288-Q066.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
As substâncias são caracterizadas por suas propriedades específicas. A tabela apresenta propriedades de alguns líquidos em temperatura ambiente.

{{img:1}}

De acordo com os dados presentes na tabela, a ordem crescente de pressão máxima de vapor, a 20 ºC, dessas substâncias é:
  (A) benzeno, água, mercúrio e acetona.
  (B) água, acetona, benzeno e mercúrio.
  (C) mercúrio, água, benzeno e acetona.
  (D) acetona, mercúrio, água e benzeno.
  (E) acetona, benzeno, água e mercúrio.
```

## P6288-Q078
- recorte: `_banco/pendentes/fmabc/P6288-Q078.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

As circunferências C<sub>1</sub> e C<sub>2</sub> são concêntricas de raios 2 cm e centro das circunferências C<sub>1</sub> e C<sub>2</sub>, a distância entre os pon-

tos Q e R é
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P6288-Q080
- recorte: `_banco/pendentes/fmabc/P6288-Q080.png`
- motivos: figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A Ciência utiliza diversos méto”): conferir se é desta questão

```
Uma mesma atividade avaliativa foi realizada em duas turmas de determinado ano em uma mesma escola. Em cada turma, cada aluno recebeu uma nota inteira entre 0 e 4 pela atividade. As notas dos alunos da Turma A foram organizadas em um gráfico de barras, e as notas dos alunos da Turma B foram organizadas em uma tabela.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

Sabendo que a Turma B tem 20 alunos e que as médias das notas coincidiram nas duas turmas, o valor de y – x é
  (A) –3.
  (B) 1.
  (C) –1.
  (D) 0.
  (E) 3. **redação**
```

## P6290-Q001
- recorte: `_banco/pendentes/fmabc/P6290-Q001.png`
- motivos: texto curto solto junto da imagem (“O meme ironiza”): pode ser rótulo da figura — conferir

```
Examine o meme, publicado pelo perfil “Art Memes Central” no Instagram, em 27.05.2023.

{{img:1}}

O meme ironiza
  (A) aqueles que não se interessam por celulares.
  (B) aqueles que idolatram os celulares.
  (C) aqueles que dispõem de vários celulares.
  (D) aqueles que criticam os celulares.
  (E) aqueles que não dispõem de um celular.
```

## P6290-Q034
- recorte: `_banco/pendentes/fmabc/P6290-Q034.png`
- motivos: texto curto solto junto da imagem (“(www.bbc.co.uk)”): pode ser rótulo da figura — conferir

```
Examine a imagem que retrata o movimento Caras-pintadas ocorrido em 1992 no Brasil.

{{img:1}}

(www.bbc.co.uk)

A imagem relaciona-se
  (A) à luta pelo fim da intervenção dos militares nas universidades públicas do país.
  (B) ao protesto estudantil contra a lei de remessa de lucros das empresas para o exterior.
  (C) à mobilização popular contra o confisco de propriedades pelo governo federal.
  (D) à insatisfação da população com os escândalos de corrupção do governo federal.
  (E) ao apoio dos manifestantes à reforma educacional defendida pelos partidos de oposição.
```

## P6290-Q036
- recorte: `_banco/pendentes/fmabc/P6290-Q036.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Examine a tabela com dados do Censo Demográfico do Brasil 2022.

{{img:1}}

{{fonte:1}}

Considerando as características da urbanização brasileira, os dados da tabela evidenciam
  (A) o aumento da relevância, neste século, de cidades pequenas.
  (B) a tendência histórica de concentração populacional em centros locais.
  (C) a concentração populacional em cidades pequenas e médias.
  (D) a uniformidade demográfica das principais regiões metropolitanas.
  (E) a concentração da população em metrópoles globais e nacionais.
```

## P6290-Q044
- recorte: `_banco/pendentes/fmabc/P6290-Q044.png`
- motivos: texto curto solto junto da imagem (“(www.epsjv.fiocruz.br)”): pode ser rótulo da figura — conferir

```
A figura ilustra um vírus envelopado, ou seja, caracterizado pela presença de um envoltório externo ao capsídeo.

{{img:1}}

(www.epsjv.fiocruz.br)

As espículas que constituem o envelope do vírus
  (A) atuam como enzimas catalizadoras do processo de multiplicação viral.
  (B) são responsáveis pela etapa de adsorção viral nas células alvos.
  (C) indicam que o vírus está em processo de replicação.
  (D) são sintetizadas internamente, no capsídeo, a partir do DNA.
  (E) caracterizam um vírus no início do ciclo lisogênico.
```

## P6290-Q045
- recorte: `_banco/pendentes/fmabc/P6290-Q045.png`
- motivos: texto curto solto junto da imagem (“(www.bbc.com)”): pode ser rótulo da figura — conferir

```
A imagem mostra a cópula de duas minhocas.

{{img:1}}

(www.bbc.com)

As inúmeras definições relacionadas aos tipos de reprodução realizados pelos animais refletem a diversidade de processos biológicos existentes já descrita. A cópula ilustrada pela imagem refere-se à
  (A) troca de gametas em animais hermafroditas.
  (B) fecundação externa em animais assexuados.
  (C) reprodução assexuada em animais monoicos.
  (D) fecundação interna em animais com sexos separados.
  (E) reprodução sexuada em animais dioicos.
```

## P6290-Q053
- recorte: `_banco/pendentes/fmabc/P6290-Q053.png`
- motivos: texto curto solto junto da imagem (“(https://mundoeducacao.uol.com.br)”): pode ser rótulo da figura — conferir

```
Na imagem, veem-se várias bolas de sinuca coloridas, a mão de um jogador e um taco. Considere que esse jogador deu uma tacada na bola branca que, em seguida, colidiu com a bola vermelha.

{{img:1}}

(https://mundoeducacao.uol.com.br)

Na primeira colisão, entre o taco e a bola branca, uma força aplicada pela mão do jogador sobre o taco o manteve parado, imediatamente após a colisão. Na segunda colisão, entre as bolas branca e vermelha, a resultante das forças externas ao sistema formado por essas duas bolas era nula. A respeito dessas colisões:
  (A) na segunda colisão, a quantidade de movimento do sistema bola branca + bola vermelha aumentou.
  (B) nas duas colisões, as quantidades de movimento dos sistemas taco + bola branca e bola branca + bola vermelha se conservaram.
  (C) na segunda colisão, a quantidade de movimento do sistema bola branca + bola vermelha se conservou.
  (D) na primeira colisão, a quantidade de movimento do sistema taco + bola branca se conservou.
  (E) nas duas colisões, as quantidades de movimento dos sistemas taco + bola branca e bola branca + bola vermelha não se conservaram.
```

## P6290-Q067
- recorte: `_banco/pendentes/fmabc/P6290-Q067.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A adição de um soluto não volátil a um solvente altera as propriedades do solvente, tais como pressão de vapor, temperatura de ebulição e temperatura de congelamento. Essas alterações são proporcionais à concentração das espécies em solução e independem da natureza dessas espécies. Considere as soluções da tabela, obtidas pela dissolução de cada um dos solutos em água.

{{img:1}}

Apresenta a menor pressão de vapor a solução
  (A) 5.
  (B) 2.
  (C) 4.
  (D) 1.
  (E) 3.
```

## P6293-Q051
- recorte: `_banco/pendentes/fmabc/P6293-Q051.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Em atletismo, na prova de arremesso de peso, o atleta deve lançar obliquamente uma esfera metálica posicionando-a próxima do ombro e apenas empurrando-a, sem girar o corpo. A esfera lançada descreve, então, um movimento curvilíneo, subindo em movimento retardado e descendo em movimento acelerado, conforme a figura.

{{img:1}}

*fora de escala*

{{fonte:1}}

Desprezando a resistência do ar, desde o instante em que a esfera perde contato com a mão do atleta até o instante imediatamente antes de a esfera tocar o solo, sobre a esfera
  (A) atuam duas forças, e a aceleração vetorial da esfera é vertical para baixo, na subida e na descida.
  (B) só atua uma força, e a aceleração vetorial da esfera é vertical para baixo, na subida, e vertical para cima, na descida.
  (C) só atua uma força, e a aceleração vetorial da esfera é vertical para baixo, na subida e na descida.
  (D) só atua uma força, e a aceleração vetorial da esfera é vertical para cima, na subida, e vertical para baixo, na descida.
  (E) atuam duas forças, e a aceleração vetorial da esfera é vertical para cima, na subida, e vertical para baixo, na descida.
```

## P6293-Q053
- recorte: `_banco/pendentes/fmabc/P6293-Q053.png`
- motivos: texto curto solto junto da imagem (“Esquerda Direita”): pode ser rótulo da figura — conferir

```
A figura mostra um mesmo corpo, apoiado sobre uma superfície plana e horizontal, em três situações diferentes.

{{img:1}}

Esquerda Direita

Considerando que, nessas três situações, as forças indicadas são as únicas forças que atuam nesse corpo na direção horizontal e que cada situação representa o corpo em determinado instante de tempo, esse corpo pode estar se movimentando para a esquerda
  (A) nas três situações.
  (B) na situação 1, apenas.
  (C) nas situações 1 e 2, apenas.
  (D) nas situações 1 e 3, apenas.
  (E) nas situações 2 e 3, apenas.
```

## P6293-Q068
- recorte: `_banco/pendentes/fmabc/P6293-Q068.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
O aparelho em que ocorre uma reação de oxirredução, o qual produz corrente elétrica, recebe o nome de pilha eletroquímica.

Considere na tabela as semirreações designadas pelos números 1, 2, 3 e 4 e os potenciais padrão de redução dos pares de quatro metais M imersos em soluções 1 mol/L de seus respectivos íons M<sup>n+</sup>, medidos a 25 ºC.

{{img:1}}

Os números das duas semirreações que podem ser empregadas na montagem de uma pilha eletroquímica com maior diferença de potencial são:
  (A) 1 e 3.
  (B) 2 e 3.
  (C) 2 e 4.
  (D) 1 e 4.
  (E) 3 e 4.
```

## P6293-Q078
- recorte: `_banco/pendentes/fmabc/P6293-Q078.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Um sólido no formato de um cilindro circular reto, com altura (H) medindo o triplo do raio (R) da base, foi seccionado ao meio, perpendicularmente à base, conforme mostra a figura.

{{img:1}}

*fora de escala*

Se a área da secção é 54 cm<sup>2</sup>, o volume inicial desse cilindro era
  (A) 64π cm<sup>3</sup>.
  (B) 108π cm<sup>3</sup>.
  (C) 216π cm<sup>3</sup>.
  (D) 81π cm<sup>3</sup>.
  (E) 324π cm<sup>3</sup>.
```

## P6293-Q080
- recorte: `_banco/pendentes/fmabc/P6293-Q080.png`
- motivos: figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** O número de casos de ansiedade en”): conferir se é desta questão

```
A tabela mostra o número de gols marcados por um time em 6 das 7 primeiras partidas de um campeonato.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Sabendo que a mediana do número de gols marcados é igual à média do número de gols por partida, o número de gols marcados na 2<u><sup>a</sup></u> partida foi
  (A) 5.
  (B) 2.
  (C) 6.
  (D) 3.
  (E) 4.  
**REDAÇÃO**
```

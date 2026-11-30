# Mutirão famerp — figura (30 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7801-Q016
- recorte: `_banco/pendentes/famerp/P7801-Q016.png`
- motivos: texto curto solto junto da imagem (“(www.downsyndromeaction.org)”): pode ser rótulo da figura — conferir

```
Analise a figura, que mostra o cariótipo de uma pessoa.

{{img:1}}

(www.downsyndromeaction.org)

Considerando apenas o cariótipo obtido, é correto afirmar que a análise corresponde a
  (A) um homem com uma triploidia.
  (B) um homem com uma aneuploidia.
  (C) uma mulher com uma trissomia.
  (D) um homem com uma monossomia.
  (E) uma mulher com uma poliploidia.
```

## P7801-Q029
- recorte: `_banco/pendentes/famerp/P7801-Q029.png`
- motivos: texto curto solto junto da imagem (“(www.abrasco.org.br)”): pode ser rótulo da figura — conferir

```
Analise a charge.

{{img:1}}

(www.abrasco.org.br)

A charge ironiza
  (A) a tentativa de produzir alternativas ao uso de herbicidas na produção agrícola.
  (B) a baixa exigência de equipamentos de proteção individual para manipular a produção agrícola.
  (C) o manejo retrógrado estipulado pelos órgãos de controle do setor agrícola.
  (D) o uso exacerbado de defensivos agrícolas no modelo de agricultura contemporâneo.
  (E) o comprometimento da produção agrícola pela resistência ao uso de insumos agrícolas.
```

## P7801-Q059
- recorte: `_banco/pendentes/famerp/P7801-Q059.png`
- motivos: texto curto solto junto da imagem (“(www.emsintese.com.br)”): pode ser rótulo da figura — conferir

```
A imagem mostra o resultado de um experimento conhecido como “árvore de prata”, em que fios de cobre retorcidos em formato de árvore são imersos em uma solução aquosa de nitrato de prata.

{{img:1}}

(www.emsintese.com.br)

Nesse experimento, ocorre uma reação de oxirredução, na qual
  (A) átomos de cobre se reduzem.
  (B) íons de cobre se reduzem.
  (C) íons nitrato se oxidam.
  (D) íons de prata se reduzem.
  (E) átomos de prata se oxidam.
```

## P7805-Q026
- recorte: `_banco/pendentes/famerp/P7805-Q026.png`
- motivos: texto curto solto junto da imagem (“Gradiente térmico”): pode ser rótulo da figura — conferir

```
Gradiente térmico

{{img:1}}

{{fonte:1}}

O gradiente térmico ilustrado na imagem é explicado pela
  (A) absorção da radiação solar na superfície, que compensa a falta de capacidade da atmosfera de absorver calor.
  (B) orientação das vertentes, que demonstra diferenças provocadas pela incidência irregular dos raios solares.
  (C) rarefação do ar em altitude, que compromete a capacidade da atmosfera de conservar calor.
  (D) dificuldade de circulação do ar em superfície, que indica a plena atuação de massas de ar dissipando o calor em altitude.
  (E) zona de baixa pressão em altitude, que dificulta a chegada de ventos quentes às camadas mais altas da atmosfera.
```

## P7810-Q028
- recorte: `_banco/pendentes/famerp/P7810-Q028.png`
- motivos: texto curto solto junto da imagem (“(http://bernardoschmidt.blogspot.com.br)”): pode ser rótulo da figura — conferir

```
Observe o cartaz de propaganda do Partido Democrático de São Paulo para as eleições legislativas de 1927.

{{img:1}}

(http://bernardoschmidt.blogspot.com.br)

Considerando a imagem e os conhecimentos sobre a história política da época, pode-se concluir que esse Partido
  (A) denunciava o controle político dos votantes favorecido pelo voto a descoberto.
  (B) condenava as eleições regulares de representantes políticos na Primeira República.
  (C) criticava o domínio do poder federal por políticos de São Paulo e de Minas Gerais.
  (D) expunha a facilidade de manipulação de analfabetos pela classe política dominante.
  (E) reivindicava a liberdade de imprensa como condição necessária à democracia.
```

## P7810-Q046
- recorte: `_banco/pendentes/famerp/P7810-Q046.png`
- motivos: texto curto solto junto da imagem (“(www.microscopy-uk.org.uk)”): pode ser rótulo da figura — conferir

```
Analise a ampliação de uma imagem em escala microscópica.

{{img:1}}

(www.microscopy-uk.org.uk)

Observa-se na imagem parte do tecido proveniente de uma árvore do grupo angiosperma, contendo duas estruturas em evidência. Em uma árvore adulta, tais estruturas são encontradas
  (A) principalmente no caule, e sua função é reter a água.
  (B) principalmente nas folhas, e sua função é realizar a transpiração.
  (C) em toda a árvore, e sua função é realizar as trocas gasosas.
  (D) principalmente na raiz e no caule, e sua função é secretar hormônios.
  (E) na região pilífera da raiz, e sua função é realizar a absorção de água e sais.
```

## P7810-Q068
- recorte: `_banco/pendentes/famerp/P7810-Q068.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A tabela mostra a classificação das ondas eletromagnéticas em função das suas frequências.

{{img:1}}

{{fonte:1}}

Considere que as ondas eletromagnéticas se propagam pelo ar com velocidade 3,0 × 10<sup>8</sup> m/s aproximadamente e que um radar emite ondas eletromagnéticas de comprimento 2,0 cm. As ondas emitidas por esse radar são
  (A) micro-ondas.
  (B) infravermelho.
  (C) ultravioleta.
  (D) ondas de rádio.
  (E) raios X.
```

## P7815-Q030
- recorte: `_banco/pendentes/famerp/P7815-Q030.png`
- motivos: texto curto solto junto da imagem (“(http://g1.globo.com)”): pode ser rótulo da figura — conferir

```
Observe as fotos, respectivamente de 1961 e de 1989.

{{img:1}}

(http://g1.globo.com)

As imagens podem ser utilizadas para
  (A) demostrar a destruição provocada pela Segunda Guerra Mundial.
  (B) simbolizar o acirramento e o fim da Guerra Fria.
  (C) expor as tensões entre civis e militares no Maio de 1968 francês.
  (D) confirmar a política segregacionista e racista do nazismo.
  (E) contrapor a ordem no mundo socialista à desordem do capitalismo.
```

## P7815-Q031
- recorte: `_banco/pendentes/famerp/P7815-Q031.png`
- motivos: texto curto solto junto da imagem (“(https://earthdata.nasa.gov)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://earthdata.nasa.gov)

O furacão é um sistema circular que se estende a alturas de 12 km a 14 km formando uma coluna elevada de ar em espiral. Um furacão como o da imagem ocorre
  (A) no hemisfério sul em uma superfície oceânica aquecida a cerca de 27 ºC.
  (B) no hemisfério sul em uma superfície oceânica fria a cerca de 17 ºC.
  (C) na linha do equador em uma superfície oceânica aquecida a cerca de 27 ºC.
  (D) no hemisfério norte em uma superfície oceânica fria a cerca de 17 ºC.
  (E) no hemisfério norte em uma superfície oceânica aquecida a cerca de 27 ºC.
```

## P7815-Q032
- recorte: `_banco/pendentes/famerp/P7815-Q032.png`
- motivos: texto curto solto junto da imagem (“Projeção de Robinson”): pode ser rótulo da figura — conferir

```
{{img:1}}

Projeção de Robinson

{{fonte:1}}

A projeção cartográfica de Robinson é uma das mais conhecidas do mundo. Elaborada na década de 1960, essa projeção é classificada como
  (A) afilática, com meridianos em elipse e paralelos retos.
  (B) policônica, com meridianos e paralelos em elipse.
  (C) equivalente, com meridianos e paralelos retos.
  (D) conforme, com meridianos em elipse e paralelos retos.
  (E) equidistante, com meridianos em elipse e paralelos retos.
```

## P7815-Q049
- recorte: `_banco/pendentes/famerp/P7815-Q049.png`
- motivos: texto curto solto junto da imagem (“(http://theorderoftime.org)”): pode ser rótulo da figura — conferir

```
A figura representa o código genético e deve ser lida do centro para a periferia. Cada base nitrogenada indicada no centro do disco corresponde à primeira base do códon.

{{img:1}}

(http://theorderoftime.org)

Suponha que três RNAt com os anticódons UGC, CAC e GUC tenham sido utilizados, nessa ordem, na síntese de um peptídeo. Segundo a figura do código genético, a sequência de aminoácidos que irá compor esse peptídeo e a sequência de bases nitrogenadas do gene expresso são, respectivamente,
  (A) Cis – His – Val e ACGGTGCAG.
  (B) Met – Ser – Val e ACGGUGGUG.
  (C) Tre – Val – Glu e ACGGTGCAG.
  (D) Cis – His – Leu e AGCCACCTC.
  (E) Tre – Val – Gln e TGCCACGTC.
```

## P7815-Q053
- recorte: `_banco/pendentes/famerp/P7815-Q053.png`
- motivos: texto curto solto junto da imagem (“Acetato de etila”): pode ser rótulo da figura — conferir

```
Umectantes são substâncias que apresentam grande afinidade por moléculas de água e, por isso, têm a propriedade de manter a umidade dos materiais, sendo adicionados a bolos, bolachas, panetones e outros alimentos. A tabela a seguir apresenta algumas substâncias utilizadas na preparação de alimentos.

{{img:1}}

NaCℓ  
Cloreto de sódio

Bicarbonato de sódio  
NaHCO<sub>3</sub>

Glicerina

Benzoato de sódio

Acetato de etila

{{img:2}}

A substância presente na tabela que possui composição adequada para atuar como umectante é
  (A) a glicerina.
  (B) o acetato de etila.
  (C) o cloreto de sódio.
  (D) o benzoato de sódio.
  (E) o bicarbonato de sódio.
```

## P7815-Q066
- recorte: `_banco/pendentes/famerp/P7815-Q066.png`
- motivos: texto curto solto junto da imagem (“(www.engenhariaeconstrucao.com)”): pode ser rótulo da figura — conferir

```
Na ponte Rio-Niterói há aberturas, chamadas juntas de dilatação, que têm a função de acomodar a movimentação das estruturas devido às variações de temperatura.

{{img:1}}

(www.engenhariaeconstrucao.com)

De acordo com a empresa que administra a ponte, no trecho sobre a Baía de Guanabara as juntas de dilatação existem a cada 400 m, com cerca de 12 cm de abertura quando a temperatura está a 25 ºC.

Sabendo que o coeficiente de dilatação linear do material que compõe a estrutura da ponte é 1,2 × 10<sup>–</sup><sup>5</sup> ºC<sup>–</sup><sup>1</sup>, a máxima temperatura que o trecho da ponte sobre a Baía de Guanabara pode atingir, sem que suas partes se comprimam umas contra as outras, é
  (A) 65 ºC.
  (B) 50 ºC.
  (C) 45 ºC.
  (D) 55 ºC.
  (E) 70 ºC.
```

## P7815-Q069
- recorte: `_banco/pendentes/famerp/P7815-Q069.png`
- motivos: texto curto solto junto da imagem (“(www.mundodasluminarias.com.br)”): pode ser rótulo da figura — conferir

```
A fotografia mostra um lustre que funciona com 21 lâmpadas idênticas, de valores nominais 40 W – 120 V, associadas em paralelo.

{{img:1}}

(www.mundodasluminarias.com.br)

Ao ser ligado a uma diferença de potencial de 120 V e com suas 21 lâmpadas acesas, esse lustre é percorrido por uma corrente elétrica de intensidade
  (A) 3,0 A.
  (B) 14 A.
  (C) 7,0 A.
  (D) 21 A.
  (E) 63 A.
```

## P7821-Q001
- recorte: `_banco/pendentes/famerp/P7821-Q001.png`
- motivos: texto curto solto junto da imagem (“(www.folha.uol.com.br)”): pode ser rótulo da figura — conferir

```
Considere a tirinha *Garfield*, de Jim Davis.

{{img:1}}

(www.folha.uol.com.br)

O pronome “este”, no terceiro quadrinho,
  (A) refere-se ao presente do personagem, em que não há diversão.
  (B) retoma o sentido das palavras “o mundo”.
  (C) refere-se ao período em que o mundo diverte o personagem.
  (D) aponta para um momento em que o desejo do personagem se realizaria.
  (E) retoma o sentido da frase “o mundo existe para me divertir”.
```

## P7821-Q053
- recorte: `_banco/pendentes/famerp/P7821-Q053.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Considere a tabela, que apresenta propriedades físicas das substâncias I, II, III e IV.

{{img:1}}

A natureza iônica é observada somente
  (A) na substância II.
  (B) nas substâncias III e IV.
  (C) na substância I.
  (D) nas substâncias I e II.
  (E) nas substâncias II e III.
```

## P7821-Q062
- recorte: `_banco/pendentes/famerp/P7821-Q062.png`
- motivos: texto curto solto junto da imagem (“(https://brasilescola.uol.com.br.)”): pode ser rótulo da figura — conferir

```
Em um local em que a aceleração gravitacional vale 10 m/s<sup>2</sup>, uma pessoa eleva um objeto de peso 400 N por meio de uma roldana fixa, conforme mostra a figura, utilizando uma corda que suporta, no máximo, uma tração igual a 520 N.

{{img:1}}

(https://brasilescola.uol.com.br.)

A máxima aceleração que a pessoa pode imprimir ao objeto durante a subida, sem que a corda se rompa, é
  (A) 6,0 m/s<sup>2</sup>.
  (B) 13 m/s<sup>2</sup>.
  (C) 8,0 m/s<sup>2</sup>.
  (D) 2,0 m/s<sup>2</sup>.
  (E) 3,0 m/s<sup>2</sup>.
```

## P7821-Q067
- recorte: `_banco/pendentes/famerp/P7821-Q067.png`
- motivos: texto curto solto junto da imagem (“(www.correiobraziliense.com.br.)”): pode ser rótulo da figura — conferir

```
No dia 20 de junho de 1969, o ser humano caminhou pela primeira vez na superfície lunar. Em uma das fotos registradas nesse dia pode-se ver uma imagem direita e menor formada pela superfície convexa do visor do capacete do astronauta Edwin Aldrin, que funciona como um espelho.

{{img:1}}

(www.correiobraziliense.com.br.)

Essa imagem é
  (A) real e o objeto se encontra além do centro de curvatura do espelho.
  (B) virtual e independe da localização do objeto.
  (C) virtual e o objeto se encontra entre o espelho e seu foco principal.
  (D) real e o objeto se encontra entre o espelho e seu foco principal.
  (E) real e independe da localização do objeto.
```

## P7821-Q068
- recorte: `_banco/pendentes/famerp/P7821-Q068.png`
- motivos: texto curto solto junto da imagem (“(https://cidadeazulnoticias.com.br.)”): pode ser rótulo da figura — conferir

```
Nos equipamentos eletrônicos que emitem ondas sonoras, geralmente, há um dispositivo que permite controlar o volume do som.

{{img:1}}

(https://cidadeazulnoticias.com.br.)

Quando mudamos o volume do som, necessariamente, altera-se, na onda sonora emitida,
  (A) o período.
  (B) o comprimento de onda.
  (C) a frequência.
  (D) o timbre.
  (E) a amplitude.
```

## P7821-Q079
- recorte: `_banco/pendentes/famerp/P7821-Q079.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

A figura indica o retângulo FAME e o losango MERP desenhados, respectivamente, em uma parede e no chão a ela
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7825-Q018
- recorte: `_banco/pendentes/famerp/P7825-Q018.png`
- motivos: texto curto solto junto da imagem (“(https://group.bnpparibas)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://group.bnpparibas)

This campaign is mainly
  (A) promising better skills, talents and creativity for females.
  (B) promoting conditions to prevent women harassment.
  (C) raising awareness about gender equality.
  (D) fighting for more flexible working conditions for women.
  (E) calling for collective action to fight discrimination at work.
```

## P7825-Q051
- recorte: `_banco/pendentes/famerp/P7825-Q051.png`
- motivos: texto curto solto junto da imagem (“(www.fart-neon.com)”): pode ser rótulo da figura — conferir

```
Lâmpadas de neon são tubos contendo gases rarefeitos submetidos a uma diferença de potencial. Quando elétrons percorrem o tubo, colidem com as moléculas do gás e emitem luz com cor característica do elemento químico, conforme ilustra a figura.

{{img:1}}

(www.fart-neon.com)

A natureza da luz emitida pelas lâmpadas de neon pode ser explicada pelos modelos atômicos de
  (A) Rutherford e Bohr.
  (B) Dalton e Rutherford.
  (C) Bohr e Dalton.
  (D) Dalton e Thomson.
  (E) Thomson e Bohr.
```

## P7825-Q068
- recorte: `_banco/pendentes/famerp/P7825-Q068.png`
- motivos: texto curto solto junto da imagem (“(www.himaculada.com.br.)”): pode ser rótulo da figura — conferir

```
A imagem mostra a onda obtida em um eletrocardiograma.

{{img:1}}

(www.himaculada.com.br.)

Sabendo que o intervalo de tempo entre o primeiro e o quarto pico é igual a 2,4 segundos, o período e a frequência da onda do eletrocardiograma são, respectivamente,
  (A) 0,8 s e 1,25 Hz.
  (B) 0,6 s e 72 Hz.
  (C) 0,6 s e 36 Hz.
  (D) 0,8 s e 72 Hz.
  (E) 0,6 s e 1,67 Hz.
```

## P7829-Q020
- recorte: `_banco/pendentes/famerp/P7829-Q020.png`
- motivos: texto curto solto junto da imagem (“(https://www.gocomics.com)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://www.gocomics.com)

As falas do homem de azul podem ser associadas ao seguinte provérbio:
  (A) “Better late than never.”
  (B) “Don’t judge a book by its cover.”
  (C) “The early bird catches the worm.”
  (D) “All that glitters is not gold.”
  (E) “Do as I say, not as I do.”
```

## P7829-Q028
- recorte: `_banco/pendentes/famerp/P7829-Q028.png`
- motivos: texto curto solto junto da imagem (“(https://enciclopedia.itaucultural.org.b”): pode ser rótulo da figura — conferir

```
Observe a charge de Henfil, publicada em 1984.

{{img:1}}

(https://enciclopedia.itaucultural.org.br)

Relacionando-se a charge, publicada durante a campanha *Diretas Já!*, com a conjuntura política daquele ano, observa-se
  (A) o contraste entre as reivindicações populares e a decisão do poder judiciário de proibir as eleições diretas.
  (B) o contraponto entre os movimentos de mobilização popular e a estratégia gradual de redemocratização empregada pelo governo.
  (C) a falta de unidade da mobilização pelas Diretas, que era capitaneada por partidos políticos antagônicos entre si.
  (D) o predomínio do poder legislativo, que monopolizava as decisões e as escolhas políticas durante o período ditatorial.
  (E) a violência da repressão policial, que impediu a realização de grandes comícios e ações em defesa das eleições diretas.
```

## P7829-Q077
- recorte: `_banco/pendentes/famerp/P7829-Q077.png`
- motivos: texto curto solto junto da imagem (“\(\overrightarrow{Q}\)”): pode ser rótulo da figura — conferir

```
O diagrama retrata 13 ruas de mão única, com sentido de tráfego indicado pelas setas, conectando pontos P e Q de uma cidade.

{{img:1}}

\(\overrightarrow{Q}\)

De acordo com esse diagrama, o número de trajetos diferentes para ir do ponto P ao ponto Q é igual a
  (A) 8.
  (B) 10.
  (C) 6.
  (D) 9.
  (E) 7.
```

## P7837-Q018
- recorte: `_banco/pendentes/famerp/P7837-Q018.png`
- motivos: figura na pág. 6 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“(www.gocomics.com)”): conferir se é desta questão

```
No trecho do pôster “That is, until I became one of them”, o termo sublinhado refere-se
  (A) às pessoas que discriminam aqueles que têm alergias alimentares.
  (B) às pessoas com alergias alimentares.
  (C) aos pais de pessoas com alergias alimentares.
  (D) às pessoas que não fazem tratamento para alergias alimentares.
  (E) aos filhos de pessoas com alergias alimentares. Leia a tirinha do cartunista Jim Davis para responder às questões **19** e **20**.
```

## P7837-Q022
- recorte: `_banco/pendentes/famerp/P7837-Q022.png`
- motivos: texto curto solto junto da imagem (“(https://catalogo.michelangelocapelasist”): pode ser rótulo da figura — conferir

```
Analise a escultura Pietà, realizada por Michelângelo nos últimos anos do século XV.

{{img:1}}

(https://catalogo.michelangelocapelasistina.com.br)

A escultura expressa princípios artísticos
  (A) da iconografia medieval, com o enaltecimento da força política do cristianismo romano.
  (B) da arte bizantina, com a simbolização da confiança humana nos desígnios do Criador.
  (C) do barroco, com o claro exagero na expressão de sofrimento no rosto das figuras sagradas.
  (D) do humanismo, com a representação de uma cena do cotidiano urbano.
  (E) do renascimento cultural, com o cuidadoso detalhamento da anatomia humana.
```

## P7837-Q048
- recorte: `_banco/pendentes/famerp/P7837-Q048.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Em moscas-das-frutas (*Drosophila melanogaster*), a cor cinza do corpo do inseto é determinada pelo alelo dominante *P*, e a cor preta pelo alelo recessivo *p*. A forma normal das asas da mosca é determinada pelo alelo dominante *V*, e as asas vestigiais pelo alelo recessivo *v*. Realizou-se um experimento em que fêmeas duplo-heterozigotas foram cruzadas com machos de corpo preto e asas vestigiais. A tabela mostra os resultados desses cruzamentos.

{{img:1}}

Moscas pretas  
42%  
com asas vestigiais

Moscas cinzas  
8%  
com asas vestigiais

Moscas pretas  
8%  
com asas normais

Diante desses resultados, conclui-se que:
  (A) os alelos *P* e *V* distam 16 unidades de recombinação um do outro.
  (B) a fêmea produziu 8% de óvulos contendo os alelos recessivos *p* e *v*.
  (C) os alelos recessivos *p* e *v* estão presentes em um mesmo óvulo recombinante.
  (D) o macho produziu 16% de espermatozoides contendo os alelos *P* e *v*.
  (E) os alelos *P* e *V* segregam-se independentemente durante a meiose.
```

## P7837-Q051
- recorte: `_banco/pendentes/famerp/P7837-Q051.png`
- motivos: texto curto solto junto da imagem (“(www.purizon.com.br)”): pode ser rótulo da figura — conferir

```
A imagem mostra a formação de água líquida por meio de duas mudanças de estado físico distintas:

Mudança 1 – água formada na superfície externa de um copo.

Mudança 2 – água proveniente do derretimento de gelo.

{{img:1}}

(www.purizon.com.br)

De acordo com as informações fornecidas, afirma-se que nas mudanças citadas ocorre
  (A) liquefação em 1 e em 2; um processo exotérmico.
  (B) condensação em 1 e fusão em 2; e ambos os processos são exotérmicos.
  (C) sublimação em 1 e liquefação em 2; e ambos os processos são exotérmicos.
  (D) condensação e processo exotérmico em 1; fusão e processo endotérmico em 2.
  (E) liquefação e processo endotérmico em 1; fusão e processo exotérmico em 2.
```

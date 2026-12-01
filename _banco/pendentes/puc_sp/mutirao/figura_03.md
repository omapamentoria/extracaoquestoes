# Mutirão puc_sp — figura (30 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_sp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7003-Q016
- recorte: `_banco/pendentes/puc_sp/P7003-Q016.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“Fonte: <https://pt.depositphotos.com/vec”): pode ser rótulo da figura — conferir; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
Uma garotinha está brincando de pular na cama

{{img:1}}

Fonte: <https://pt.depositphotos.com/vector-images/trampolim.html> (editado)

```

## P7003-Q018
- recorte: `_banco/pendentes/puc_sp/P7003-Q018.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
**Determine os valores aproximados para os coeficientes de atrito estático entre as superfícies dos blocos**

{{img:1}}

**μ**  
**μ A e B, representado por 1, e entre as superfícies do bloco B e do plano inclinado, representado por 2, respectivamente, para que não haja qualquer movimento relativo entre os blocos e entre eles e o plano inclinado**. Considere ideais a polia e o fio que une os blocos B e C**.**
  (A) 0,56 e 0,83
  (B) 0,63 e 0,50
  (C) 0,50 e 0,63
  (D) 0,56 e 0,93 **Química**

Fonte: Adaptada de <http://www.quimicatual.com.br>

{{img:2}}
```

## P7003-Q020
- recorte: `_banco/pendentes/puc_sp/P7003-Q020.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

O Tamiflu ou fosfato de oseltamivir, utilizado para
  (A) é um composto aromático.
  (B) possui apenas carbonos secundários e terciários.
  (C) possui cadeia carbônica homocíclica.
  (D) possui cadeia carbônica ramificada.
```

## P7003-Q029
- recorte: `_banco/pendentes/puc_sp/P7003-Q029.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

{{fonte:1}}

Leia atentamente o texto a seguir
  (A) ocorre em estados das regiões sul e sudeste do Brasil.
  (B) atinge porte arbóreo na fase adulta.
  (C) é uma planta capaz de produzir frutos.
  (D) cresce em regiões com altitude acima de 900 metros.
```

## P7003-Q032
- recorte: `_banco/pendentes/puc_sp/P7003-Q032.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

A fibrose cística é uma doença hereditária em uma proteína de membrana (CFTR), responsável,
  (A) pobre em cloreto, em relação ao meio extracelular.
  (B) isotônico, em relação ao meio extracelular.
  (C) hipertônico, em relação ao meio extracelular.
  (D) hipotônico, em relação ao meio extracelular.
```

## P7003-Q034
- recorte: `_banco/pendentes/puc_sp/P7003-Q034.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

Na década de 1920, o embriologista alemão
  (A) amarelo no cérebro, vermelho no coração e azul no
  (B) amarelo na parede estomacal, vermelho nos músculos e
  (C) amarelo na parede da bexiga urinária, vermelho no
  (D) amarelo na epiderme, vermelho nos alvéolos pulmonares e azul nos vasos sanguíneos.
```

## P7003-Q036
- recorte: `_banco/pendentes/puc_sp/P7003-Q036.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Considere as seguintes sentenças:

I. O apêndice vermiforme não tem serventia, logo, deixará de existir nas futuras gerações.

II. Mastigar alimentos amolecidos pelo cozimento enfraquece certos dentes, os quais

desaparecerão com o passar do tempo.

**Essas sentenças têm em comum o fato de que empregam a lógica evolutiva**
  (A) da seleção natural darwinista.
  (B) da recombinação genética neodarwinista.
  (C) da aleatoriedade mutacional neodarwinista.
  (D) do uso e desuso lamarckista. **História**

{{img:1}}
```

## P7003-Q042
- recorte: `_banco/pendentes/puc_sp/P7003-Q042.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

“Em um mundo convulsionado, o governo português

polícia, Pina Manique, responsável pela instauração de um clima de terror na cidade. Ele proibiu livros

proibição de montar tipografias e importar livros.”
  (A) tiveram impacto direto nas sociedades vizinhas à França, sobretudo na Inglaterra, onde as Revoluções Puritana e Gloriosa puderam acontecer, graças ao exemplo francês.
  (B) permitiram que as ideias iluministas penetrassem em todos os países europeus, contribuindo para a derrubada que ocorreu em Portugal e no Império Russo.
  (C) contribuíram para fortalecer pensamentos de igualdade política e liberdade econômica, motivando movimentos de independência em colônias dos países europeus, mas também despertando ações contrarrevolucionárias nas
  (D) fizeram ascender ao poder Napoleão Bonaparte que,
```

## P7003-Q044
- recorte: `_banco/pendentes/puc_sp/P7003-Q044.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

{{fonte:1}}
  (A) o conflito militar entre os dois países, causado pela
  (B) a aceitação da Emenda Platt na Carta Constitucional

reafirmando a política do Big Stick.
  (C) os irmãos Castro, líderes do Movimento 26 de Julho,
  (D) com o fim da URSS, em 1991, Cuba iniciou um
```

## P7003-Q046
- recorte: `_banco/pendentes/puc_sp/P7003-Q046.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

A Copa do Mundo de futebol 2018, organizada pela FIFA, será realizada na Rússia, país de dimensões continentais. Devido a sua grande extensão leste-oeste, a Rússia poderia ter 11 fusos horários, mas oficialmente possui apenas 9 zonas horárias. A final da Copa acontecerá no dia 15 de julho às 18:00h, hora local, no estádio Luzhniki, antigo estádio nacional Lênin, na cidade de Moscou, que está no fuso horário +3 em relação ao meridiano de Greenwich. **Em qual horário a partida que**  
**decidirá o campeão se iniciará na cidade de São Paulo? Caso o jogo acontecesse no mês de janeiro de 2018, qual seria o horário para o início do jogo final da Copa, em São Paulo?**
  (A) em julho – 12:00h; em janeiro – 13:00h
  (B) em julho – 12:00h; em janeiro – 11:00h
  (C) em julho – 15:00h; em janeiro – 14:00h
  (D) em julho – 13:00h; em janeiro – 12:00h
```

## P7003-Q048
- recorte: `_banco/pendentes/puc_sp/P7003-Q048.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“**Totaldepessoasfamintasnomundo,emmilhõe”): pode ser rótulo da figura — conferir

```
**Totaldepessoasfamintasnomundo,emmilhõesdehabitantes**

{{img:1}}

“A fome é a expressão biológica de males sociológicos”, frase de Josué de Castro, médico pernambucano que estudou a questão da fome no Brasil em seu livro de 1964 – “Geografia da fome”.

**Após a interpretação dos gráficos e contando com o auxílio da frase de Josué de Castro, assinale a alternativa que melhor justifica o tema fome:**
  (A) Oaumentodosfamintostemumarelaçãodiretaedependente com o aumento da população absoluta no mundo, fortalecendo a teoria de Thomas Malthus, que defende a abstinência sexual, para evitar o aumento populacional e, por consequência, evitar o aumento da fome.
  (B) Ocruzamentodosgráficosapresenta,noprimeiromomento, certa contradição, pois o aumento do número de famintos é acompanhado pelo aumento da produção de grãos, que serviriam para a alimentação dos famintos. Mas isso não acontece,evidenciandoumcaráterperversonoâmbitosocial.
  (C) A falta de infraestrutura, guerras e conflitos internos dificulta a assistência e ajuda dos países ricos aos mais necessitados, sendo esses os principais motivos para o aumento da insegurançaalimentarnoplaneta.Asuperaçãodosproblemas citados assegurará a eliminação da fome em nível global.
  (D) A produção de grãos não se relaciona diretamente com o consumo humano, pois é direcionada, principalmente, para ração e produção de energia. O problema da fome está relacionado, sobretudo aos desastres naturais e grandes períodos de seca ao redor do mundo, diminuindo, significativamente, a produção 
```

## P7003-Q053
- recorte: `_banco/pendentes/puc_sp/P7003-Q053.png`
- motivos: texto curto solto junto da imagem (“Fonte: <http://macresumetemplate.org/4-m”): pode ser rótulo da figura — conferir

```
Mapa do Oriente Médio

{{img:1}}

Fonte: <http://macresumetemplate.org/4-middle-east-blank-map/>

O conflito na Síria surge de maneira mais evidente em março de 2011, na esteira da primavera árabe, através de manifestações contra as políticas do presidente, que utilizou força desproporcional na tentativa de conter os manifestantes. Essa ação violenta por parte do governo desencadeou novas mobilizações populares em muitas cidades sírias, exigindo reformas políticas e a renúncia do presidente. Desde então, uma escalada de violência e a incorporação de novos atores, transformaram as manifestações em um conflito armado de enormes proporções. Segundo o observatório Sírio de Direitos Humanos, já morreram mais de 350.000 pessoas e 56.900 estão desaparecidas que são consideradas mortas. (dados de março de 2018).

**Assinale a alternativa que apresenta a continuidade CORRETA em relação ao texto acima.**
  (A) A Síria, país marcado com o número 3 no mapa, é presidida por Bashar Al Assad desde 2000, líder islâmico da vertente sunita, minoria étnica síria que o apoia incondicionalmente.
  (B) Um grande aliado da Síria, país marcado com o número 8 no mapa, é a Arábia Saudita que ajuda o governo do presidente sírio Tayyp Recep Erdogan a combater o grupo terrorista autointitulado Estado Islâmico.
  (C) Desde 2015, a Síria, país marcado com o número 5 no mapa, recebe ajuda militar ativa do governo Russo que, juntamente com o Irã, são os principais aliados do presidente sírio Bashar Al Assad, de orientação religiosa islâmica xiita.
  (D) O número 7 no mapa, identifica a Síria, país que perdeu mais de 5,6 milhões de pessoas que buscaram abrigo em outros países, na condição de refugiados. O Egito é o país que mais recebeu refugiados sírios, sobretudo, pela proximidadefísicaeavertentereligiosasimilarentreospaíses.
```

## P7003-Q056
- recorte: `_banco/pendentes/puc_sp/P7003-Q056.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

No primeiro parágrafo, o verbo **must** é
  (A) a possibilidade de educação formal para todas as crianças americanas com necessidades especiais.
  (B) uma sugestão para a criação de escolas mais exigentes
  (C) a necessidade de leis que garantam uma educação
  (D) a exigência imposta a escolas americanas para que elevem o nível e condições de aprendizagem de crianças com necessidades especiais.
```

## P7003-Q063
- recorte: `_banco/pendentes/puc_sp/P7003-Q063.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

**In relation to the issue raised about “the type of**
  (A) provide special benefits for students with special
  (B) take into consideration each child´s circumstances.
  (C) be able to show at least a spark of progress of each
  (D) carefully calculate each child´s individual
```

## P7003-Q074
- recorte: `_banco/pendentes/puc_sp/P7003-Q074.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
**Texto 1**

Luxos que antes eram reservados a reis ou milionários (chás ou janelas com vidros e cortinas, por exemplo) entraram na casa de trabalhadores comuns.

É claro que boa parte do mundo ainda enfrenta a fome e a escassez. Mas não é por falta de conhecimento que isso acontece. Pelo contrário, o caminho da prosperidade já está mais ou menos mapeado e pavimentado.

A abundância é um tipo de problema chique, que todo mundo gostaria de ter. Como o da grã-fina que está cansada de passar as férias em Paris. Mas ainda assim é um problema.

Muitas más notícias que os jornais publicam hoje são produtos da abundância: o trânsito, a obesidade, a poluição, o lixo, o tempo que crianças gastam em frente a telas. Não só crianças, mas os adultos — que em média tocam 2600 vezes no celular por dia.

As pessoas parecem meio perdidas entre tanto conforto e atrações que desviam a atenção. Se perdem em realizações imediatas de consumo, sem foco e força de vontade para perseguir grandes desejos ou objetivos mais ousados.

Se o problema já é grave hoje, imagine no futuro. O autocontrole será cada vez mais necessário. Nossos filhos e netos terão que aprender desde cedo a se controlar diante do excesso de comida, de drogas, de opções de vida e de diversão.

Omundocapitalistajáresolveuoproblemadaescassez:precisa agora de uma educação para a abundância.

{{fonte:1}}

{{fonte:2}}

{{img:1}}

**No terceiro parágrafo do texto 1, o autor alega**
  (A) o crescimento demográfico gerar a falta de alimentos e
  (B) a escassa cadeia produtiva alimentícia promover aumento
  (C) a população mundial aumentar e, consequentemente, aumentar a quantidade de alimentos.
  (D) o aumento populacional ser o responsável pelo aumento
```

## P7003-Q079
- recorte: `_banco/pendentes/puc_sp/P7003-Q079.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

**A pergunta retórica “Mas como fazer para não**
  (A) desencadear reflexão sobre algo que não se questiona, além de estimular uma resposta imediata do interlocutor, ou seja, fazer que o interlocutor responda à autora.
  (B) demandar uma resposta retórica dos leitores, isto é, que eles se dirijam à autora com um discurso ornamentado
  (C) criar interesse no leitor e levá-lo a refletir sobre algo que
  (D) introduzir um apelo à leitura e impor uma resposta imediata do interlocutor, que deverá atender ao que necessitam muitos brasileiros.
```

## P7003-Q081
- recorte: `_banco/pendentes/puc_sp/P7003-Q081.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
{{img:1}}

**A perspectiva temática comum nos três textos diz respeito**
  (A) ao consumismo ser um mal que vem para o bem.
  (B) à presença da teoria malthusiana, que perdura até os dias atuais.
  (C) à abundância do consumo e sua conotação positiva.
  (D) às consequências decorrentes de hábitos consumistas.
```

## P7005-Q002
- recorte: `_banco/pendentes/puc_sp/P7005-Q002.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
{{img:1}}

{{fonte:1}}

**• Questão 2 •**

```

## P7005-Q007
- recorte: `_banco/pendentes/puc_sp/P7005-Q007.png`
- motivos: texto curto solto junto da imagem (“**• Questão 7•**”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“Fonte: <https://fluence.science/science/”): pode ser rótulo da figura — conferir

```
**• Questão 7•**

{{img:1}}

{{img:2}}

Fonte: <https://fluence.science/science/photosynthesis-guide/>

**Supondo que o abastecimento das geobactérias pelas raízes das plantas seja proporcional à produtividade na fotossíntese, assinale a alternativa CORRETA.**
  (A) Uma planta de sol é a melhor escolha para abastecer o sistema, pois seu ponto de compensação fótico é inferior ao de uma planta de sombra.
  (B) O armazenamento de energia na bateria que mantém a luz acesa será inversamente proporcional à captação líquida diária de CO<sub>2</sub>, seja a planta de sol ou de sombra.
  (C) Uma planta de sombra associada ao sistema começa a gerar produtos da fotossíntese que serão utilizados pelas geobactérias em intensidades luminosas menores que uma planta de sol.
  (D) A quantidade de produtos derivados da fotossíntese fornecidos às geobactérias será o mesmo, seja a planta de sol ou de sombra, pois ambas atingem um ponto de saturação luminosa.
```

## P7005-Q013
- recorte: `_banco/pendentes/puc_sp/P7005-Q013.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito (resposta esperada); alternativas fora do padrão A–E; imagens desencontradas do texto; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
**• Questão 13 •**

Uma determinada massa de gás perfeito está contida em um recipiente de capacidade 10,0 litros, sob pressão de 3,5 atm e temperatura inicial de 25,0ºC. Após sofrer uma transformação isocórica, sua pressão aumenta para 7,0 atm.

**Determine a variação de temperatura da massa de gás, nas escalas Celsius e Fahrenheit, respectivamente, devido a essa transformação.**

```

## P7005-Q019
- recorte: `_banco/pendentes/puc_sp/P7005-Q019.png`
- motivos: texto curto solto junto da imagem (“**• Questão 19•**”): pode ser rótulo da figura — conferir

```
{{img:1}}

**• Questão 19•**

{{fonte:1}}

**Observe a figura abaixo e assinale a INCORRETA.**
  (A) Átomos que pertencem à família dos metais alcalinos formam cátions monovalentes.
  (B) Átomos que pertencem ao grupo 17 formam ânions monovalentes.
  (C) A ligação iônica ocorre entre cátions e caracterizada pela existência de forças eletrostática entre eles.
  (D) Na ligação iônica, apenas átomos que perdem e ganham a mesma quantidade de elétrons podem se combinar.
```

## P7005-Q025
- recorte: `_banco/pendentes/puc_sp/P7005-Q025.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“**• Questão 25•**”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“Fonte: http://www.cienciahoje.org.br/not”): pode ser rótulo da figura — conferir

```
**• Questão 25•**

{{img:1}}

Fonte: http://www.cienciahoje.org.br/noticia/v/lerid/1708/ n/inspirado_no_vinho
  (A) O resveratrol não possui isomeria geométrica.
  (B) O isômero representado é o cis-resveratrol.
  (C) Um composto com função orgânica fenol e com a mesma fórmula molecular representaria um isômero
  (D) O resveratrol não possui carbono quiral e, portanto,
```

## P7005-Q030
- recorte: `_banco/pendentes/puc_sp/P7005-Q030.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 4); texto curto solto junto da imagem (“**• Questão 30•**”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
{{img:1}}

**• Questão 30•**

```

## P7005-Q042
- recorte: `_banco/pendentes/puc_sp/P7005-Q042.png`
- motivos: texto curto solto junto da imagem (“**• Questão 42•**”): pode ser rótulo da figura — conferir

```
{{img:1}}

**• Questão 42•**

Este já foi o quarto maior lago do mundo, está localizado entre o Cazaquistão e o Uzbequistão e é alimentado pelos rios Amu Darya e Syr Darya, cujas nascentes localizavam-se nas montanhas próximas. Seu nome significa “mar de ilhas” em função das mais de 1500 ilhas que existiam no local. Este lago de água salgada já possuiu 68000 km² de superfície e 1100 km³ de volume de água, mas tem encolhido gradualmente desde os anos 1960.

As imagens de satélite mostram as transformações no lago entre 1989 e 2009

{{fonte:1}}

**Dentre as alternativas abaixo, assinale aquela que identifica CORRETAMENTE o nome do lago em questão bem como os motivos que levaram à situação mostrada pelas imagens de satélite.**
  (A) Trata-se do Mar Cáspio e o processo de desertificação que se instalou naquela área praticamente acabou com a pesca do esturjão, peixe muito cobiçado por causa das suas ovas, com as quais se produz o caviar.
  (B) Trata-se do Mar Negro, que em função da utilização das águas do Rio Jordão para inúmeros projetos de irrigação pelos países da região, levou à extinção do lago. Hoje o que se tem é um imenso terreno desértico.
  (C) Trata-se do Mar de Aral, cujas águas foram desviadas a partir da década de 1960 pela ex-União Soviética para atender à produção de algodão e outros produtos agrícolas nas áreas próximas.
  (D) Trata-se do Mar de Azov, que tem sofrido muito pela pesca predatória, boa parte das suas mais de 80 espécies de peixe estão desaparecendo em função de não haver um controle das atividades econômicas.
```

## P7005-Q057
- recorte: `_banco/pendentes/puc_sp/P7005-Q057.png`
- motivos: texto curto solto junto da imagem (“**• Questão 57•**”): pode ser rótulo da figura — conferir

```
{{img:1}}

**• Questão 57•**

{{fonte:1}}

**As informações acima permitem compreender que**
  (A) parentes preocupados têm procurado manter as crianças a uma distância rastreável por GPS.
  (B) a tecnologia é o mais novo aliado dos pais na busca por crianças desaparecidas.
  (C) o verão de 2017 trouxe uma busca desenfreada por um dispositivo que acaba com a preocupação dos pais quanto à localização dos seus filhos.
  (D) o dispositivo mais procurado no verão de 2017 é o que permite que pais localizem seus filhos por meio de smartphones.
```

## P7005-Q058
- recorte: `_banco/pendentes/puc_sp/P7005-Q058.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“**• Questão 58•**”): pode ser rótulo da figura — conferir

```
**Leia o texto abaixo e responda as questões 58 e 59.**

**Hackers take control of US voting machines in less**

{{fonte:1}}

**• Questão 58•**

{{img:1}}

**De acordo com o texto é CORRETO afirmar que**
  (A) os hackers têm regularmente invadido as urnas eletrônicas usadas nas eleições americanas.
  (B) o governo americano costuma desfazer-se das urnas
  (C) as expressões “security experts”, “hackers” e “ethical hackers” aplicam-se aos indivíduos que participaram desse experimento na Def Con.
  (D) a Def Con adquiriu 30 urnas eletrônicas para verificar
```

## P7005-Q061
- recorte: `_banco/pendentes/puc_sp/P7005-Q061.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“**• Questão 61•**”): pode ser rótulo da figura — conferir

```
{{img:1}}

**• Questão 61•**
  (A) Alice pede algumas vezes que sua irmã lhe empreste o
  (B) Alice se pergunta que interesse podem despertar livros que não tenham diálogos nem figuras.
  (C) Alice pensa em convidar a irmã para colher margaridas, mas desiste por causa do calor.
  (D) Alice se surpreende e se encanta quando um coelho
```

## P7005-Q063
- recorte: `_banco/pendentes/puc_sp/P7005-Q063.png`
- motivos: texto curto solto junto da imagem (“**• Questão 63•**”): pode ser rótulo da figura — conferir

```
**• Questão 63•**

{{img:1}}

**Esse trecho da música “Man in the Mirror” sugere que**
  (A) qualquer pessoa consegue mudar, basta querer.
  (B) se queremos tornar o mundo um lugar melhor, devemos olhar para o próximo.
  (C) melhorar o mundo começa com nossa própria mudança.
  (D) fazer o bem ao próximo nos muda para melhor. **Literatura**
```

## P7007-Q003
- recorte: `_banco/pendentes/puc_sp/P7007-Q003.png`
- motivos: imagem 2 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Analise atentamente a tira Minduim Charles, do ilustrador M. Schulz, publicada no jornal O Estado de São Paulo, em 12/03/2019.

{{img:1}}

Suponha que a pesquisa a qual se refere o personagem da tirinha tenha sido feita com 150 pessoas, e que 50% do número de pessoas que fazem parte das porcentagens não citadas por esse personagem, não tenham preferência por esporte algum.

**Sortendo-se aleatoriamente duas pessoas participantes dessa pesquisa, uma após a outra, com reposição, a probabilidade de que uma delas tenha preferência por futebol americano e que a outra não tenha preferência por esporte algum é, aproximadamente, de**
  (A) 10,0%
  (B) 8,5%
  (C) 7,0%
  (D) 5,5%

{{img:2}}
```

## P7007-Q006
- recorte: `_banco/pendentes/puc_sp/P7007-Q006.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

Em uma prateleira foram colocadas 8 caixas iguais, uma ao lado da outra. Entre essas 8 caixas, 2 delas, A e B, precisam ficar uma ao lado da outra, porém, não podem ficar nas extremidades da prateleira. **Nessas condições, o número de maneiras diferentes dessas 8 caixas serem dispostas nessa prateleira é**

```

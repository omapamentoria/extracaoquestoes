# Mutirão ssa_upe — figura (22 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P4144-Q010
- recorte: `_banco/pendentes/ssa_upe/P4144-Q010.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Leia os quadrinhos e os textos a seguir:

{{img:1}}

Sobre eles, analise as seguintes afirmativas:

I. O álcool é uma droga legal, podendo ser comercializado e vendido para qualquer pessoa, independentemente da idade.

II. O álcool age de modo destrutivo, afetando diretamente a progesterona, um neurotransmissor envolvido em diversas funções, como o raciocínio e o movimento. Assim, a pessoa perde a capacidade de julgamento e a coordenação motora, mas tem a ovulação estimulada.

III. O álcool se acumula no sangue, pois sua degradação é mais rápida que sua absorção. No início, ele age como estimulante, causando, posteriormente, depressão no sistema nervoso periférico.

IV. O consumo de álcool está ligado a vários problemas, dentre eles: acidentes de trânsito, crimes, suicídios, aumento do risco de câncer e nascimentos de bebês com problemas em função do consumo pelas gestantes.

V. Os principais fatores associados à gravidez na adolescência estão associados à baixa escolaridade da adolescente, início precoce da vida sexual associado à ausência do uso de métodos contraceptivos e de consultas ginecológicas prévias.

VI. A gestação na adolescência eleva o risco gestacional do ponto de vista biológico. O maior impacto envolve a dimensão psicológica e a socioeconômica, perpetuando o ciclo da pobreza, por inviabilizar as possibilidades de desenvolvimento e engajamento na sociedade.

Estão **CORRETAS** apenas
  (A) I, II e IV.
  (B) II, III e V.
  (C) III, IV e VI.
  (D) IV e V.
  (E) V e VI.
```

## P4144-Q019
- recorte: `_banco/pendentes/ssa_upe/P4144-Q019.png`
- motivos: texto curto solto junto da imagem (“Fonte: http://www.sparknotes.com/chemist”): pode ser rótulo da figura — conferir

```
O gráfico a seguir indica a decomposição de azida de sódio em nitrogênio gasoso, que é a

reação usada para inflar *airbags,* quando ocorrem acidentes com veículos automotivos. Por ser um perigo potencial, o sódio metálico formado é convertido por reação com outros reagentes, tais como o KNO<sub>3</sub> e a SiO<sub>2</sub>.

{{img:1}}

Fonte: http://www.sparknotes.com/chemistry/kinetics/ratelaws/problems_1.html

Sobre esse processo, é **CORRETO** afirmar que a
  (A) reação é de segunda ordem.
  (B) reação ocorre em uma velocidade lenta.
  (C) velocidade é dada pela taxa de consumo do N<sub>2</sub>.
  (D) constante de velocidade, k, é igual a 0,056 s<sup>-1</sup>.
  (E) concentração de NaN<sub>3</sub> aumenta ao longo dos 20s.
```

## P4144-Q046
- recorte: `_banco/pendentes/ssa_upe/P4144-Q046.png`
- motivos: figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 31 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 32 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Observe a imagem a seguir:

{{img:1}}

{{fonte:1}}

Ela representa um conceito sociológico, caracterizado por um agrupamento de indivíduos envolvidos num esforço organizado para promover mudança na sociedade da qual fazem parte. Assinale a alternativa que **NÃO** indica o princípio formador desses grupos.
  (A) Identidade
  (B) Oposição
  (C) Totalidade
  (D) Defesa de valores e realidades universais
  (E) Predomínio da imparcialidade dos objetivos defendidos pelos grupos e pelas pessoas
```

## P4147-Q044
- recorte: `_banco/pendentes/ssa_upe/P4147-Q044.png`
- motivos: figura na pág. 31 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Sobre a consciência crítica e a filosofia, analise o texto a seguir:

Como relata Descartes no Discurso sobre o método, depois de ter lançado tudo à dúvida, „somente depois, tive de constatar que, embora eu quisesse pensar que tudo era falso, era preciso necessariamente que eu, que assim pensava, fosse alguma coisa. E, observando que essa verdade – „penso, logo sou‟ – era tão firme e sólida que nenhuma das mais extravagantes hipóteses dos céticos seria capaz de abalá-la.”

{{fonte:1}}

O autor do texto retrata alguns apontamentos sobre o pensamento cartesiano. Com relação a esse assunto, assinale a alternativa **CORRETA**.
  (A) As ideias de Descartes enfatizam que a dúvida tem valor secundário sobre como conduzir bem sua razão.
  (B) O pensamento cartesiano afirma que não devemos rejeitar como falso tudo aquilo do qual não podemos duvidar.
  (C) O cartesianismo é um empirismo, ou seja, prioriza o valor dos sentidos no âmbito do conhecimento.
  (D) O pensamento de Descartes influenciou, efetivamente, o mundo cultural francês e retratou a significância do espírito crítico na investigação do conhecimento.
  (E) O método racionalista prioriza a verdade da fé como critério da cientificidade.
```

## P4151-Q043
- recorte: `_banco/pendentes/ssa_upe/P4151-Q043.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Atente ao texto a seguir sobre o problema político e social.

{{img:1}}

{{fonte:1}}

Não é a consciência dos homens que determina a vida; é a vida que determina a consciência. Karl Marx define que o desenvolvimento dessas contradições expressa-se nos processos sociais, culturais e econômicos, nas crises, nas lutas, nas mudanças do sistema para se manter e reproduzir.

{{fonte:2}}

O filósofo Karl Marx, na sua abordagem sobre o materialismo histórico-dialético, aponta a dimensão significativa da consciência crítica, devendo o ser humano se ater a seu horizonte político e social. Sobre esse assunto, assinale a alternativa **CORRETA.**
  (A) Na análise crítica de Karl Marx, pode-se explicar a história pela crença da intervenção divina.
  (B) O filósofo Karl Marx sinaliza que, no lugar das ideias, estão os fatos materiais marcantes.
  (C) No lugar da luta de classes, deve prevalecer o valor dos heróis como primazia na consciência dos homens.
  (D) A estrutura material da sociedade é de pouca importância para a compreensão do horizonte político e do social.
  (E) Para Marx, a ordem lógica da história social não requer que se parta da produção.
```

## P4151-Q044
- recorte: `_banco/pendentes/ssa_upe/P4151-Q044.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Leia o texto a seguir:

{{img:1}}

{{fonte:1}}

A consciência crítica e a filosofia se fazem presentes nos diálogos de Platão. O livro VII de A República começa com a célebre ‗Alegoria da Caverna‘, que, há mais de dois mil anos, tem sido considerada exposição paradigmática (e simultaneamente alegórica da Teoria das Formas).

{{fonte:2}}

As ideias de Platão são um marco na história da filosofia. A *epistéme* (conhecimento real e verdadeiro) encontra-se no mundo inteligível, que se opõe à *dóxa* (crença comum ou opinião) presente no mundo sensível. No tocante a esse assunto, o saber filosófico e a ‗verdadeira ciência‘ consistem primeiramente
  (A) na intuição das ideias.
  (B) na intuição alegórica.
  (C) na intuição da opinião.
  (D) na intuição da inconsciência.
  (E) na intuição do sensível.
```

## P4152-Q001
- recorte: `_banco/pendentes/ssa_upe/P4152-Q001.png`
- motivos: texto curto solto junto da imagem (“Fonte: www.google.com”): pode ser rótulo da figura — conferir

```
.** Observe as tirinhas a seguir:

{{img:1}}

Fonte: www.google.com

Diante de uma situação de conflito ou perigo, uns lutam, outros fogem, e alguns ficam paralisados pelo medo. A reação dos roedores reflete a ação do sistema nervoso autônomo, que, nesse caso, mostra atividade intensa da via
  (A) simpática, dilatando a pupila e relaxando a bexiga urinária.
  (B) parassimpática, diminuindo os níveis de adrenalina e cortisol na circulação.
  (C) simpática, promovendo a vasodilatação da rede circulatória periférica e contraindo os brônquios.
  (D) simpática, acelerando o coração e estimulando a motilidade e secreção intestinais.
  (E) parassimpática, relaxando os brônquios e aumentando a salivação.
```

## P4152-Q032
- recorte: `_banco/pendentes/ssa_upe/P4152-Q032.png`
- motivos: texto curto solto junto da imagem (“Fonte: http://meioambiente.culturamix.co”): pode ser rótulo da figura — conferir

```
Na fotografia a seguir de uma área do interior de São Paulo, registra-se um intenso processo erosivo, que afeta setores espaciais do mundo rural brasileiro. Observe-a.

{{img:1}}

Fonte: http://meioambiente.culturamix.com

É **CORRETO** afirmar que uma das práticas agrícolas a qual promove a aceleração dessa erosão é
  (A) o cultivo de espécies arbustivas no sistema de terraceamento.
  (B) a manutenção de formações vegetais no topo e nas porções média e baixa das encostas.
  (C) o cultivo realizado em curvas de nível.
  (D) o processo de aração do solo realizado do topo dos morros até o fundo do vale.
  (E) o emprego de práticas agroecológicas, a exemplo de associação de culturas nas encostas.
```

## P4156-Q026
- recorte: `_banco/pendentes/ssa_upe/P4156-Q026.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Observe a imagem a seguir:

{{img:1}}

A obra do escritor norte-americano Edgar Burroughs, retratada na revista, recebeu forte influência do

Qual característica está relacionada ao neocolonialismo e ao personagem da imagem em
  (A) Oposição à seleção natural como desenvolvimento
  (B) Superioridade do homem branco, filho da aristocracia
  (C) Afirmação de que todas as espécies se desenvolvem
  (D) Defesa de que os indivíduos não sofrem modificações
  (E) Contraposição da ideia de que os organismos vivem
```

## P4207-Q005
- recorte: `_banco/pendentes/ssa_upe/P4207-Q005.png`
- motivos: texto curto solto junto da imagem (“3 - disruptiva”): pode ser rótulo da figura — conferir

```
As figuras ao lado apresentam três tipos de seleção natural, nas quais os besouros claros e escuros se proliferaram e desenvolveram, ao longo das gerações, certas características. Com base nos conhecimentos sobre seleção natural e nas figuras, analise os tipos de seleção a seguir:

As figuras 1, 2 e 3 correspondem, respectivamente, aos seguintes tipos de seleção natural:

{{img:1}}

{{fonte:1}}

3 - disruptiva
  (A) 1 - estabilizadora 2 - direcional 3 - reprodutiva
  (B) 1 - conservadora 2 - disruptiva 2 - estabilizadora 3 - direcional
  (C) 1 - reprodutiva 3 - direcional
  (D) 1 - conservadora 2 - reprodutiva 3 - direcional 2 - disruptiva
  (E) 1 - reprodutiva
```

## P4207-Q020
- recorte: `_banco/pendentes/ssa_upe/P4207-Q020.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; tabela transcrita automaticamente — conferir

```
No episódio 9 da segunda temporada do seriado Breaking Bad, Walter e Jesse se encontravam em um local distante e deserto quando a bateria do trailer falhou. Usando seus conhecimentos químicos, Walter montou um conjunto de seis células eletrolíticas, improvisadas em potes plásticos, para dar partida e fazer o motor do veículo funcionar novamente. Em cada pote, ele colocou de um lado parafusos, moedas, arruelas e roscas (porcas) metálicas galvanizadas**;** no meio, separando o cátodo e ânodo, uma esponja embebida com uma solução aquosa, que pode ser utilizada para desentupir tubulações; e, no outro lado, uma mistura sólida de duas substâncias, coletada das pastilhas de freio do veículo. Depois ele desencapou um fio de outro tipo de metal e conectou os polos das células em série.

{{img:1}}

A alternativa que completa **CORRETAMENTE** o material para o conjunto montado por Walter é dada por
  (A) | Ânodo | Cátodo | Eletrólito | Fio condutor |
|---|---|---|---|
| Metal galvanizado (zinco) | Grafite e óxido de mercúrio | KOH (50%) | Cobre |
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P4207-Q029
- recorte: `_banco/pendentes/ssa_upe/P4207-Q029.png`
- motivos: texto curto solto junto da imagem (“Está(ão) **CORRETO(S),** apenas,”): pode ser rótulo da figura — conferir

```
Uma partícula de carga positiva se move com velocidade de módulo v, em uma região do espaço que possui um campo magnético de módulo B. Nessa situação, uma força magnética de módulo F surge. Um conjunto de diagramas foi construído representando todas essas grandezas vetoriais. Observe os diagramas a seguir:

{{img:1}}

Está(ão) **CORRETO(S),** apenas,
  (A) I.
  (B) V.
  (C) I e III.
  (D) II e V.
  (E) III e IV.
```

## P4207-Q058
- recorte: `_banco/pendentes/ssa_upe/P4207-Q058.png`
- motivos: figura na pág. 32 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
O Estado de Pernambuco é conhecido pela riqueza cultural presente em seu território. Essa diversidade cultural contempla as mais variadas linguagens artísticas desenvolvidas pelo homem: a dança, o teatro, as artes plásticas, as artes visuais e a literatura, (...)

{{fonte:1}}

Sobre isso, a manifestação artístico-cultural pernambucana que **NÃO** possui elemento de matriz africana é
  (A) Afoxé.
  (B) Frevo.
  (C) Candomblé.
  (D) Folia de Reis.
  (E) Maracatu Nação ou de Baque Virado.
```

## P4212-Q018
- recorte: `_banco/pendentes/ssa_upe/P4212-Q018.png`
- motivos: texto curto solto junto da imagem (“Considere \(\widehat{√3}\)=1,7”): pode ser rótulo da figura — conferir

```
Rafael decidiu colocar cerâmicas com a forma de hexágonos regulares no piso da sala de seu escritório. Sabendo que a área do piso do escritório mede 25,5 m², que a cerâmica mede 10 cm de lado, desconsiderando a área ocupada pelos rejuntes, quantas pedras de cerâmica serão necessárias para cobrir todo o piso dessa sala?

{{img:1}}

Considere \(\widehat{√3}\)=1,7
  (A) 225
  (B) 425
  (C) 765
  (D) 1000
  (E) 1250
```

## P4212-Q024
- recorte: `_banco/pendentes/ssa_upe/P4212-Q024.png`
- motivos: figura na pág. 18 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
{{img:1}}

A parábola, representada na figura ao lado, é o esboço do gráfico de uma função quadrática f(x) = ax<sup>2</sup> + bx + c. Se a parábola *y = 2 – f(x+3)* tem vértice V = (p, q) e intersecta o eixo y no ponto P = (0, r), qual é o valor (p – q)/r?
  (A) \(\frac{1}{3}\)
  (B) 1
  (C) – \(\frac{1}{3}\)
  (D) – 1
  (E) – 2
```

## P4212-Q034
- recorte: `_banco/pendentes/ssa_upe/P4212-Q034.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; figura na pág. 23 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
ndo lhe levei  
os óculos novos

comprados na Ótica

Fluminense ele

examinou o estojo com  
o nome da loja dobrou  
a nota de compra guardou-a

no bolso e falou:

quero ver

agora qual é o

sacana que vai dizer  
que eu nunca estive

no Rio de Janeiro

(Ferreira Gullar)  
**Texto 9**

**O mapa**

Olho o mapa da cidade  
Como quem examinasse  
A anatomia de um corpo...

(E nem que fosse o meu corpo!)

Sinto uma dor infinita  
Das ruas de Porto Alegre  
Onde jamais passarei...

Há tanta esquina esquisita,  
Tanta nuança de paredes,  
Há tanta moça bonita  
Nas ruas que não andei  
(E há uma rua encantada  
Que nem em sonhos sonhei...)  
Quando eu for, um dia desses,  
Poeira ou folha levada  
No vento da madrugada,  
Serei um pouco do nada  
Invisível, delicioso  
Que faz com que o teu ar  
Pareça mais um olhar,  
Suave mistério amoroso,  
Cidade de meu andar  
(Deste já tão longo andar!)

E talvez de meu repouso...

(Mário Quintana) **Texto 10**

**Texto 11**

**Impressionista**

Uma ocasião,  
meu pai pintou a casa toda  
de alaranjado brilhante.  
Por muito tempo moramos numa casa,

{{img:1}}

como ele mesmo dizia,  
constantemente amanhecendo.

(Adélia Prado)

Leia os textos 6, 7 e 8 e complete as lacunas com verbos auxiliares modais**.** Atenção para o  
contexto e o uso da língua, conforme a gramática.

{{img:2}}

Earth, and no one really knows how long it would

{{fonte:1}}

A sequência **CORRETA** que completa as lacunas dos textos 6, 7 e 8 está indicada na alternativa
  (A) ought to / Shall / mustn’t
  (B) shan’t / Should / ought to
  (C) mustn’t / Shall / can’t
  (D) would / Shouldn’t / may
  (E) shall / Might / shouldn’t
```

## P4212-Q042
- recorte: `_banco/pendentes/ssa_upe/P4212-Q042.png`
- motivos: figura na pág. 32 depois da alternativa E foi descartada (não faz parte da questão) — conferir; semelhança 0.927 com a questão 9221 do banco

```
Leia o texto a seguir sobre a Filosofia e a Ética.

{{img:1}}

{{fonte:1}}

Toda a obra de Platão tem um profundo sentido ético. Três poderiam ser os eixos centrais, que comandam a ética platônica: primeiro, a justiça na ordem individual e social; segundo, a transcendência do Bem; terceiro, as virtudes humanas e a ordem política presididas pela justiça.

{{fonte:2}}

O autor acima demarca alguns pontos singulares dos temas centrais da ética de Platão. Sobre esse assunto, é **CORRETO** afirmar que
  (A) as virtudes humanas estão em conexão com a transcendência do bem e desvinculadas da ordem política, presidida pela justiça.
  (B) o sentido ético-político na filosofia de Platão prioriza a ordem individual em detrimento do plano social.
  (C) Platão defende um ideal ético, centrado na sabedoria, declinando da ordem política presidida pela justiça.
  (D) a justiça e o bem se realizam na ordem individual, e a virtude, na ordem política.
  (E) na ética de Platão, a virtude é prática da justiça.
```

## P4213-Q006
- recorte: `_banco/pendentes/ssa_upe/P4213-Q006.png`
- motivos: texto curto solto junto da imagem (“Extraído de: http://www.ib.usp.br/evosit”): pode ser rótulo da figura — conferir

```
Hoje a biodiversidade é fruto de um processo evolutivo, que se iniciou há 3,7 bilhões de anos, com seres primordiais unicelulares, passando por alguns eventos de extinção em massa. A maioria dos cientistas consideram cinco eventos, que culminaram no afunilamento e surgimento de novas espécies. Durante esse período, o planeta experimentou períodos de aquecimento e glaciação, com variação do nível dos oceanos.

Extraído de: http://www.ib.usp.br/evosite/evo101/VIIB1dMassExtinctions.shtml

{{img:1}}

Com base nas teorias de extinção em massa, analise as afirmativas a seguir:

I. O primeiro evento ocorreu há 450 milhões de anos, com o desaparecimento de 60% dos gêneros marinhos.

II. O segundo evento ocorreu há 360 milhões de anos, eliminando 97% dos vertebrados marinhos. A ictiofauna foi reduzida drasticamente.

III. A mais devastadora extinção em massa ocorreu há 225 milhões de anos. Cerca de 90% das espécies viventes naquele tempo foram extintas, incluindo a maioria dos répteis terrestres e marinhos dominantes da época.

IV. Há 230 milhões de anos, mais uma vez, as espécies marinhas são afetadas. Acredita-se que cerca de 96% tenham sido extintas.

V. A extinção que ocorreu há 65 milhões de anos pôs fim aos dinossauros, juntamente com dois terços de todas as espécies na Terra. Pequenos mamíferos, tartarugas, crocodilos e aves sobreviveram.

Estão **CORRETAS** apenas
  (A) II e III.
  (B) III, IV e V.
  (C) I, IV e V.
  (D) II, IV e V.
  (E) I e III.
```

## P4213-Q040
- recorte: `_banco/pendentes/ssa_upe/P4213-Q040.png`
- motivos: figura na pág. 21 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
{{img:1}}

Essas duas importantes produções cinematográficas, Blade Runner (1982) e Brazil (1985), ícones da visão de um mundo caótico, representam os ideais do pensamento
  (A) utópico, por ser um objetivo desejado.
  (B) distópico, por ser uma antítese da utopia.
  (C) dialético, defendendo a luta de classes.
  (D) fenomenológico, voltado aos estudos empíricos.
  (E) existencial, em que o bem comum prevalece nas relações sociais.
```

## P4217-Q002
- recorte: `_banco/pendentes/ssa_upe/P4217-Q002.png`
- motivos: texto curto solto junto da imagem (“Fonte: http://animais.culturamix.com/inf”): pode ser rótulo da figura — conferir

```
José e Maria possuíam serpentários autorizados pelo Ibama. Discutiam sobre o padrão de pigmentos da cobra do milharal, observado na figura a seguir:

{{img:1}}

Fonte: http://animais.culturamix.com/informacoes/repteis/cobra-do-milho-informacoes-importantes

Para descobrir o padrão e a quantidade de genes implicados, eles realizaram cruzamentos e obtiveram os seguintes resultados:

{{img:2}}

Sobre a análise dos cruzamentos, assinale a alternativa **CORRETA**.
  (A) Nos cruzamentos 1 e 2, há indicativo da existência de um gene controlando o caráter cor preta *B* e laranja *O* que domina o padrão albino *i*, indicando ser um caso de polialelia.
  (B) O cruzamento 3 exemplifica uma situação clara de dominância incompleta, na qual o fenótipo dos indivíduos heterozigóticos para os três genes é intermediário entre os fenótipos dos dois homozigóticos.
  (C) O cruzamento 3 é fundamental para avaliar a hipótese de alelismo múltiplo ou interação gênica, pois a proporção da F<sub>2</sub> indica se tratar de dois genes *B* e *O*, que se complementam de forma não epistática.
  (D) Trata-se de interação gênica epistática para os cruzamentos realizados, pois a proporção 9:3:3;1 é mantida; assim, são dois genes, *B* e *O,* controlando apenas dois caracteres, enquanto na proporção mendeliana clássica, também são dois genes, porém são três os caracteres considerados.
  (E) Trata-se de um caso de pleiotropismo para todos os cruzamentos, nos quais um único gene controla mais de um caráter. Dessa forma, o gene *B* é suficiente para determinar presença ou ausência de pigmentação.
```

## P4217-Q041
- recorte: `_banco/pendentes/ssa_upe/P4217-Q041.png`
- motivos: texto curto solto junto da imagem (“Fonte: https://goo.gl/images/gt4fEg”): pode ser rótulo da figura — conferir; semelhança 0.965 com a questão 9452 do banco

```
**GEOGRAFIA**

Analise a charge a seguir:

{{img:1}}

Fonte: https://goo.gl/images/gt4fEg

Sobre o Acordo referido na figura, considere as seguintes proposições:

1. Trata-se de um histórico acordo mundial sobre o aquecimento global, firmado em 2015, unindo países ricos e os que estão em desenvolvimento, com o propósito de reduzir emissões de gases causadores do efeito estufa.

2. Refere-se ao acordo entre Estados Unidos e União Europeia, para receber o fluxo de imigrantes que partem da Síria, do Afeganistão e do Norte da África para fugir da violência e guerra civil em seus países de origem.

3. Expõe medida polêmica do presidente americano Donald Trump que assinou decreto sobre a construção de muro que dividirá a fronteira entre México e Estados Unidos para conter a entrada de imigrantes e refugiados oriundos da América Latina.

4. Estabelece uma política imigratória de benefícios para fluxos de pessoas oriundas do Sudeste da Ásia e Oriente Médio que fogem de perseguições políticas e de guerras civis.

5. Defende medidas de proibição absoluta de emissão de metano, de gás carbônico e lançamento de resíduos orgânicos em corpos fluviais e lacustres, situados em áreas bastante urbanizadas.

Está **CORRETO** o que se afirma em
  (A) 1, apenas.
  (B) 2, apenas.
  (C) 2 e 3, apenas.
  (D) 1 e 3, apenas.
  (E) 1, 2, 3, 4 e 5.
```

## P4217-Q043
- recorte: `_banco/pendentes/ssa_upe/P4217-Q043.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Leia o texto a seguir:

{{img:1}}

Sobre a formação vegetal, caracterizada pela notável geógrafa brasileira Dora Romariz, analise as seguintes afirmativas:

1. A aridez acentuada faz essa formação dispor-se de forma bastante espaçada, gerando moitas. A caatinga hiperxerófila é relativamente densa, arbustiva ou arbórea, de pequeno porte, apresentando um baixo índice de xeromorfismo.

2. A relação dessa vegetação com o clima e o solo é significativa, uma vez que sua adaptação à semiaridez é uma de suas fortes características, conforme se observa em paisagens topograficamente deprimidas, numa das porções orientais da América do Sul.

3. Possui fisionomia singular e habita regiões semiáridas ou de aridez tênue. Destaca-se pela queda de suas folhas durante o período seco, adquirindo caráter decíduo ou caducifólio.

4. Trata-se de uma das formações mais heterogêneas do Brasil, variando de acordo com as características fisiográficas da região onde se instala e adquirindo fitofisionomias diversas.

5. As espécies vegetais dessa formação, embora de mesma espécie, mudam ao menor sinal de umidade, adquirindo as espécies um caráter hiperxerófilo ou hipoxerófilo, de acordo com as características naturais do ambiente.

Estão **CORRETAS** apenas
  (A) 1 e 2.
  (B) 2 e 3.
  (C) 1 e 4.
  (D) 2, 3 e 5.
  (E) 2, 3, 4 e 5.
```

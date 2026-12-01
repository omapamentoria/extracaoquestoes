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

## P7007-Q020
- recorte: `_banco/pendentes/puc_sp/P7007-Q020.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

elementos químicos. Um dos elementos químicos é o oxigênio, sendo que esse é o mais eletronegativo, quando comparado ao outro elemento presente no óxido. São exemplos de óxidos o SO**2** e o Na**2**O. **Assinale a alternativa que apresenta corretamente a nomenclatura dos óxidos apresentados no exemplo,**
  (A) Dióxido de enxofre e óxido de sódio.
  (B) Óxido de enxofre e óxido de sódio.
  (C) Dióxido de monoenxofre e monóxido de dissódio.
  (D) Dióxido de enxofre e monóxido de sódio.
```

## P7007-Q021
- recorte: `_banco/pendentes/puc_sp/P7007-Q021.png`
- motivos: texto curto solto junto da imagem (“Sobreessastrêssubstânciassãofeitasassegu”): pode ser rótulo da figura — conferir

```
A cafeína (A), a teofilina (B) e a teobromina (C) são alcalóides e pertencem à família das metilxantinas. A cafeína e a teofilina podem ser encontradas em chás e a teobromina, em produtos de cacau. Todas essas substâncias possuem efeitos fisiológicos em seres humanos.

{{img:1}}

{{img:2}}

Sobreessastrêssubstânciassãofeitasasseguintes

**I.** Acafeína,ateofilinaeateobrominasãoisômeros.

**II.** A cafeína possui 2 carbonos secundários.

**III.** A teofilina e a teobromina podem ser consideradas como isômeros de posição.

**IV.** Cada uma das moléculas possui pelo menos um
  (A) As afirmativas I, II, III e IV estão corretas.
  (B) As afirmativas I e II estão corretas.
  (C) As afirmativas III e IV estão corretas.
  (D) Apenas a afirmativa III está correta.
```

## P7007-Q027
- recorte: `_banco/pendentes/puc_sp/P7007-Q027.png`
- motivos: texto curto solto junto da imagem (“*LEGENDA*”): pode ser rótulo da figura — conferir

```
A baixa solubilidade em água de algumas entidades farmacêuticas é um dos grandes problemas enfrentados pela indústria farmacêutica. A síntese de cocristais tem sido uma das estratégias para melhorar a solubilidade e a biodisponibilidade do fármaco. Cocristais são sólidos em temperatura ambiente e são formados por dois ou mais componentes em proporção estequiométrica definida, constituindo materiais cristalinos homogêneos. Os cocristais farmacêuticos possuem um ingrediente farmacêutico ativo e uma molécula não tóxica, ou outro ingrediente farmacêutico ativo. Esse último é denominado conformador.

Um dos métodos utilizados para obtenção do cocristal é o de cristalização por reação. Este método baseia-se na obtenção de uma solução supersaturada em relação ao cocristal, enquanto a solução encontra-se apenas saturada, ou não saturada em relação aos componentes do cocristal.

Observe o diagrama de solubilidade de fases do cocristal a seguir.

{{img:1}}

*LEGENDA*

*A: fármaco, B: conformador, AB: cocristal e* *[ ]<sub>T</sub>: concentração total*

{{fonte:1}}

**A região de supersaturação unicamente relacionada ao cocristal, necessária para o método de cristalização por reação, está representada em qual região?**
  (A) I
  (B) II
  (C) III
  (D) IV
```

## P7007-Q028
- recorte: `_banco/pendentes/puc_sp/P7007-Q028.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

A liberação de substâncias tóxicas no ambiente, a partir de diferentes atividades humanas, é preocupante sob vários aspectos, particularmente quando afeta as cadeias alimentares. Hidrocarbonetos clorados, como aqueles presentes em compostos químicos industriais e agrotóxicos, são exemplos desse tipo de substâncias. Um caso emblemático do impacto provocado por uma categoria desses compostos, os chamados PCB (bifenilos policlorados), foi estudado em cadeias alimentares dos Grandes Lagos, na América do Norte. Uma dessas cadeias

**Considerando que os PCB liberados no ambiente têm como destino a água dos Grandes Lagos, espera-se que a maior concentração desses compostos na cadeia alimentar será**

{{fonte:1}}

D) nos ovos de gaivotas

```

## P7007-Q030
- recorte: `_banco/pendentes/puc_sp/P7007-Q030.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

{{fonte:1}}

O oxigênio molecular (O**2**) e o gás carbônico (CO**2**) **estão**  
**representados na figura, respectivamente, pelos**

```

## P7007-Q031
- recorte: `_banco/pendentes/puc_sp/P7007-Q031.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

Desde 2010, quando os serviços de saúde de todo o país passaram a ser obrigados a notificar os casos de sífilis adquirida para o Ministério da Saúde, foram registrados quase 480 mil novos casos. Entre os anos de 2016 e 2017, houve um aumento de 32% nos casos de sífilis entre adultos – e mais de 28% em mulheres grávidas.

{{fonte:1}}

Considere as seguintes situações:

**I –** Redução do uso de preservativos em relações

**II –** Resistência do agente infeccioso ao tratamento.

**III –** Falta de medicamentos antivirais no mercado.

**Dentre essas situações mencionadas, aquelas que podem ser consideradas explicações para o aumento do número de casos descrito no**

```

## P7007-Q043
- recorte: `_banco/pendentes/puc_sp/P7007-Q043.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

para entender os populismos na América Latina está

{{fonte:1}}

**A partir da leitura atenta do enunciado, podemos deduzir que a América Latina sofreu (e sofre), ao longo**
  (A) movimentos populistas constantes e regulares em
  (B) revoluções sociais que, à semelhança da cubana, tiveram total sucesso em espalhar o comunismo, garantindo, assim, o acesso coletivo à terra e à
  (C) constituições democráticas religiosas e sempre
  (D) propostas populistas associadas a movimentos sociais, além de golpes militares que normalmente interrompem processos democráticos constituídos.
```

## P7007-Q055
- recorte: `_banco/pendentes/puc_sp/P7007-Q055.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

According to the first paragraph, in the sentence ***blood****, she saw her GP again, who again prescribed*

B) spitting blood and saliva.

C) sneezing blood with nasal mucus.

D) defecating feces with blood.

```

## P7007-Q063
- recorte: `_banco/pendentes/puc_sp/P7007-Q063.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
No segundo parágrafo, os termos ***help***, ***unable***, ***bacteria*** e ***quickly***, no contexto, são respectivamente
  (A) substantivo - adjetivo - substantivo - advérbio.
  (B) verbo - verbo - substantivo - advérbio.
  (C) substantivo - advérbio - substantivo - adjetivo.
  (D) verbo - adjetivo - substantivo - advérbio.

{{img:1}}
```

## P7007-Q065
- recorte: `_banco/pendentes/puc_sp/P7007-Q065.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; há texto depois das alternativas (“Lalino Salãthiel ou A volta do marido pródigo”.”): conferir se é desta questão

```
Leia o fragmento a seguir, de “A hora e vez de Augusto Matraga”, narrativa que integra *Sagarana*, de João Guimarães Rosa, para responder às **questões 64 e 65.**

O casal de pretos, que moravam junto com ele, era quem mandava e desmandava na casa, não trabalhando um nada e vivendo no estadão1. Mas, ele, tinham-no visto mourejar2 até dentro da noite de Deus, quando havia luar claro. Nos domingos, tinha o seu gosto de tomar descanso: batendo mato, o dia inteiro, sem sossego, sem espingarda nenhuma e nem nenhuma arma para caçar; e, de tardinha, fazendo parte com as velhas corocas que rezavam o terço ou os meses dos santos. Mas fugia às léguas de viola ou sanfona, ou de qualquer outra qualidade de música que escuma tristezas no coração.

Quase sempre estava conversando sozinho, e isso também era de maluco, diziam; porque eles ignoravam que o que fazia era apenas repetir, sempre que achava preciso, a fala final do padre:

— “Cada um tem a sua hora e a sua vez: você há-de ter a sua”. — E era só.

E assim se passaram pelo menos seis ou seis anos e meio, direitinho deste jeito, sem tirar e nem pôr, sem mentira nenhuma, porque esta aqui é uma estória inventada, e não é um caso acontecido, não senhor.

***Vocabulário****:*  
(ROSA, João Guimarães. *<sup>1</sup> estadão: luxo.*

*<sup>2</sup> mourejar: trabalhar duro.*

{{img:1}}

Com base na variedade de focos narrativos

***acontecido, não senhor”*** **– manifesta-se o relato de um**
  (A) narrador em primeira pessoa que, assim como o de uma personagem cética, arrebatada por eventos
  (B) narrador-testemunha que, assim como o de “Corpo fechado”, conta em primeira pessoa a história protagonizada por outra personagem como se fosse
  (C) narrador em terceira pessoa observador que, semelhante a um contador de histórias, reproduz um caso a ele relatado por outra personagem, característica presente também em “Conversa de bois”.
  (D) narrador em terceira pessoa onisciente que, à maneira
```

## P7007-Q072
- recorte: `_banco/pendentes/puc_sp/P7007-Q072.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“**Questão 71**”): pode ser rótulo da figura — conferir; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
radamente ver escritoresanimadosdodesejopatriótico(...).Destemodo, o indianismo serviu não apenas como passado mítico e lendário (...), mas como passado histórico, à maneira da Idade Média. Lenda e história fundiram-se na poesia de Gonçalves Dias e mais ainda no romance de Alencar, pelo esforço de suscitar um mundo poético digno do europeu.

{{fonte:1}}

**Texto II**  
Travam a luta os guerreiros. Caubi combate com furor; o cristão defende-se apenas; mas a seta embebida no arco da esposaguardaavidadoguerreirocontraosbotesdoinimigo.

(...) Renhiu-se2 o combate entre Irapuã e Martim. A espada do cristão, batendo na clava do selvagem, fez-se em pedaços. O chefe tabajara avançou contra o peito inerme3 do adversário.

Iracema silvou4 como a boicininga5 e arrojou-se contra a fúria do guerreiro tabajara. A arma rígida tremeu na destra possante do chefe e o braço caiu-lhe desfalecido.

Soava a pocema6 da vitória. Os guerreiros pitiguaras conduzidos por Jacaúna e Poti varriam a floresta. (...)

Os olhos de Iracema, estendidos pela floresta, viram o chão juncado7de cadáveres de seus irmãos e, longe, o bando dos guerreiros tabajaras que fugia em nuvem negra de pó. Aquele sangue que enrubescia a terra era o mesmo sangue brioso8 que lhe ardia nas faces de vergonha.

{{fonte:2}}

{{img:1}}

**Questão 71**

literários europeus e do ufanismo ingênuo do escritor romântico brasileiro. Tal característica é evidente em *Iracema*, pois, na construção das personagens desse romance, José de Alencar

```

## P7007-Q079
- recorte: `_banco/pendentes/puc_sp/P7007-Q079.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
**O efeito de sentido decorrente do emprego de**

{{img:1}}

**“Ainda engatinhamos”, no penúltimo parágrafo do texto 2, é o de**
  (A) metaforizar a perspectiva humorística das ideias dos brasileiros que infantilizam o direito à liberdade.
  (B) enaltecer o quanto nós, brasileiros, estamos despreparados em relação ao respeito à liberdade.
  (C) apresentar a defesa das ideias brasileiras que infantilizam o respeito à liberdade.
  (D) esclarecer que nós, o povo brasileiro, reconhecemos a necessidade de legitimar o direito à liberdade.
```

## P7009-Q005
- recorte: `_banco/pendentes/puc_sp/P7009-Q005.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
A média aritmética das idades de um grupo de 40 pessoas é 27 anos. Dessas pessoas, 8 têm 50 anos, ou mais de idade, e a média aritmética de suas idades é igual a 65 anos.

{{img:1}}

{{img:2}}

{{img:3}}

**A média aritmética das idades das pessoas desse grupo, que tem menos de 50 anos, é igual a:**

```

## P7009-Q011
- recorte: `_banco/pendentes/puc_sp/P7009-Q011.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

Uma corda inextensível e homogênea, de comprimento igual a 100cm e massa igual a 50g, tem um de seus extremos conectado a uma mola ideal disposta verticalmente. O outro extremo da corda está preso a um corpo metálico de massa m, suspenso verticalmente, conforme indicado na figura abaixo. A mola é posta a oscilar verticalmente em movimento harmônico simples, com uma frequência de 20Hz.

**Considerando a polia ideal, determine a massa do corpo metálico, em unidades do SI, para que se obtenham dois ventres na onda transversal estacionária que se forma na corda.**

```

## P7009-Q013
- recorte: `_banco/pendentes/puc_sp/P7009-Q013.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

No sistema abaixo, inicialmente em equilíbrio estático, temos um bloco maciço B, de massa 6kg, e um recipiente A, de massa desprezível, contendo 3 litros de água. O recipiente A possui um orifício, inicialmente fechado, em sua base que permite o escoamento uniforme de 30g da água a cada segundo, quando aberto.

**Sabendoqueocoeficientedeatritoestáticoentre o bloco B e a superfície do plano inclinado vale 0,5, determine o tempo máximo, em unidades do SI, para o qual ainda teremos a conservação do equilíbrio estático do sistema, após a abertura do orifício do recipiente A. Considere ideais a polia e**

```

## P7009-Q016
- recorte: `_banco/pendentes/puc_sp/P7009-Q016.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

Um litro de água líquida a 100<sup>o</sup>C, sob pressão normal, é vaporizado totalmente, passando a ocupar um volume de 2,0m<sup>3</sup>. Sabendo que, nessas condições, o calor latente correspondente a essa mudança de fase da água é aproximadamente igual a 2,3x10<sup>6</sup> J/kg, **determine, em megajoule (MJ), o incrementodeenergiainterna,aproximado,nesse processo de expansão volumétrica isobárica:**

```

## P7009-Q020
- recorte: `_banco/pendentes/puc_sp/P7009-Q020.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
{{img:1}}

Um composto iônico foi dissolvido em água, originando uma solução aquosa. Observe a representação dessa solução.

**Sabendo que cada esfera representa um íon, qual par de átomos formaria o composto iônico em**

```

## P7009-Q024
- recorte: `_banco/pendentes/puc_sp/P7009-Q024.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

As moléculas cis-1,2-dicloroeteno e trans-1,2-dicloroeteno são isômeros espaciais.

**Sobre essas moléculas podemos afirmar que**
  (A) a molécula cis é apolar e a molécula trans é polar.
  (B) a molécula cis possui maior temperatura de
  (C) a molécula cis possui momento dipolar resultante
  (D) as duas moléculas possuem apenas ligações
```

## P7009-Q029
- recorte: `_banco/pendentes/puc_sp/P7009-Q029.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; tabela transcrita automaticamente — conferir; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
Amniotas são animais que se caracterizam por se desenvolverem a partir de ovos amnióticos.

**Assinaleaalternativaqueapresentecorretamente um animal amniota e uma membrana especia- lizada encontrada nesses ovos.**

{{img:1}}

{{img:2}}

| **ANIMAL** | **MEMBRANA** |
|---|---|
| Sapo | Alantoide |

```

## P7009-Q033
- recorte: `_banco/pendentes/puc_sp/P7009-Q033.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; 3 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
Analise atentamente a tira *Armandinho*, do ilustrador

{{img:1}}

{{fonte:1}}

**O novo ramo da árvore, que cresce lateralmente no tronco cortado, surgiu porque:**
  (A) No caule existem pequenos espaços, as lenticelas, entre as células da periderme, os quais permitem a ocorrência de trocas gasosas e é por onde crescem
  (B) Houve o crescimento de tecidos a partir do periciclo do cilindro vascular, e a estrutura assim originada empurra para fora o córtex e a epiderme.
  (C) A gema lateral saiu do estado de dormência até
```

## P7009-Q041
- recorte: `_banco/pendentes/puc_sp/P7009-Q041.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; 3 alternativas encontradas (esperado 4); alternativas fora do padrão A–E

```
{{img:1}}

Durante o século XIX o problema da mão de obra escrava foi se intensificando não apenas no Brasil, como em diversaspartesdomundo.Muitoseatribuiissoàspressões britânicas,sobreaescravidãocadavezmaisconstantes.

**Assinale a alternativa que melhor indique uma razão para tais pressões e uma consequência diretamente**
  (A) A Revolução Industrial, sobretudo em sua segunda fase, gerou consumidor. No Brasil buscaram-se alternativas nos imigrantes europeus, e as leis abolicionistas foram seguindo seu curso
  (B) Uma preocupação humanitária que sempre delineou as relações
  (C) Uma forte preocupação com as mortes que vinham ocorrendo nos chamados “navios tumbeiros”. Esse contexto foi refletido por aqui, por meios da criação de regras claras de bom convívio entre brancos e negros africanos que vinham trabalhar em

imediata abolição da escravatura.
```

## P7009-Q045
- recorte: `_banco/pendentes/puc_sp/P7009-Q045.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

do capitalismo mundial. **Nossa derrota esteve sempre implícita na vitória alheia, nossa riqueza gerou sempre a nossa pobreza para alimentar a prosperidade**

**em sucata e os alimentos se convertem em veneno.**

Eduardo Galeano, importante jornalista e intelectual uruguaio, se alinhava ao grupo dos pensadores de esquerda da América Latina. Percebem-se sinais desses elementos no fragmento acima. Esses sinais representam uma visão comum da historiografia latino-americana. **Assinale a alternativa que melhor**
  (A) A América Latina foi explorada pelos europeus desde o século XVI, para atender a uma demanda por mercados consumidores e matérias primas, com forte predomínio
  (B) A visão que os europeus tinham da América condizia
  (C) A América “surgiu” no radar europeu para atender a uma
  (D) A América Latina foi ocupada, desde sempre, por elites estrangeiras que tinham o intuito de organizar suas atividades e administração coloniais no sentido estrito
```

## P7009-Q054
- recorte: `_banco/pendentes/puc_sp/P7009-Q054.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A Geografia, considerada uma ciência humana, assim como várias outras ciências, busca sua identidade através de conceitos, que por eles mesmos, contribuem na formação e fortalecimento do que seriam os objetos de estudo de cada ciência, seja ela humana, exata ou da natureza. Abaixo existem afirmações que se aproximam dos principais conceitos considerados geográficos. As afirmações não tem a finalidade de esgotar as discussões sobre esses conceitos, muito menos de apresentar uma definição incontestável. Servem para balizar a direção entre afirmação e conceito.

**Após a análise das afirmativas, assinale a alternativa que apresenta, respectivamente, o correspondente correto para as afirmações.**

I – Considerado um conceito chave para a geografia, é bastante abrangente e possui diferentes escalas de estudo.

II – Critérios específicos de classificação são peças fundamentais para a atuação eficiente deste conceito geográfico.

III - Afetividade e Identidade são palavras que ajudam a entender esse conceito, mais eficiente quando aplicado na escala local.

{{fonte:1}}

IV – Mais do que os outros conceitos, este necessita ser definido e delimitado, caso contrário perderá sua capacidade, na tentativa de compreender as relações existentes entre as diferentes sociedades.
  (A) Paisagem, Espaço, Lugar e Região.
  (B) Espaço, Região, Lugar e Território.
  (C) Região, Território, Espaço e Paisagem.
  (D) Espaço, Território, Lugar e Região.

A man cleans a solar panel installed on his rooftop for free by the government in China. Image: REUTERS/Stringer (12 Jan) When clean energy first made headway in the global scenario, questions were raised about how stable and scalable it was. At a macro level, un
```

## P7009-Q060
- recorte: `_banco/pendentes/puc_sp/P7009-Q060.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

**O quinto parágrafo afirma explicitamente que:**
  (A) Cada país deve construir suas próprias normas e
  (B) Deve ser compromisso dos governos apoiar
  (C) Observa-se haver, atualmente, um equilíbrio adequado entre competição de um lado e incentivos de outro.
  (D) Bons retornos financeiros têm sido garantidos para investidores em energia limpa.
```

## P7009-Q069
- recorte: `_banco/pendentes/puc_sp/P7009-Q069.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; há texto depois das alternativas (“Leia o poema a seguir, extraído de *Claro enigma*,”): conferir se é desta questão

```
{{img:1}}

{{fonte:1}}

**No Texto I, Alfredo Bosi destaca a particularidade do foco narrativo criado por Machado de Assis em** ***Memórias póstumas de Brás Cubas*****. Dentre os traços característicos do narrador desse romance, a leitura do Texto II permite destacar a presença de:**
  (A) leitor incluso em “e nisto faço o seu maior elogio”.
  (B) metalinguagem em “razão a que se não pode negar
  (C) cinismo em “poderia dever algumas atenções, mas não devia um real a ninguém”.
  (D) sarcasmo em “o sestro de mandar para os jornais a notícia de um ou outro beneficio que praticava”.
```

## P7009-Q073
- recorte: `_banco/pendentes/puc_sp/P7009-Q073.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{fonte:1}}

{{fonte:2}}

**No primeiro parágrafo do texto 1, o efeito de sentido instaurado pelo emprego dos advérbios “necessariamente” e “provavelmente”, assinala, na ordem em que são empregados,**
  (A) a contingência de uma hipótese sempre ser imperfeita; a certeza de que essa hipótese não é

{{img:1}}
  (B) o inconteste juízo de valor de uma hipótese não
  (C) a necessidade de ser comprovada uma hipótese
  (D) a ideia de imperfeição de toda hipótese; a certeza de [...] Num tempo de homens-bomba, atentados terroristas, manifestações racistas, ações extremistas, pensar o fanatismo é atual, relevante e urgente. [...] Os fanáticos, como nos explica o escritor Amós Oz, são “aqueles que acreditam que o fim, qua
```

## P7009-Q078
- recorte: `_banco/pendentes/puc_sp/P7009-Q078.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

**No primeiro parágrafo do texto 2, está registrado que “há fanáticos e fanáticos”, de modo a manifestar duas**
  (A) a dos que gostam exacerbadamente de algo; a dos
  (B) a dos que são partidários dos prazeres sem compromisso; a dos que rechaçam quaisquer formas
  (C) a dos que são adeptos do que consideram como coisas prazerosas; a dos que negam os prazeres da
  (D) a dos que apreciam algo com exagero; a dos
```

## P7011-Q003
- recorte: `_banco/pendentes/puc_sp/P7011-Q003.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Um professor de matemática, observando a tabela de classificação de um campeonato de futebol, percebeu que a pontuação dos 4 primeiros colocados, a<sub>1</sub>, a<sub>2</sub>, a<sub>3</sub> e a<sub>4</sub>, formava, nesta ordem, uma progressão aritmética de razão -3. Percebeu também, que o número de gols sofridos por eles formava a sequência b<sub>1,</sub>b<sub>2</sub>, b<sub>3</sub> e b<sub>4</sub>, sendo que, b<sub>2</sub>, b<sub>3</sub> e b<sub>4</sub>, nesta ordem, era uma progressão geométrica crescente.

Sabe-se que:

• b<sub>1</sub> = 0;  
• b<sub>2</sub> = a<sub>4</sub>;  
• a<sub>2</sub> + a<sub>4</sub> = b<sub>2</sub>. b<sub>3</sub> . b<sub>4</sub> = 8

**Nessas condições, a soma do número de gols sofridos pelos 4 primeiros colocados era**
  (A) 6.

{{img:1}}
  (B) 7.
  (C) 8.
  (D) 9.
```

## P7011-Q006
- recorte: `_banco/pendentes/puc_sp/P7011-Q006.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

{{img:2}}

**diagonal principal da matriz C é igual a**

```

## P7011-Q010
- recorte: `_banco/pendentes/puc_sp/P7011-Q010.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

O gráfico a seguir, descreve o comportamento da temperatura de uma amostra de certo material, em função do tempo. **Determine, na escala Fahrenheit, a variação de temperatura sofrida pela amostra, desde 1h30min até**

```

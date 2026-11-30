# Mutirão fmj — hífen (30 questões)

Palavra dividida no fim da linha. Confira no recorte se o hífen é da palavra (guarda-chuva) ou só da quebra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmj.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6301-Q014
- recorte: `_banco/pendentes/fmj/P6301-Q014.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir

```
Sobre a função de diferentes estruturas presentes nos animais vertebrados, é correto afirmar que
  (A) a bexiga natatória encontrada nos peixes ósseos não pulmo-nados auxilia na respiração e na flutuabilidade desses animais.
  (B) as aves voadoras possuem sacos aéreos, que reservam ar, dissipam o calor gerado durante o voo e reduzem a densidade do corpo.
  (C) os sapos possuem glândulas paratoides, produtoras de um óleo impermeabilizante para a pele que auxilia na ectoter-mia.
  (D) o cordão umbilical, encontrado durante o desenvolvimento embrionário da maioria dos mamíferos, protege mecanicamente o feto e garante as trocas de substâncias entre feto e mãe.
  (E) o osso quadrado encontrado na cabeça das serpentes permite maior rapidez no deslocamento corpóreo e melhora na percepção dos sons.
```

## P6305-Q005
- recorte: `_banco/pendentes/fmj/P6305-Q005.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Uma área comunitária foi decorada com bandeirinhas verdes e amarelas para os jogos da Copa do Mundo. Para confeccio-ná-las, foram recortadas regiões triangulares AED de folhas retangulares congruentes ABCD, conforme mostra a figura.

{{img:1}}

drados, da região triangular recortada é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) **R A S C U N H O**

{{img:6}}
```

## P6305-Q034
- recorte: `_banco/pendentes/fmj/P6305-Q034.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
O gráfico mostra a curva obtida em um teste de hemossedi-mentação (VHS), o qual indica a sedimentação (em milímetros) das hemácias de uma amostra de sangue, em função do tempo (em minutos).

{{img:1}}

Tomando x como uma escala de tempo, tem-se que t<sub>1</sub> = x, t<sub>2</sub> = 3x e t<sub>3</sub> = 4x.

É correto afirmar que, entre t<sub>0</sub> e t<sub>3</sub>, a taxa de variação da sedimentação é
  (A) menor entre t<sub>0</sub> e t<sub>1</sub> e maior entre t<sub>1</sub> e t<sub>2</sub>.
  (B) maior entre t<sub>0</sub> e t<sub>1</sub> e menor entre t<sub>2</sub> e t<sub>3</sub>.
  (C) menor entre t<sub>1</sub> e t<sub>2</sub> e maior entre t<sub>2</sub> e t<sub>3</sub>.
  (D) menor entre t<sub>0</sub> e t<sub>1</sub> e maior entre t<sub>2</sub> e t<sub>3</sub>.
  (E) maior entre t<sub>1</sub> e t<sub>2</sub> e menor entre t<sub>2</sub> e t<sub>3</sub>.
```

## P6305-Q064
- recorte: `_banco/pendentes/fmj/P6305-Q064.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Considere duas situações de hidratação do gesso: por reação com vapor de água e por reação com água líquida. Sabendo que nas duas situações foram utilizadas quantidades iguais de gesso, à mesma temperatura e pressão, e que as hidrata-ções foram completas, é correto afirmar que a hidratação por reação com vapor de água, em comparação à hidratação por reação com água líquida,
  (A) teve a mesma velocidade.
  (B) foi mais endotérmica.
  (C) requereu maior massa de água.
  (D) foi mais exotérmica.
  (E) produziu maior massa de produto.
```

## P6305-Q073
- recorte: `_banco/pendentes/fmj/P6305-Q073.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Sobre a construção do texto, é correto afirmar que:
  (A) no trecho “a falha do canino esquerdo que prometeu a **si** mesma arrumar no dentista”, o termo destacado é pronome reflexivo e indica que a ação verbal recai sobre o sujeito.
  (B) no trecho “botar os olhos nele embora o procurasse por todo o salão e **com tal empenho**”, a expressão destacada exprime circunstância adverbial de causa.
  (C) no trecho “É que ele saiu logo depois da valsa **todo** atra-cado com uma moreninha”, o termo destacado é pronome indefinido e tem a função de expor de modo impreciso a atitude de Antenor.
  (D) no trecho “atracado com uma moreninha de frente única, informou **com ar distraído**”, a expressão destacada exprime circunstância adverbial de afirmação.
  (E) no trecho “arrumar no dentista do Rôni, o Doutor Élcio, **isso** se subisse de ajudante pra cabeleireira”, o termo destacado é pronome demonstrativo e refere-se à decisão da protagonista de amar Antenor para sempre.
```

## P6305-Q075
- recorte: `_banco/pendentes/fmj/P6305-Q075.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir

```
Interpretando o soneto, é correto afirmar que o eu lírico
  (A) sente-se apaziguado, pois, ao longo de suas reflexões, vê as incertezas a respeito da mulher amada se dissi-parem.
  (B) decide esquecer para sempre a mulher que o abandonou, uma vez que está cansado de há tempos se angus-tiar à sua espera.
  (C) busca, em meio ao silêncio da noite, um interlocutor que lhe dê respostas e amenize seu sofrimento diante de dúvidas cruciais.
  (D) tem consciência de que sua solidão e tristeza contrastam com a vivacidade e a agitação do ambiente em que ele se encontra.
  (E) omite referências a sensações auditivas, pois deseja enfatizar a intensidade do silêncio que o oprime durante a madrugada.
```

## P6311-Q052
- recorte: `_banco/pendentes/fmj/P6311-Q052.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
O momento decisivo na construção da figura de Bolívar aconteceu, em 1842, quando o governo venezuelano resgatou o político banido, desterrado, morto no exílio e o transfi-gurou em herói nacional injustiçado e vítima de intrigas do seu tempo. Seus restos mortais foram transladados da ilha de Santa Marta para Caracas com toda a pompa.

{{fonte:1}}

Com base no processo tratado pelo texto, é correto concluir que Simón Bolívar
  (A) liderou os escravos na luta pela independência hispano- -americana e, graças a isso, pôde se equiparar aos grandes heróis populares de seu tempo.
  (B) teve importância bastante reduzida nas lutas de independência na América Hispânica, mas, apesar disso, foi heroicizado pelas classes dominantes venezuelanas.
  (C) foi vitorioso em todas as suas lutas políticas e militares, derrotou a dominação espanhola na América e, devido a isso, mereceu tornar-se o maior herói do continente.
  (D) participou intensamente da luta de independência hispano-americana, conheceu vitórias e derrotas e, posteriormente à sua morte, foi transformado em herói venezuelano.
  (E) combateu o colonialismo espanhol na Venezuela, enfrentou a resistência dos indígenas, mas, a despeito disso, jamais foi reconhecido como herói em seu país natal.
```

## P6311-Q053
- recorte: `_banco/pendentes/fmj/P6311-Q053.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
“Uma casa dividida contra si mesma não subsistirá.” Acredito que esse governo, meio escravocrata e meio livre, não poderá durar para sempre. Não espero que a União se dissolva; não espero que a casa caia; mas espero que deixe de ser dividida. Ela se transformará só numa coisa, ou só na outra.

{{fonte:1}}

Pronunciado por Abraham Lincoln em 1858, esse discurso abordava a
  (A) divisão econômica entre Norte e Sul dos EUA, que diferiam quanto ao tipo de mão de obra e produção econômica.
  (B) inevitabilidade do fim da União caso não houvesse uma solução para os diferentes projetos econômicos do Sul e do Norte dos EUA.
  (C) necessidade de dominação do Sul pelo Norte, como forma de manter o país unido e forte frente às outras nações do mundo.
  (D) divisão política entre Norte e Sul dos EUA, que oscila-vam entre a escolha de um modelo republicano ou de um modelo monarquista.
  (E) busca por uma solução pacífica para as divergências sociais entre o Norte latifundiário e o Sul de pequenas propriedades.
```

## P6311-Q072
- recorte: `_banco/pendentes/fmj/P6311-Q072.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir

```
Leia-o para responder às questões de **70** a **73**.

Desembarcamos  
os ferros foram lançados  
no porto e nos pulsos  
enquanto fomos expulsos  
da vida e do continente  
estando sujeitos ao pulsar  
de incríveis sentimentos  
e ao sabor

das ondas e das contingências

rondamos em redor

das continências dos guardas.

Depois da viagem  
da travessia e do enjoo

nos colocaram em uma sala

tiraram nossa roupa

nos revistaram, nos vestiram

nos revestiram de oco  
e fizeram a chamada.

Ganhei um número de registro

e por um instante  
perdi as esperanças.

{{fonte:1}}

Assinale a alternativa que reescreve a última estrofe do poema sem prejuízo ao sentido original.
  (A) adquiri um número de registro / e por um instante / cedi às esperanças.
  (B) recebi um número de registro / e por um instante / aban-donei as esperanças.
  (C) defini um número de registro / e por um instante / me desfiz das esperanças.
  (D) escolhi um número de registro / e por um instante / renun-ciei às esperanças.
  (E) acatei um número de registro / e por um instante / reco-brei as esperanças.
```

## P6315-Q020
- recorte: `_banco/pendentes/fmj/P6315-Q020.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir

```
Os ciclos reprodutivos das plantas apresentam semelhanças e diferenças quanto à fecundação e ao destino do zigoto. É correto afirmar que, no ciclo reprodutivo
  (A) das samambaias, a água serve de meio para conduzir o anterozoide do gametófito masculino até a oosfera no gametófito feminino, que, fecundada, origina o esporófito.
  (B) dos musgos e das samambaias, a água permite a fecundação da oosfera pelo anterozoide no gametófito que é temporário, formando o embrião que se desenvolve no esporófito permanente.
  (C) das laranjeiras, o tubo polínico direciona dois núcleos gaméticos até o óvulo, um deles fecunda a oosfera e origina o embrião, e o outro se une aos núcleos polares, formando o endosperma triploide.
  (D) dos musgos, a água serve de meio para conduzir o an-terozoide até a oosfera, que, fecundada, origina o gametófito masculino que se desenvolve sobre o esporófito feminino.
  (E) das araucárias, o tubo polínico direciona duas células es-permáticas até o óvulo, uma fecunda a oosfera e origina o embrião, e a outra se une ao núcleo do endosperma, que passa a ser diploide.
```

## P6315-Q027
- recorte: `_banco/pendentes/fmj/P6315-Q027.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
O “imperativo das exportações”, resultado da combinação de uma política neoliberal hegemônica com o domínio da lógica financeira, tem estimulado o aumento das exportações de *commodities* agrícolas. Evidencia-se uma “commoditiza-ção” não só da economia, mas também do território.

{{fonte:1}}

A prática da agricultura analisada no excerto tem gerado no espaço agrário brasileiro
  (A) uma subordinação do campo ao capital industrial, uma vez que promove a especialização produtiva e a transformação do espaço, a partir de investimentos públicos e privados, segundo a lógica do mercado externo.
  (B) um aperfeiçoamento tecnológico, com a adoção de um conjunto de técnicas científicas-informacionais e de investimentos difusos do capital privado para produzir uma agricultura de precisão pautada no abastecimento do mercado interno.
  (C) uma ampliação das linhas de créditos, uma vez que o mercado financeiro globalizado tende a investir em projetos agroindustriais e complexos produtivos sustentáveis, voltados à internacionalização de práticas agrícolas com baixa emissão de carbono.
  (D) uma modernização da estrutura logística, uma vez que a redução do chamado Custo Brasil tem potencializado uma competitividade significativa dos gêneros agrícolas nacionais e tem ampliado a exportação nacional de cereais, como o trigo.
  (E) um aumento da produtividade, uma vez que a expansão da nova fronteira agrícola para a região Sul e a adoção do sistema de integração lavoura-pastagem incorporam novas práticas de uma produção intensiva em capital e tecnologia.
```

## P6315-Q041
- recorte: `_banco/pendentes/fmj/P6315-Q041.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Leia o anúncio.

{{img:1}}

Lupa de bancada com luminária, lente de vidro óptico com aumento de 5 vezes, com lâmpadas de led e braços balan-ceados por molas extensíveis.

{{fonte:1}}

Considere que o “aumento de 5 vezes” signifique imagem direita e 5 vezes maior do que o objeto quando este se encontra a 20 cm da lente. A distância focal dessa lente é
  (A) 20 cm.
  (B) 17 cm.
  (C) 100 cm.
  (D) 10 cm.
  (E) 25 cm.
```

## P6315-Q045
- recorte: `_banco/pendentes/fmj/P6315-Q045.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Leia o documento que descreve métodos de médicos famosos de Alexandria, no período helenístico (século III a.C.).

Além disso, como as dores e diversas espécies de doenças nascem nas partes internas do corpo, eles sustentam que ninguém pode aplicar remédios nessas partes se as ignorar. Por isso é necessário abrir os cadáveres humanos e examinar-lhes as vísceras e intestinos. Heró-file e Erasístrato fizeram isso da melhor maneira possível: abriram corpos de homens vivos – criminosos que os reis haviam retirado da condenação ao cárcere – e observaram, enquanto esses indivíduos ainda respiravam, as partes que a natureza havia ocultado até então.

{{fonte:1}}

O documento revela
  (A) a contradição entre a ciência experimental e a resignação dos homens às determinações dos deuses.
  (B) o descompasso entre a intenção de curar as pessoas e a religião, que proibia o estudo em cadáveres.
  (C) o avanço da medicina babilônica, que superava os conhecimentos dos contemporâneos gregos.
  (D) a obtenção de conhecimentos de anatomia a partir de práticas que podiam resultar na morte de seres humanos.
  (E) a combinação de elementos culturais gregos e romanos a fim de desenvolver a ciência no império que Roma formara.
```

## P6315-Q052
- recorte: `_banco/pendentes/fmj/P6315-Q052.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Em 1917, o país passou a ter uma Constituição com várias inovações, como: leis sociais que favoreciam os trabalhadores urbanos, legislação agrária concedendo terras aos camponeses, educação laica, nacionalização das terras e do subsolo. A Constituição de 1917 encerrou, de certo modo, o processo revolucionário iniciado em 1910, embora muitos in-sistissem na necessidade de a revolução avançar.

{{fonte:1}}

O excerto trata
  (A) do resultado político da Revolução Cubana.
  (B) do contexto gerador da Revolução Sandinista.
  (C) dos fatores do golpe militar no Chile.
  (D) dos motivos da “guerra suja” na Argentina.
  (E) do desfecho da Revolução Mexicana.
```

## P6315-Q065
- recorte: `_banco/pendentes/fmj/P6315-Q065.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
A equação representa a combustão completa de um monoál-cool saturado (A).

{{img:1}}

A + O<sub>2</sub>  
3CO<sub>2</sub> + 4H<sub>2</sub>O

A fórmula molecular desse monoálcool é
  (A) C<sub>3</sub>H<sub>8</sub>O
  (B) C<sub>3</sub>H<sub>6</sub>O
  (C) C<sub>4</sub>H<sub>8</sub>O
  (D) C<sub>3</sub>H<sub>8</sub>O<sub>2</sub>
  (E) C<sub>3</sub>H<sub>6</sub>O<sub>2</sub>
```

## P6320-Q035
- recorte: `_banco/pendentes/fmj/P6320-Q035.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Em 1848, a onda revolucionária ganhou força, e por todo o continente europeu ergueram-se barricadas e proclama-ram-se repúblicas. Os povos fizeram valer o direito de autodeterminação e de se tornarem Estados-nações.

Apesar do fracasso dos movimentos revolucionários de 1848, os processos de unificação política da Península Itálica e dos Estados alemães estavam lançados.

{{fonte:1}}

Esses processos de unificação estiveram ligados, respectivamente,
  (A) ao crescimento industrial a partir da união aduaneira e à expansão da ética protestante que orientou o imperialismo.
  (B) ao poderio político do Império Austríaco e ao expansionismo do Império Russo, formado por inúmeras nacionalidades.
  (C) ao desencadeamento dos movimentos de independência na América Hispânica e à extinção da Santa Aliança.
  (D) ao movimento migratório para a América e ao surgimento de nova potência que rompeu o equilíbrio europeu.
  (E) ao avanço dos ideais anarquistas no movimento operário e à afirmação da República Francesa na Europa.
```

## P6320-Q036
- recorte: `_banco/pendentes/fmj/P6320-Q036.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Observe a charge de Ângelo Agostini, publicada em 1883.

{{img:1}}

Porteiro: “Queira perdoar, mas... com aquele negrinho não pode entrar”.

Pedro II: “Mas é que eu não posso separar-me dele: é quem me veste, quem me dá de comer, quem... quem me serve de todo afinal!”

Porteiro: “É que... Enfim, em atenção às ilustres qualidades pessoais de tão sábio soberano, creio que as nações civilizadas não duvidarão em admiti-lo.”

{{fonte:1}}

A charge revela uma contradição da sociedade brasileira, na medida em que
  (A) o governo financiava a participação em congressos internacionais, ocultando o legado escravista.
  (B) o movimento abolicionista defendia a tradição monárquica, alicerçada no trabalho escravo.
  (C) o monarca não demonstrava qualquer preconceito racial, apesar de preservar a escravidão.
  (D) o imperador resistia aos avanços científicos no país, ape-gando-se ao passado colonial escravocrata.
  (E) o escravismo persistia, em meio à modernização tecnológica do período, apoiada pelo imperador.
```

## P6320-Q049
- recorte: `_banco/pendentes/fmj/P6320-Q049.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
d, late middle age for this type of animal. He is now 43, a longevity record for the species, according to the study, and the equivalent of a human living to 130.

In the second study, published in *Science Translational* *Medicine*, a research team led by gerontologist Valter Longo at the University of Southern California (U.S.C.) suggests it is possible to gain anti-aging benefits without signing up for a lifetime of hunger. Instead, a “fasting-mimicking diet,” practiced just five days a month for three months – and repeated at intervals as needed – is “safe, feasible and effective in reducing risk factors for aging and age-related diseases.”

Some researchers, however, still find the calorie-restriction argument unpersuasive. Leslie Robert, a biochemist and physician at the University of Paris who was not involved in the two new studies, says pharmaceutical approaches offer greater anti-aging potential than “inefficient and apparently harmful” diets. The important thing, adds Luigi Fontana, a longevity researcher at the Washington University School of Medicine in Saint Louis who also was not involved in the new work, is “if you’re doing a healthy diet, exercising, everything good, without doing anything extreme, without making life miserable by counting every single calorie.”

{{fonte:1}}

In the excerpt from the fifth paragraph “still find the calorie-restriction argument **unpersuasive**”, the word in bold can be replaced, without changing the meaning of the sentence, by
  (A) unacademic.
  (B) reasonable.
  (C) strong.
  (D) plausible.
  (E) unconvincing.
```

## P6324-Q033
- recorte: `_banco/pendentes/fmj/P6324-Q033.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
[...] até agora éramos tratados como escravos, o que é uma vergonha, pois, com o seu precioso sangue, Jesus Cristo nos salvou a todos, tanto ao mais humilde pastor quanto ao mais nobre senhor, sem distinção. Por esse motivo, de-duzimos das Sagradas Escrituras que somos livres, e livres queremos ser. Não que queiramos ser totalmente livres, que não queiramos reconhecer autoridade alguma; não é isso que Deus nos ensina. [...]  
[...] preocupam-nos os serviços que somos obrigados a prestar e que aumentam dia a dia. Exigimos que esse assunto seja examinado cuidadosamente, a fim de que não sejamos sobrecarregados [...].

{{fonte:1}}

O referido manifesto, escrito em 1525, apresenta reivindicações dos camponeses no contexto das Reformas Religiosas. Suas exigências eram justificadas
  (A) pela obediência às leis humanas condicionada à fé cristã; um dos ideais dos movimentos heréticos do período.
  (B) pela imposição de uma rigorosa disciplina moral como guia para a castidade; uma das ideias difundidas por líderes religiosos da época.
  (C) pelo desapego aos bens materiais como meio de professar o voto de pobreza; uma das teses de John Huss.
  (D) pela livre interpretação da Bíblia pelos fiéis; um dos princípios defendidos por Martinho Lutero.
  (E) pela predestinação à salvação; um dos dogmas propagados por João Calvino.
```

## P6324-Q039
- recorte: `_banco/pendentes/fmj/P6324-Q039.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Analise o discurso de posse do presidente Juscelino Kubitschek, no Tribunal Superior Eleitoral, realizado em 27 de janeiro de 1956.

Não duvidamos, mesmo nas horas mais difíceis, que o nosso país já estivesse amadurecido suficientemente para que as regras e fundamentos da moral e do direito resistis-sem a toda sorte de desregramentos da paixão. O ato de hoje, neste Tribunal, fortalece o princípio de que não vinga mais entre nós o arbítrio e de que a lei é forte. Só se podem incluir, aliás, no número dos países civilizados, aqueles em que as regras do jogo político são invioláveis, depois de aceitas. Só se podem considerar de fato constituídos em nação os povos para os quais a lei é objeto de acatamento, de limitação de sentimentos bruscos de desgoverno.

(www.biblioteca.presidencia.gov.br)

O discurso alude ao contexto histórico brasileiro marcado
  (A) pela ascensão de governos autoritários e pela despolitização da sociedade.
  (B) pelo suicídio de Getúlio Vargas e por grande instabilidade política.
  (C) pela repressão política aos movimentos sociais e pela eleição indireta do presidente.
  (D) pela renúncia de Jânio Quadros e por debates sobre o sistema de governo.
  (E) pelo *impeachment* do presidente Café Filho e por graves denúncias de corrupção.
```

## P6324-Q040
- recorte: `_banco/pendentes/fmj/P6324-Q040.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
{{img:1}}

{{fonte:1}}

A charge, publicada em 1981, representa o presidente João Batista Figueiredo (1979-1985) no contexto do processo de abertura política e pode ser interpretada como
  (A) a intenção do presidente em se aliar aos militares da linha dura para impedir o processo de redemocratização devido a uma conjuntura econômica desfavorável.
  (B) uma referência aos atos criminosos da extrema direita e ao insucesso do Plano Cruzado.
  (C) um desdobramento do clima de tensão provocado pela Crise dos Mísseis em Cuba e pelo aumento do preço internacional do petróleo.
  (D) a preocupação do presidente com o avanço da luta armada no país, fomentada pela recessão econômica.
  (E) uma combinação de dois traços aparentemente irrecon-ciliáveis: a ampliação da abertura política e o aprofundamento da crise econômica.
```

## P6324-Q058
- recorte: `_banco/pendentes/fmj/P6324-Q058.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
O calor gerado pelo reflexo do Sol nas janelas de um ar-ranha-céu em Londres foi responsável por derreter partes de um carro que estava estacionado próximo ao edifício. Esse fenômeno aconteceu devido ao design levemente curvo do edifício, como mostra a foto. Os reflexos dos raio solares convergiram, concentrando sua luz para o local no qual o carro estava estacionado.

{{img:1}}

{{fonte:1}}

De acordo com essas informações, pode-se afirmar que
  (A) a fachada do arranha-céu funcionou como um espelho côncavo e o carro situava-se próximo do ponto focal desse espelho.
  (B) a fachada do arranha-céu funcionou como uma lente divergente e o carro situava-se próximo do centro de curvatura dessa lente.
  (C) a fachada do arranha-céu funcionou como uma lente convergente e o carro situava-se próximo do ponto focal dessa lente.
  (D) a fachada do arranha-céu funcionou como um espelho convexo e o carro situava-se próximo do ponto focal desse espelho.
  (E) a fachada do arranha-céu funcionou como um espelho côncavo e o carro situava-se próximo do centro de curvatura desse espelho.
```

## P6330-Q010
- recorte: `_banco/pendentes/fmj/P6330-Q010.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
 muleta encostado,

Apenas mal se move e mal se arrasta?  
Oh! quanto estrago não lhe fez o tempo,  
O tempo arrebatado,

Que o mesmo bronze gasta!

Enrugaram-se as faces e perderam  
Seus olhos a viveza;  
Voltou-se o seu cabelo em branca neve;  
Já lhe treme a cabeça, a mão, o queixo,  
Nem tem uma beleza  
Das belezas que teve.

Assim também serei, minha Marília,  
Daqui a poucos anos,  
Que o ímpio tempo para todos corre.  
Os dentes cairão, e os meus cabelos.  
Ah! sentirei os danos,

Que evita só quem morre.

Mas sempre passarei uma velhice

Muito menos penosa.

Não trarei a muleta carregada:  
Descansarei o já vergado corpo

Na tua mão piedosa,  
Na tua mão nevada.

As frias tardes, em que negra nuvem

Os chuveiros não lance,  
Irei contigo ao prado florescente:

Aqui me buscarás um sítio ameno,

Onde os membros descanse,  
E ao branco Sol me aquente.

Apenas me sentar, então, movendo  
Os olhos por aquela

Vistosa parte, que ficar fronteira,  
Apontando direi: *Ali falamos,*

*Ali, ó minha bela,*  
*Te vi a vez primeira.*

Verterão os meus olhos duas fontes,  
Nascidas de alegria;  
Farão teus olhos ternos outro tanto;

Então darei, Marília, frios beijos

Na mão formosa e pia,

Que me limpar o pranto.

Assim irá, Marília, docemente

Meu corpo suportando  
Do tempo desumano a dura guerra.

Contente morrerei, por ser Marília  
Quem, sentida, chorando,  
Meus baços olhos cerra.

{{fonte:1}}

O verso em que o objeto direto e o objeto indireto estão ante-postos ao verbo é:
  (A) “Aqui me buscarás um sítio ameno,” (5<sup>a</sup> estrofe)
  (B) “Mas sempre passarei uma velhice” (4<sup>a</sup> estrofe)
  (C) “Já lhe treme a cabeça, a mão, o queixo,” (2<sup>a</sup> estrofe)
  (D) “Apenas mal se move e mal se arrasta?” (1<u><sup>a</sup></u> estrofe)
  (E) “Oh! quanto estrago não lhe fez o tempo,” (1<sup>a</sup> estrofe)
```

## P6330-Q022
- recorte: `_banco/pendentes/fmj/P6330-Q022.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Crises geograficamente localizadas têm sido endêmicas na história do capitalismo. Esgota-se o minério, a mina fecha e uma cidade fantasma é deixada para trás. A fábrica local vai à falência por alguma razão e quase todos ficam desempregados. Tais crises localizadas podem desencadear uma espiral fora de controle e criar crises globais da ordem geográfica e econômica.

{{fonte:1}}

De acordo com a análise do autor, as crises econômicas globais
  (A) constituem um marco no sistema comercial, que fortalece as políticas nacionalistas dos mercados.
  (B) estabelecem uma concentração espacial da riqueza, que estimula a recuperação dos mercados fragilizados.
  (C) consolidam organismos internacionais, que promovem o controle financeiro no capitalismo.
  (D) consolidam uma dinâmica multiescalar, que envolve a inserção de cada país na Divisão Internacional do Trabalho.
  (E) diminuem a circulação de bens e capitais, o que reesta-belece o mercado de trabalho.
```

## P6330-Q037
- recorte: `_banco/pendentes/fmj/P6330-Q037.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
A Constituição de 1934 refletia os esforços moderniza-dores e democratizantes dos deputados — a racionalização da autoridade, a manutenção do federalismo, o reforço para o desenvolvimento das instituições políticas, a inclusão de novos setores sociais por meio de um processo eleitoral mais alargado. Mas ela também expunha os limites dessa mesma República, que continuavam em vigência após 1930.

{{fonte:1}}

Entre os limites impostos pela Constituição de 1934, encontravam-se
  (A) a conservação da estrutura agrária do país e a exclusão dos analfabetos do processo eleitoral.
  (B) a possibilidade de o Poder Executivo decretar a dissolução do Congresso Nacional e a proibição do direito de greve aos trabalhadores.
  (C) a manutenção do poder das oligarquias regionais por meio do federalismo e a restrição do voto aos homens maiores de 21 anos.
  (D) a adoção do bipartidarismo e a eleição dos membros do Poder Executivo por um Colégio Eleitoral.
  (E) a forte centralização administrativa e a instituição de eleições indiretas com voto censitário.
```

## P6334-Q009
- recorte: `_banco/pendentes/fmj/P6334-Q009.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
 perto de chegar ao seu objetivo final, a compreensão de toda a Natureza. Para a surpresa de muitos, experimentos revelaram fenômenos que não podiam ser explicados pelas teorias da chamada era clássica. Não se sabia, por exemplo, se átomos eram ou não entidades reais, já que a física clássica previa que seriam instáveis. Gradualmente, ficou claro que uma nova física era necessária para lidar com o mundo do muito pequeno. Mas que física seria essa? Ninguém queria mudanças muito radicais. Ou quase ninguém.

A primeira ideia da nova era veio de Max Planck. Eis como Planck relatou em 1900 seu estado emocional ao propor a ideia do quantum (o menor valor que certas grandezas físicas podem apresentar): “Resumidamente, posso descrever minha atitude como um ato de desespero, já que por natureza sou uma pessoa pacífica e contrária a aventuras irresponsáveis.” O uso da palavra “desespero” é revelador. Planck viu-se forçado a propor algo novo, que ia contra tudo o que havia aprendido até então e que acreditava ser correto sobre a Natureza. Abandonar o velho e propor o novo requer muita coragem intelectual. E muita humildade, algo que faltava aos que achavam que a física estava quase completa. Planck sabia que a física tem como missão explicar o mundo natural, mesmo que a explicação contrarie nossas ideias preconcebidas. Nunca devemos arrogar que nossas ideias tenham precedência sobre o que a Natureza nos diz.

{{fonte:1}}

Exerce a função sintática de objeto direto o termo sublinhado em:
  (A) “Para a surpresa de muitos, experimentos revelaram fenômenos <u>que</u> não podiam ser explicados pelas teorias da chamada era clássica.” (2<sup>o</sup> parágrafo)
  (B) “Muitas vezes, quando experimentos revelam novos aspectos da Natureza <u>que</u> sequer haviam sido conjectura-dos, a sensação de tatearmos no escuro pode levar ao desespero.” (1<u><sup>o</sup></u> parágrafo)
  (C) “Planck viu-se forçado a propor algo novo, <u>que</u> ia contra tudo o que havia aprendido até então e que acreditava ser correto sobre a Natureza.” (3<sup>o</sup> parágrafo)
  (D) “A premissa da ciência é a nossa ignorância, nossa vulnerabilidade em relação ao desconhecido, ao <u>que</u> não sabemos.” (1<u><sup>o</sup></u> parágrafo)
  (E) “E muita humildade, algo <u>que</u> faltava aos que achavam que a física estava quase completa.” (3<sup>o</sup> parágrafo)
```

## P6339-Q003
- recorte: `_banco/pendentes/fmj/P6339-Q003.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; há texto depois das alternativas (“Leia o trecho inicial do conto “História interromp”): conferir se é desta questão

```
{{fonte:1}}

O uso reiterado de frases nominais colabora no poema para a produção de
  (A) descrições exatas que visam reproduzir com perfeição os objetos do mundo real.
  (B) uma linha de tempo que organiza e esclarece para o leitor os fatos expostos pelo eu lírico.
  (C) uma atmosfera onírica, sugerida por imagens que se sobrepõem sem ordenamento temporal.
  (D) imagens nítidas de objetos isolados, que passam a ideia de concretude e solidez.
  (E) uma ideia de verdade absoluta que só pode ser atingida pela argumentação racional.
```

## P6339-Q027
- recorte: `_banco/pendentes/fmj/P6339-Q027.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Observe a imagem divulgada no período de preparação para a realização da 26<sup>a</sup> Conferência das Partes sobre as Mudanças Climáticas da ONU (COP26), em Glasgow.

{{img:1}}

{{fonte:1}}

Na COP 26, os líderes mundiais irão avaliar e discutir os próximos passos para a completa implementação dos compromissos internacionais sobre as mudanças climáticas.

O tratado internacional, que corresponde ao compromisso multilateral para o clima, e uma ação prioritária para viabilizar o ato apresentado na imagem são:
  (A) o Acordo de Paris e o incentivo público à transformação dos valores ambientais das populações locais para a redução das emissões de gases.
  (B) a Convenção da Basileia e o fomento de políticas de investimento por méritos aos setores econômicos que retêm os gases causadores do efeito estufa.
  (C) o Protocolo de Kyoto e a consolidação de políticas inovadoras de descarbonização para ampliar o sequestro de gases do efeito estufa.
  (D) o Protocolo de Cartagena e a efetivação de políticas mul-tissetoriais para o financiamento de pesquisas científicas sobre o aquecimento global.
  (E) o Acordo de Viena e a ampliação da rede de monitoramento por satélites para verificar de forma eficiente o equilíbrio entre as zonas de emissões e captura das emissões de gases.
```

## P6339-Q031
- recorte: `_banco/pendentes/fmj/P6339-Q031.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
No século XII, os deveres do vassalo foram fixados pelo costume, antes de serem transformados em sistema jurídico no final da Idade Média pelos *feudistas*, juristas da feudali-dade. O vassalo, antes de entrar em posse do feudo, devia prestar o juramento de homenagem, seguindo a forma tradicional: de joelhos, mãos nas mãos do senhor, ele se declarava *o homem* do senhor, e se engajava a lhe servir.

{{fonte:1}}

O sistema de vassalagem
  (A) impediu a expansão das atividades da burguesia mercantil para além dos limites das cidades medievais.
  (B) permitiu a conciliação de uma estrutura política descentralizada com uma rede de defesa mútua entre os senhores.
  (C) associou o estamento servil à cavalaria medieval na defesa do continente europeu contra as invasões muçulmanas.
  (D) favoreceu a manutenção de um clima de paz entre os cavaleiros no período de crise da economia senhorial.
  (E) originou o exército das monarquias europeias no processo de formação dos governos absolutistas.
```

## P6344-Q026
- recorte: `_banco/pendentes/fmj/P6344-Q026.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Quando, finalmente, o Pangeia se quebrou e os blocos continentais começaram a se separar, há 150-140 milhões de anos, os processos erosivos das áreas emersas carrea-ram material rochoso intemperizado para os oceanos. Esses materiais rochosos foram depositados nas margens continentais, em ambiente de águas rasas, para dar forma às rochas. Estas se sobrepuseram uma a uma em pacotes espessos sobre as primeiras rochas acumuladas, originalmente ricas em matéria orgânica. No curso de milhões de anos, essas primeiras rochas, estando em maior profundidade, foram aquecidas e transformaram gradativamente a matéria orgânica.

{{img:1}}

{{fonte:1}}

De acordo com o excerto e a partir da análise da figura, o recurso natural e o tipo de rocha, representados, respectivamente, por 1 e 2, correspondem
  (A) ao petróleo e à rocha sedimentar.
  (B) ao petróleo e à rocha metamórfica.
  (C) ao sal-gema e à rocha detrítica.
  (D) ao carvão mineral e à rocha metamórfica.
  (E) ao carvão mineral e à rocha magmática.
```

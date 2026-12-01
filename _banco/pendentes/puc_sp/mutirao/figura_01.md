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

## P6988-Q015
- recorte: `_banco/pendentes/puc_sp/P6988-Q015.png`
- motivos: imagem 3 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
{{img:1}}

{{img:2}}

{{img:3}}
  (A) 96 km.
  (B) 102 km.
  (C) 118 km.
  (D) 192 km.
  (E) 204 km.

{{img:4}}
```

## P6991-Q010
- recorte: `_banco/pendentes/puc_sp/P6991-Q010.png`
- motivos: figura na pág. 6 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
– *Mas ouço eu... Espera.... é Frei Dinis; conheço-lhe*

*os passos.*

*Mal a velha acabava de pronunciar este nome,* *surdiu, de trás de umas oliveiras que ficam na volta* *da estrada, da banda de Santarém, a figura seca, alta* *e um tanto curvada de um religioso franciscano que,* *abordoado em seu pau tosco, arrastando as suas* *sandálias amarelas e tremendo-lhe na cabeça o seu* *chapéu alvadio, vinha em direção para elas.*

O trecho acima integra o romance **Viagens na Minha Terra**, de Almeida Garrett. Apresenta o personagem Frei Dinis, de quem <u>**NÃO**</u> se pode afirmar que era
  (A) terrível frade que, nas sextas-feiras, se tornava o demônio vivo de uma mulher cega, como um vingador sobrenatural.
  (B) guardião de São Francisco de Santarém, o frade mais austero e o pregador mais eloquente daquele tempo.
  (C) Dinis de Ataíde, que se relaciona com uma mulher casada, com quem tem um filho que será seu próprio algoz e assassino.
  (D) assassino do marido e do irmão de sua amante, quando surpreendido em cilada armada por eles para o matarem.
  (E) pai de Carlos, a quem considera um maldito e entre os quais se ergue o abismo todo do inferno.

{{img:1}}
```

## P6991-Q012
- recorte: `_banco/pendentes/puc_sp/P6991-Q012.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
O texto abaixo é uma adaptação de um extrato do livro *“A Magia dos Números”*, de Paul Karlson – Coleção Tapete Mágico, XXXI – Editora Globo, 1961.

Devemos aos hindus algumas importantes contribuições para a Matemática como, por exemplo, “a descoberta do zero” ou, de modo mais geral, a introdução da notação numérica ainda em voga nos dias de hoje. Aos enunciados dos problemas hindus não faltam nem originalidade nem eloquência poética, conforme mostra o problema seguinte:

{{img:1}}

A resposta a tão curioso problema nos permite concluir que o total de abelhas de tal enxame é um número
  (A) quadrado perfeito.
  (B) divisível por 4.
  (C) múltiplo de 3.
  (D) primo.
  (E) maior do que 20.

{{img:2}}
```

## P6991-Q015
- recorte: `_banco/pendentes/puc_sp/P6991-Q015.png`
- motivos: figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Um artesão possui uma folha de papelão de formato retangular, cuja medida do comprimento é igual ao dobro da medida da largura, e pretende usá-la para construir uma caixa aberta, recortando em cada quina da folha um quadrado de 3 cm de lado. Sabendo que,

ao ficar pronta, o volume da caixa será de 324 cm<sup>3</sup>, então a área de sua superfície externa, em centímetros quadrados, será igual a:
  (A) 360
  (B) 358
  (C) 274
  (D) 268
  (E) 252

{{img:1}}
```

## P6991-Q020
- recorte: `_banco/pendentes/puc_sp/P6991-Q020.png`
- motivos: figura na pág. 10 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Uma caixa contém ***n*** esferas metálicas idênticas, **neutras** e apoiadas em suportes isolantes. Um aluno separa essas esferas em ***três*** agrupamentos que contêm quantidades iguais de esferas; os agrupamentos estão distantes entre si e foram nomeados por ***A***, ***B*** e ***C***. Nos agrupamentos ***A*** e ***B***, as esferas estão todas enfileiradas e encostadas umas com as outras. No agrupamento ***C***, as esferas também estão enfileiradas, porém bem distantes umas das outras. Após esse procedimento, o mesmo aluno, segurando pelo suporte isolante uma ***outra*** esfera metálica, inicialmente eletrizada com carga ***Q*** e idêntica às ***n*** esferas metálicas contidas nos agrupamentos ***A***, ***B*** e ***C*** , faz o contato sucessivo dessa esfera eletrizada com as esferas do agrupamento ***A***, depois com as esferas do agrupamento ***B*** e, finalmente, com cada esfera individualmente do agrupamento ***C***. Ao final desse procedimento, podemos afirmar que a carga final da esfera que estava inicialmente eletrizada com carga ***Q***, será

(\(\frac{3}{n}\))
  (A) \(\frac{9Q}{(n\,+\,3)^{2}}\) . 2

9*Q*
  (B) (\(\frac{n}{3}\)) (*n* + 3)<sup>2</sup> . 2 3*Q*
  (C) (\(\frac{n}{3}\)) (*n* + 3) . 2

3*Q*
  (D) (\(\frac{3}{n}\)) (*n* + 3)<sup>2</sup> . 2 9*Q*
  (E) (\(\frac{3}{n}\)) (*n* + 3) . 2

{{img:1}}
```

## P6991-Q030
- recorte: `_banco/pendentes/puc_sp/P6991-Q030.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Terminado o percurso pelo néfron, o filtrado glomerular é agora denominado urina, que, em  
uma pessoa saudável, deverá conter, entre outros  
componentes,
  (A) água, ureia, proteínas e sais.
  (B) água, ácido úrico, proteínas e sais.
  (C) água, ureia, amônia e sais.
  (D) ureia, glicose, ácido úrico e amônia.
  (E) ureia, glicose, proteínas e amônia.

{{img:1}}
```

## P6991-Q035
- recorte: `_banco/pendentes/puc_sp/P6991-Q035.png`
- motivos: figura na pág. 17 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 17 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**Fonte: Serviço Internacional para a Incorporação”): conferir se é desta questão

```
{{img:1}}

{{fonte:1}}

{{fonte:2}}

É correto afirmar que a charge, publicada em setembro de 1963,
  (A) celebra as reformas realizadas pelo presidente João Goulart e as interpreta como sendo resultado das mobilizações populares.
  (B) mostra que o golpe militar é iminente e que o presidente João Goulart defende a necessidade de reprimir os movimentos sociais.
  (C) critica o presidente João Goulart e faz alusão a protestos, greves e forte crise política e social, que ocorriam durante seu governo.
  (D) rejeita a autoridade do presidente João Goulart e defende a rebelião como única saída para superar as dificuldades políticas e econômicas.
  (E) destaca o uso político da mídia pelo presidente João Goulart e critica a influência do rádio e da televisão no cotidiano dos brasileiros.

Observe com atenção o mapa e os gráficos a seguir para responder às questões 36 e 37.

{{img:2}}
```

## P6991-Q040
- recorte: `_banco/pendentes/puc_sp/P6991-Q040.png`
- motivos: figura na pág. 20 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 20 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 20 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**Kellogg's survey warns of rise in hungry pupils ”): conferir se é desta questão

```
Observe a manchete e o subtítulo de um artigo publicado no jornal O Estado de S. Paulo:

***GAME OF DRONES***  
***(As ferramentas de guerra estão se***

***transformando e, com elas, as perguntas feitas*** ***pelos estrategistas da ordem geopolítica mundial)***

{{fonte:1}}

{{fonte:2}}

Tendo em vista as chamadas do artigo publicado, é correto afirmar que
  (A) armamentos sem tripulação tornam as ações militares mais precisas e oferecem mais segurança às populações civis, vítimas frequentes das guerras.
  (B) a associação entre geopolítica e estratégia militar (guerra) mantém-se vinculada na mente dos analistas, quando o assunto é a ordem mundial.
  (C) armamentos teleguiados são mais seguros para os civis, pois são muito caros, logo, acessíveis apenas às forças militares legais e nacionais.
  (D) com os novos armamentos, pergunta-se se esse poder concentrado nas mãos de alguns países não criará uma nova ordem mais pacífica.
  (E) com esses novos armamentos, a ideia de ordem geopolítica mundial vai se desatualizar, pois o poder militar será mais igualitário entre as nações.

Leia o texto para responder às questões de números 41 a 45.

{{img:1}}
```

## P6991-Q045
- recorte: `_banco/pendentes/puc_sp/P6991-Q045.png`
- motivos: figura na pág. 24 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 32 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**3)** Na figura 1, quais são os níveis tróficos o”): conferir se é desta questão

```
{{fonte:1}}

{{fonte:2}}

No parágrafo 11 – *A separate YouGov survey of 2,000 parents shows that 12% of parents who do* *not offer their children breakfast say it is because they do not have time, and 38% say their* *children* ***shun*** *breakfast. But 52% of parents admit they do not have as much money to spend on* *food compared to last year* –*,* o verbo ***shun*** significa que as crianças
  (A) tomam café da manhã.
  (B) devoram tudo o que veem pela frente.
  (C) evitam tomar o café da manhã.
  (D) só tomam líquido.
  (E) não comem nada por falta de comida.

ao serem bombardeados por nêutrons, passam por um processo de fissão nuclear, originando átomos mais leves. A primeira fissão identificada pode ser descrita pela

{{img:1}}
```

## P6993-Q014
- recorte: `_banco/pendentes/puc_sp/P6993-Q014.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

Os gráficos abaixo apresentam parte dos resultados de uma pesquisa realizada pela CNI (Confederação Nacional da Indústria) sobre o grau de inovação da indústria brasileira, em que foram ouvidos 100 líderes empresariais dessa Confederação.

{{fonte:1}}

Com base nas informações dadas pelos gráficos, é correto concluir que o percentual do total das indústrias pesquisadas, que destinam entre 3% e 5% do orçamento à inovação e cujo grau de inovação não é

```

## P6993-Q015
- recorte: `_banco/pendentes/puc_sp/P6993-Q015.png`
- motivos: figura na pág. 8 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Três impressoras – A, B e C – foram ligadas, simultaneamente, com o objetivo de que cada uma delas tirasse uma mesma quantidade de cópias. Considere que:

– cada máquina operou com velocidade

constante;

– quando A terminou de tirar as suas cópias,

ainda faltavam, respectivamente, 250 e 120 cópias para C e B completarem as suas partes;

– quando B terminou de tirar as suas cópias,

ainda faltavam 160 cópias para C completar a sua parte.

Nessas condições, se X é o total de cópias tiradas pelas três impressoras, então
  (A) X < 1 800.
  (B) 1 800 < X < 2 000.
  (C) 2 000 < X < 2 200.
  (D) 2 200 < X < 2 400.
  (E) X > 2 400.

{{img:1}}
```

## P6993-Q020
- recorte: `_banco/pendentes/puc_sp/P6993-Q020.png`
- motivos: figura na pág. 10 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Em um recipiente termicamente isolado, de capacidade térmica desprezível, introduz-se um cubo de gelo a 0ºC, de massa igual a 135 g. Depois, calor é fornecido ao gelo, até que ele apresente-se completamente liquefeito e a uma temperatura de 4ºC. Quais são a variação aproximada do volume e a quantidade total de calor fornecido? Considere que todo o calor fornecido foi absorvido exclusivamente pela água nos estados sólido e líquido.

Dados: d<sub>água</sub>= 1,0 g/cm<sup>3</sup>; d<sub>gelo</sub>= 0,9 g/cm<sup>3</sup>;

calor latente de fusão do gelo = 80 cal/g;

calor específico da água = 1 cal/gºC e

pressão atmosférica = 1 atm.
  (A) 13,5 cm<sup>3</sup> e 10800 cal
  (B) 13,5 cm<sup>3</sup> e 11340 cal
  (C) 13,5 cm<sup>3</sup> e 43200 cal
  (D) 15,0 cm<sup>3</sup> e 11340 cal
  (E) 15,0 cm<sup>3</sup> e 10800 cal

{{img:1}}
```

## P6993-Q022
- recorte: `_banco/pendentes/puc_sp/P6993-Q022.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
O diagrama de entalpia a seguir representa a energia envolvida

Em um caderno foram encontradas algumas em uma série de transformações nas quais participam os  
afirmações a respeito desse diagrama. elementos hidrogênio e oxigênio.

H(kJ)

I. O calor de formação da água líquida no estado padrão é de 971 kJ/mol.

II. A combustão de um mol de gás hidrogênio gerando água no estado líquido libera 286 kJ.

III. A energia de ligação O=O é de 498

kJ/mol.  
IV. A vaporização de um mol de água libera 44 kJ.

Estão corretas apenas as afirmações
  (A) I e II.
  (B) I e III.
  (C) II e III.
  (D) I e IV.

{{img:1}}
  (E) II, III e IV.
```

## P6993-Q024
- recorte: `_banco/pendentes/puc_sp/P6993-Q024.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

Em um caderno foram registrados esquemas de béqueres contendo misturas formadas por três das substâncias apresentadas na tabela acima.

{{img:2}}

Entre as representações do caderno, as únicas que não podem ser obtidas experimentalmente, a 20 <sup>O</sup>C, são
  (A) 1, 3 e 6.
  (B) 2, 4 e 5.
  (C) 2, 5 e 6.
  (D) 1 e 4.
  (E) 1 e 2.

{{img:3}}
```

## P6993-Q025
- recorte: `_banco/pendentes/puc_sp/P6993-Q025.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
O ácido propanoico é um produto usual do  
metabolismo de alguns aminoácidos ou ácidos  
graxos de cadeia mais longa. Também é  
sintetizado pelas bactérias do gênero  
*Propionibacterium* presentes nas glândulas  
sudoríparas humanas e trato digestório dos  
ruminantes. O seu cheiro acre é reconhecido no  
suor e em alguns tipos de queijo.

A respeito do ácido propanoico pode-se afirmar:

I. É muito solúvel em água.

II. Apresenta massa molar de 72 g/mol.

III. A combustão completa de 37 g de ácido  
propanoico gera 66 g de gás carbônico.

IV. Pode ser obtido a partir da oxidação do  
propanal.

V. A reação com etanol na presença de ácido  
sulfúrico concentrado resulta no éster etanoato  
de propila (acetato de propila).

Estão corretas apenas as afirmações
  (A) I, II e V.
  (B) I, III e IV.
  (C) II, III e V.
  (D) I e IV.
  (E) II e IV.

{{img:1}}
```

## P6993-Q030
- recorte: `_banco/pendentes/puc_sp/P6993-Q030.png`
- motivos: figura na pág. 16 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Um estudante analisou dois grupos de plantas com  
as seguintes características:

**Grupo 1** – apresentam sistema radicular  
fasciculado, folhas com bainha desenvolvida e  
nervuras paralelas, além de flores trímeras.

**Grupo 2** – apresentam sistema radicular axial  
ou pivotante, folhas com bainha reduzida e  
nervuras reticuladas, além de flores pentâmeras.

As plantas analisadas
  (A) do grupo 1 são monocotiledôneas e as do grupo 2 são dicotiledôneas.
  (B) do grupo 1 são dicotiledôneas e as do grupo 2 são monocotiledôneas.
  (C) dos grupos 1 e 2 são monocotiledôneas.
  (D) dos grupos 1 e 2 são dicotiledôneas.
  (E) dos grupos 1 e 2 não são angiospermas.

{{img:1}}
```

## P6993-Q035
- recorte: `_banco/pendentes/puc_sp/P6993-Q035.png`
- motivos: figura na pág. 18 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
{{img:1}}

O texto reproduz declaração de Jânio Quadros, no momento de sua renúncia à presidência da República. Essa renúncia deve ser analisada no contexto de
  (A) um claro impasse econômico, provocado pela rejeição do pedido brasileiro de empréstimo ao Fundo Monetário Internacional.
  (B) um golpe militar, que derrubou o presidente legalmente eleito e iniciou um longo período ditatorial.
  (C) um amplo apoio popular ao presidente, que retornou ao cargo poucos dias depois da declaração de renúncia.
  (D) uma grave crise política, que incluía conflitos http://fernandorodrigues.blogosfera.uol.com.br entre o executivo e o legislativo e críticas à condução da política externa brasileira. *“Fui vencido pela reação e, assim, deixo o governo (...).*
  (E) uma complexa articulação estratégica *Sinto-me, porém, esmagado. Forças terríveis levantam-se* internacional, gerada pelo alinhamento político *contra mim e me intrigam ou me infamam, até com a* brasileiro com o bloco soviético. *desculpa da colaboração. Se permanecesse não manteria* *a confiança e 
```

## P6993-Q040
- recorte: `_banco/pendentes/puc_sp/P6993-Q040.png`
- motivos: figura na pág. 21 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 21 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 21 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“http://www.theguardian.com/society/2015/mar/07/dem”): conferir se é desta questão

```
Observe a tabela com atenção:

{{img:1}}

{{fonte:1}}

Sobre as diferenças notórias no tempo de escolaridade dos habitantes da zona rural e das cidades no Brasil pode ser dito que
  (A) A baixa escolarização das populações rurais explica a crise da agricultura moderna no Brasil, pois essa exige uma massa de trabalhadores mais preparada em termos educacionais.
  (B) O domínio de uma agricultura moderna no campo brasileiro é tão avassalador e lucrativo, que os envolvidos nessa atividade (proprietários, executivos, técnicos, trabalhadores etc.) têm preocupações menores com a escolarização.
  (C) O modo de vida urbano é o *locus* formador do próprio sistema de educação, o que torna natural uma escolaridade mais elevada de suas populações em relação à população rural.
  (D) A diferença relevante dos índices na faixa de mais anos de estudo favorável às populações urbanas se deve ao fato de que chegar ao ensino universitário é um privilégio das elites e elas estão, principalmente, nas cidades.
  (E) A baixa escolarização das populações rurais resulta do fato que no mundo rural existem poucas escolas e universidades, que preferencialmente procuram se localizar nas cidades, como no caso do ensino privado.

**Dementia campaign to give families open access**

{{img:2}}
```

## P6993-Q045
- recorte: `_banco/pendentes/puc_sp/P6993-Q045.png`
- motivos: figura na pág. 24 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 24 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 26 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 26 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 29 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 30 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 31 depois da alternativa E foi descartada (não faz parte da questão) — conferir; palavra dividida no fim da linha com hífen incerto — conferir; figura na pág. 32 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**b)** No tanque de floculação são adicionadas sol”): conferir se é desta questão

```
{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

{{fonte:5}}

No parágrafo 5, o conselho do National Health Service (NHS) é que
  (A) crianças internadas em hospitais tenham a companhia dos pais pelo maior tempo possível.
  (B) os pais fiquem por menos tempo com crianças internadas.
  (C) os parentes fiquem com os adultos por pelo menos duas horas por dia.
  (D) o mesmo tempo dedicado à criança seja concedido ao adulto.
  (E) crianças e adultos fiquem internados em hospitais pelo menor tempo possível. A água é um recurso imprescindível para a sobrevivên- despejados principalmente por indústrias em cia de todos os organismos e extremamente importante em rios, cujas águas são direcionadas aos diversas atividades humanas. N
```

## P6995-Q020
- recorte: `_banco/pendentes/puc_sp/P6995-Q020.png`
- motivos: figura na pág. 10 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 10 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“o valor do kWh é igual a R$ 0,28, calcule o custo ”): conferir se é desta questão

```
{{img:1}}

Dona Salina, moradora de uma cidade litorânea paulista, resolve testar o funcionamento de seu recém-adquirido aparelho de micro-ondas. Decide, então, vaporizar totalmente 1 litro de água

inicialmente a 20<sup>o</sup>C. Para tanto, o líquido é colocado em uma caneca de vidro, de pequena espessura, e o aparelho é ligado por 40 minutos. Considerando que D. Salina obteve o resultado desejado e sabendo que  
posicionadas e representadas, na figura, pelos  
números 4, 5 e 7. Logo abaixo da tabela que contém a descrição de cada uma das partes, temos uma  
representação esquemática dessas lentes.  
Considerando a sequência: lente superior (4), lentes intermediárias (7) e lente inferior (5) que compõe o  
jogo de lentes do “olho mágico”, podemos afirmar  
que essas lentes são, respectivamente, do tipo:
  (A) convexo-côncava, plano-côncava, plano-côncava e plano-convexa.
  (B) convexo-côncava, côncavo-plana, côncavo-plana e convexo-plana.
  (C) côncavo-convexa, plano-côncava,
  (D) côncavo-convexa, plano-côncava, côncavo-plana e plano-convexa.
  (E) biconvexa, plano-côncava, côncavo-plana e plano-convexa.
```

## P6995-Q031
- recorte: `_banco/pendentes/puc_sp/P6995-Q031.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; há texto depois das alternativas (“a Atenas e discutiu com os filósofos da cidade. Pa”): conferir se é desta questão

```
Leia o texto para responder as questões **31** e **32**:

"O apóstolo Paulo era cidadão de Tarso,

uma pequena cidade, muito antiga, que era a capital provincial da Cilícia. Mas Paulo era

aderência a uma religião, cujo templo se

encontrava distante, em Jerusalém. Era um

judeu da diáspora. Numa viagem para

Damasco, Paulo se tornou cristão e, entre os cristãos, apóstolo. Nessa condição, assumiu

Mediterrâneo oriental. Foi a Chipre, à

Panfilia, passou pela Capadócia, pelo centro

da Anatólia, e morou em Éfeso, onde foi confrontado pelos artesãos locais,

escapando apenas pelo medo geral de uma intervenção do poder romano. Muitas vezes

estabeleceu-se com o apoio das comunidades judaicas locais. Morou na

cidade de Felipe, visitou a Macedônia e a

Acaia e, segundo os Atos, passou por

{{fonte:1}}

A resposta mais adequada à pergunta final do texto é:
  (A) sim, porque a integração entre Ocidente e Oriente era intensa desde a unificação do Egito, quando se estabeleceram rotas regulares de comércio para as Índias.
  (B) não, porque só com a conquista e o domínio romanos do Mar Mediterrâneo é que se iniciaram a navegação e o comércio entre o Norte da África e as terras da atual Europa.
  (C) sim, porque as cidades italianas de Gênova e Veneza controlavam grande parte do comércio no Mar Mediterrâneo e facilitavam o deslocamento de pessoas e mercadorias na região.
  (D) não, porque apenas a extensão e o funcionamento do Império Romano tornaram possíveis a maior mobilidade e integração entre as comunidades a ele submetidas.
  (E) sim, porque a hegemonia árabe no Norte da África, no Oriente próximo e na Península Ibérica contribuiu decisivamente para a aproximação dos povos que viviam em torno do Mediterrâneo.

Corinto, capital provincial, onde exerceu outra

{{img:1}}
```

## P6995-Q036
- recorte: `_banco/pendentes/puc_sp/P6995-Q036.png`
- motivos: figura na pág. 18 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**17** Leia o texto e observe o mapa. Eles serão a”): conferir se é desta questão

```
Leia:

“No final da semana passada a epidemia de ebola na África do Oeste atingiu uma cifra sinistra. Segundo a Organização Mundial de Saúde (OMS), o número de mortos pela doença ultrapassou 3 mil pessoas, num total de 6.574 casos suspeitos ou confirmados. Um estudo feito pelos Centers for Disease Control (CDC), rede de órgão do governo americano, cuja sede se encontra perto de Atlanta, indica que a cada 30 dias o número de novos casos diários de ebola triplica. Na hipótese mais pessimista haveria 1,4 milhões de pessoas contaminadas na África do Oeste, no próximo mês de janeiro.”

(Luiz Felipe de ALENCASTRO. O ebola é um desafio da saúde

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Considerando essa epidemia e as condições geográficas das regiões onde ela se origina pode ser afirmado que
  (A) ela está restrita apenas às zonas rurais e mais florestadas (que no caso da África são bastante habitadas), pois seus agentes transmissores não sobrevivem em ambientes urbanos.
  (B) a falta de meios e ações preventivas, assim como de assistência nas concentrações urbanas dos países do oeste africano, aumenta o risco de a epidemia ganhar outras localidades do planeta.
  (C) a baixa conexão entre a África e outros continentes, que implica uma movimentação mínima das pessoas desses países, diminui o risco de essa epidemia atingir outras partes do mundo.
  (D) essa doença é própria dos climas tropicais e sua área possível de expansão terá de ter as mesmas características, o que elimina os riscos dessa epidemia no hemisfério norte temperado.
  (E) ela está confinada a apenas alguns países africanos, pois a circulação intracontinental é ínfima por falta de ligações geográficas, logo não há risco de essa doença se espalhar no continente.
```

## P6995-Q045
- recorte: `_banco/pendentes/puc_sp/P6995-Q045.png`
- motivos: figura na pág. 25 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 26 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 27 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 28 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“QUESTÃO 43 No parágrafo 5, o professor Noel Sharke”): conferir se é desta questão

```
{{fonte:1}}

No parágrafo 7, Prescott apresenta uma visão
  (A) sanguinária em relação à robótica.
  (B) futurista em relação aos problemas éticos e sociais.
  (C) pessimista em relação ao futuro.
  (D) otimista em relação ao futuro.
  (E) de consequências nefastas. (E) capaz de digitalizar sensações.
```

## P6997-Q061
- recorte: `_banco/pendentes/puc_sp/P6997-Q061.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

dispositivo de segurança que, em caso de queda, aplica sobre

5,0 x 10<sup>3</sup>N, no sentido oposto ao do seu movimento. Considere o elevador incialmente parado a 10,0m de altura em relação ao solo. Se ele caísse dessa altura, em queda livre (sem atuação

velocidade de módulo V<sub>QLivre</sub>. Se ele caísse, dessa mesma altura, com a atuação do equipamento de segurança, chegaria

ao solo com uma velocidade de módulo V<sub>Dispositivo</sub>. Determine a
  (A) 0,75
  (B) 1,00
  (C) 1,25
  (D) 1,50
```

## P6997-Q067
- recorte: `_banco/pendentes/puc_sp/P6997-Q067.png`
- motivos: texto curto solto junto da imagem (“80”): pode ser rótulo da figura — conferir

```
Na figura abaixo é mostrado o número de diferentes tipos sanguíneos do sistema ABO, em 200 pessoas analisadas:

80

{{img:1}}

70 60 50 40 30 20 10

{{img:2}}

Após a análise dos dados, pode-se afirmar que as hemácias de **APENAS**
  (A) 90 dessas pessoas poderiam ser doadas para um receptor portador de aglutinogênios A e B.
  (B) 25 dessas pessoas poderiam ser doadas para um receptor portador de aglutinina anti-A
  (C) 85 dessas pessoas poderiam ser doadas para um receptor portador de aglutinogênio A.
  (D) 80 dessas pessoas poderiam ser doadas para um receptor portador de aglutininas anti-A e anti-B.
```

## P6999-Q005
- recorte: `_banco/pendentes/puc_sp/P6999-Q005.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“**Questão** \(\widehat{05}\)”): pode ser rótulo da figura — conferir; sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
**Questão** \(\widehat{05}\)

{{img:1}}

**• Em um certo ecossistema, roedores e formigas**

**os roedores preferem sementes grandes, as formigas têm predileção por sementes pequenas. Sabe-se, também, que nesse ecossistema as plantas de sementes grandes competem com as plantas de sementes pequenas por recursos do solo, havendo, nessa relação, uma nítida vantagem das**

**que haja, em longo prazo,**
  (A) redução do número de plantas de sementes
  (B) aumento do número de plantas de sementes
  (C) redução do número de formigas.
  (D) aumento contínuo da população de formigas.
```

## P6999-Q007
- recorte: `_banco/pendentes/puc_sp/P6999-Q007.png`
- motivos: texto curto solto junto da imagem (“**Questão** \(\widehat{07}\)”): pode ser rótulo da figura — conferir

```
**Questão** \(\widehat{07}\)

{{img:1}}

**• A “casa” que os animais representados na**

**tirinha possuem é fabricada naturalmente**
  (A) pela rádula.
  (B) pelo clitelo.
  (C) pelo sifão.
  (D) pelo manto.
```

## P6999-Q008
- recorte: `_banco/pendentes/puc_sp/P6999-Q008.png`
- motivos: texto curto solto junto da imagem (“**Questão** \(\widehat{08}\)”): pode ser rótulo da figura — conferir

```
**Questão** \(\widehat{08}\)

{{img:1}}

**• O texto acima fica correto se as letras** <u>**A**</u>**,** <u>**B**</u> **e** <u>**C**</u> **forem substituídas, respectivamente, por**
  (A) pepsina, tripsina e insulina.
  (B) maltase, quimotripsina e glucagon.
  (C) insulina, glucagon e lipase.
  (D) amilase, lipase e insulina.
```

## P6999-Q013
- recorte: `_banco/pendentes/puc_sp/P6999-Q013.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“**Questão** \(\widehat{13}\)”): pode ser rótulo da figura — conferir; gabarito discursivo com desenho/fórmula: conferir o texto com a imagem da resposta; alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
{{img:1}}

**Questão** \(\widehat{13}\)

**•** Os filtros de “barro”, na verdade não são de

barro, mas sim de cerâmica à base de argila. Esses filtros possuem pequenos poros que permitem a passagem lenta da água, do reservatório para a superfície externa, ocorrendo então a transformação da água do estado líquido para o estado de vapor. Essa transformação ocorre a partir do calor que a água da superfície externa absorve do filtro e da água em seu interior. A retirada do calor diminui gradualmente a temperatura da água que está dentro do filtro, tornando-a agradável

Num dia de temperatura muito elevada e umidade do ar muito baixa, uma dona de casa enche com água seu filtro cerâmico à base de argila, que estava totalmente vazio, até a capacidade máxima de 6 litros. Decorrido certo intervalo de tempo, verifica-se que houve uma diminuição no volume total, devido à passagem de m gramas de água pelos poros da parede do filtro para o meio externo. Como consequência, ocorreu uma variação de temperatura de 5 kelvin na massa de água restante. Nessas condições, determine a massa de água m, aproximada, em gramas, que

```

## P6999-Q021
- recorte: `_banco/pendentes/puc_sp/P6999-Q021.png`
- motivos: texto curto solto junto da imagem (“**Questão** \(\widehat{21}\)”): pode ser rótulo da figura — conferir

```
so econômico, mas não de forma **relaçãoàinserçãodeBrasílianareestruturação**

a valorizá-las, especialmente nas áreas de fronteira, como bem **do espaço geográfico nacional, podem ser**

podemos conferir observando o avanço em direção à Amazônia. **analisados a partir de três diferentes escalas**

D) Compreender a transferência da capital federal para o Centro- **geográficas: a local, a regionale a nacional.**

Oeste do país, diz respeito ao entendimento da construção de uma  
**• Assinale a alternativa que contém impactos**

política pública de caráter nacional que tivesse como eixo central **de escala geográfica nacional.**

reordenar o território a partir da agricultura comercial de ponta.

**Questão** \(\widehat{20}\)

**aumento mundial do uso da soja e os impactos que essa cultura tem trazido para o ambiente em determinados pontos do planeta.**

**apenas afirmações corretas:**

**preparada para o desenvolvimento da atividade agropecuária. A expansão da fronteira agrícola**  
**é uma das principais causas da degradação**

**II- Podem ser citados como impactos ambientais advindos da cultura da soja no cerrado: contaminação por agrotóxicos nas águas, alimentos e animais, erosão e risco à sobrevivência de espécies animais e vegetais em função da**

**III – O processo de modernização da agricultura no Brasil aconteceu somente no Cerrado, o que mostra que a introdução da monocultura da soja em outros biomas seria uma escolha acertada do ponto de vista econômico e ambiental.**
  (A) Estão corretas as alternativas I e III.
  (B) Estão corretas as alternativas II e III.
  (C) Estão corretas as alternativas I e II.
  (D) Estão corretas as alternativas I, II e III.
```

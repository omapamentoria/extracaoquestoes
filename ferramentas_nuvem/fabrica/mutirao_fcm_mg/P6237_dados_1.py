# P6237 (FCM-MG Medicina 2015): transcrição conferida página por página olhando as imagens do PDF escaneado (FCMMG_2015_V1_MED.pdf).
# Parte 1: textos-base e questões 1-30. Recortes: (página, x, y, largura, altura) em pixels de uma renderização a 120 dpi.
def V(s): return "  \n".join(s.strip("\n").split("\n"))
TB={}; Q={}
TB["T1"]=dict(paginas=[3],texto="""Para responder às questões de **01** a **06**, leia o texto que integra o *blog* de um médico brasileiro que atuou na Angola, em 2008.

**Texto 1**

**Sobre a medicina tradicional (o poder da cura)**

A medicina tradicional sempre será a antítese de tudo o que aprendi durante a minha formação como médico, desde a objetividade das dissecações anatômicas ou dos cães de Pavlov dos primeiros anos de faculdade até as intermináveis cirurgias digestivas com suas vogais elípticas e os sintomas dos pacientes desordenados que não estavam nos tratados durante a residência médica. Não que eu tenha deixado de aprender. Aliás, sempre, e muito, ainda agora deste lado de cá. Antítese porque esta medicina que aprendo continuamente, baseada em conceitos bioquímicos, na farmacologia das drogas, na história natural das doenças (final feliz este o das doenças infecciosas pré-aids, quando na maioria das vezes os pacientes curavam-se ou ficavam com sequelas mínimas) e baseada em evidências e que quer ser a mais racional possível, vem agora a se juntar com o poder da cura de uma outra medicina, a medicina tradicional, a que sempre quis negar (embora de interesse sociológico e cultural) e que agora tenho que aprender. Medicina baseada em conceitos muito menos palpáveis (alguns não), como a fé (sim, é preciso ter), o “acreditar no sagrado”, nas raízes milenares e nas raízes trituradas no pilão de pedra, nos simbolismos e nos arquétipos, nos xamãs, nas dançarinas mukanda e seus rituais de circuncisão (nada mais que ritos de passagens), no poder das pedras, nas cabeças secas de animais dependuradas no kimbandeiro, nos emplastros, nos chás abortivos, nas escarificações terapêuticas, nas agulhas comunitárias, nas mutilações femininas, imaginar-se tentando explicar a uma mãe de cinco filhos HIV positiva, analfabeta, que precariamente esboça o português (ou serei eu o analfabeto, que mal consigo esboçar um "você está bem" em kimbundo?), cuja renda mensal é menor que 100 dólares, explicar que o ideal é não amamentar o seu filho recém-nascido no seio e sim alimentá-lo preferencialmente com leite artificial (uma lata sai por 30 dólares e não é suficiente para uma semana) é esforçar-se muito, não era esta a medicina que eu conhecia, aprender, a criança não morre de aids porque a história natural desta doença é interrompida pelo banho de cólera, quem lembrou de garantir a água filtrada no preparo do leite? E então eu deixo de racionalizar e fico consternado, aprender, quando abro o Jornal e leio que uma distinta senhora dita "doutora em medicina" cura os pacientes soropositivos [VIH positivos] com injeções de pentamidina, seguido de depoimentos dos projetos de Lázaros incentivando charlatanices para todas as direções, doenças e mau olhados. Porque são muitas as vezes que estes ditos usam-se das práticas tradicionais, julgando-se doutores kimbandeiros, para afirmarem terem a cura de doenças cujo horizonte clínico não são mais do que tênues linhas alaranjadas no céu das seis da tarde. Aprender. Mais algumas vezes.

(TOLEDO, João Paulo. http://angolajpt.blogspot.com.br/ Acesso em 21/07/2014.)""")
Q[(1,None)]=dict(tb=["T1"],gab="D",en="""01. Espécie de “diário online”, o *blog* pode ter um assunto específico como ser de âmbito geral, exibindo o registro cronológico, frequente e imediato de opiniões, emoções, fatos e imagens.

O texto do “blogueiro” João Paulo Toledo, postado em 18/11/2008, caracteriza-se por apresentar, em sua estrutura:""",
 alts=["Dramaticidade literária, evidenciando tensão na prática da medicina.","Racionalismo planejado, com destaque no trabalho da paragrafação.","Detalhismo histórico, com ênfase nas referências ao contexto da época.","Simplicidade objetiva, buscando transmitir, de forma direta, uma opinião."])
Q[(2,None)]=dict(tb=["T1"],gab="A",en="02. A referência aos cães de Pavlov, no início do texto, sugere:",
 alts=["Agir sob o impulso de reflexo condicionado.","Mostrar aversão irracional a certas práticas.","Emitir um juízo sob uma pressão imprevista.","Dedicar fidelidade a uma determinada matéria."])
Q[(3,None)]=dict(tb=["T1"],gab="D",en="03. A medicina tradicional, segundo o autor, opõe-se, principalmente, ao:",
 alts=["Exercício de uma medicina popular.","Curandeirismo aliado à religiosidade.","Trabalho fundamentado na sociologia.","Estudo baseado em critérios científicos."])
Q[(4,None)]=dict(tb=["T1"],gab="B",en="04. A justaposição de um mesmo vocábulo, usado ora de forma conotativa, ora de forma denotativa, está presente no trecho:",
 alts=["“na história natural das doenças (final feliz este o das doenças infecciosas pré-aids)”","“o ‘acreditar no sagrado’, nas raízes milenares e nas raízes trituradas no pilão de pedra”","“vem agora a se juntar com o poder da cura de uma outra medicina, a medicina tradicional”","“sim alimentá-lo preferencialmente com leite artificial (...) garantir a água filtrada no preparo do leite?”"])
Q[(5,None)]=dict(tb=["T1"],gab="A",en="""05. Releia o trecho final do texto:

“(...)julgando-se doutores kimbandeiros, para afirmarem terem a cura de doenças cujo horizonte clínico não são mais do que tênues linhas alaranjadas no céu das seis da tarde. Aprender. Mais algumas vezes.”

A metáfora presente nesse trecho sugere que""",
 alts=["a cura é ilusória e/ou inalcançável.","a beleza do ocaso é poética.","o aprendizado é infindável.","o curandeiro é sentimental."])
Q[(6,None)]=dict(tb=["T1"],gab="C",en="""06. O texto do blogueiro João Paulo Toledo é acompanhado das seguintes imagens:

{{img:1}}

{{img:2}}

(TOLEDO, João Paulo. http://angolajpt.blogspot.com.br/ Acesso em 21/07/2014.)

Essas imagens têm a função de""",
 imgs=[(5,235,175,455,340),(5,235,575,455,345)],
 alts=["divulgar a relevância da medicina popular em países do Terceiro Mundo.","contrapor as práticas populares com aquelas da medicina tradicional.","corroborar aspectos críticos em relação à medicina tradicional.","endossar a dimensão positiva das terapêuticas populares."])
TB["T4"]=dict(paginas=[6,7,8],texto="""Para responder às questões de **07** a **10**, leia o poema “Trópico de Câncer”, de Vinicius de Moraes.

**I**

"""+V("""Sai, Câncer
Desaparece, parte, sai do mundo
Volta à galáxia onde fermentam
Os íncubos da vida, de que és
A forma inversa. Vai, foge do mundo
Monstruosa tarântula, hediondo
Caranguejo incolor, fétida anêmona
Carnívora! Sai, Câncer.
Furbo anão de unhas sujas e roídas
Monstrengo sub-reptício, glabro homúnculo
Que empestas as brancas madrugadas
Com teu suave mau cheiro de necrose
Enquanto largas sob as portas
Teus sebentos volantes genocidas
Sai, *get out, va-t-en, henaus*
Tu e tua capa de matéria plástica
Tu e tuas galochas
Tu e tua gravata carcomida
E torna, abjeto, ao Trópico
Cujo nome roubaste. Deixa os homens em sossego
Odioso mascate; fecha o zíper
De tua gorda pasta que amontoa
Caranguejos, baratas, sapos, lesmas
Movendo-se em seu visgo, em meio a amostras
De óleo, graxas, corantes, germicidas,
Sai, Câncer
Fecha a tenaz e diz adeus à Terra
Em saudação fascista; galga, aranha,
Contra o teu próprio fio
E vai morrer de tua própria síntese
Na poeira atômica que se acumula na cúpula do mundo.
Adeus
Grumo louco, multiplicador incalculável, tu
De quem nenhum Cérebro Eletrônico poderá jamais seguir a matemática.
Parte, *poneta ahuera, andate via*
Glauco espectro, gosmento camelô
Da morte anterior à eternidade.
Não és mais forte do que o homem — rua!
Grasso e gomalinado camelô, que prescreves
A dívida humana sem aviso prévio, ignóbil
Meirinho, Câncer, vil tristeza...
Amada, fecha a porta, corta os fios,
Não preste nunca ouvidos ao que o mercador contar!""")+"""

**II**

"""+V("""Cordis sinistra
— Ora pro nobis
Tabis dorsalis
— Ora pro nobis
Marasmus phthisis
— Ora pro nobis
Delirium tremens
— Ora pro nobis
Fluxus cruentum
— Ora pro nobis
Apoplexia parva
— Ora pro nobis
Lues venérea
— Ora pro nobis
Entesia tetanus
— Ora pro nobis
Saltus viti
— Ora pro nobis
Astralis sideratus
— Ora pro nobis
Morbus attonitus
— Ora pro nobis
Mama universalis
— Ora pro nobis
Cholera morbus
— Ora pro nobis
Vomitus cruentus
— Ora pro nobis
Empresma carditis
— Ora pro nobis
Fellis suffusio
— Ora pro nobis
Phallorrhoea virulenta
— Ora pro nobis
Gutta serena
— Ora pro nobis
Angina canina
— Ora pro nobis
Lepra leontina
— Ora pro nobis
Lupus vorax
— Ora pro nobis
Tônus trismus
— Ora pro nobis
Angina pectoria
— Ora pro nobis
Et libera nobis omnia Câncer""")+"""

— Amém.

**III**

Há 1 célula em mim que quer respirar e não pode

Há 2 células em mim que querem respirar e não podem

Há 4 células em mim que querem respirar e não podem

Há 16 células em mim que querem respirar e não podem

Há 256 células em mim que querem respirar e não podem

Há 65.536 células em mim que querem respirar e não podem

Há 4.294.967.296 células em mim que querem respirar e não podem

Há 18.446.744.073.709.551.616 células em mim que querem respirar e não podem

Há 340.282.366.920.938.463.374.607.431.768.211.456 células em mim que querem respirar e não podem.

**IV**

— Minha senhora, lamento muito, mas é meu dever informá-la de que seu marido é portador de um tumor maligno no fígado

— Meu caro senhor, tenho que comunicar-lhe que sua esposa terá que operar-se de uma neoplastia do útero...

— É, infelizmente a biopsia revela um osteo-sarcoma no menino. É impossível prever...

— É a dura realidade, meu amigo. Sua mãe...

— Seu pai ainda é um homem forte, vai aguentar bem a intervenção...

— Sua avó está muito velhinha, mas nós faremos o possível...

— Veja você... E é cancerologista...

— Coitado, não tinha onde cair morto. E logo câncer...

— Há muito operário que morre de câncer. Mas câncer de pobre não tem vez...

— Era nosso melhor piloto. Mas o câncer de intestino não perdoa...

— Qual o que, meu caro, não se assuste prematuramente. Câncer não dá em deputado...

— Parece que o General está com câncer...

— Tão boa atriz... E depois, tão linda...

— Que coisa! O Governador parecia tão bem disposto...

— Se for câncer, o Presidente não termina o mandato...

— Não me diga? O Rei...

— Mentira... O Papa?...

— E atenção para a última notícia. Estamos ligados com a Interplat 666...

— DEUS ESTÁ COM CÂNCER.

(MORAES, Vinicius de. http://200.147.99.156/#/letras-e-musicas/vinicius-de-moraes/sob-o-tropico-de-cancer/1853703. Acesso em 21/07/2014.)""")
Q[(7,None)]=dict(tb=["T4"],gab="B",en="07. Em seu conjunto, o poema de Vinicius de Moraes processa multiplicidade de vozes e técnicas para expressar:",
 alts=["Reverência, receio e profusão de um mal incurável.","Repúdio, temor e onipresença de uma enfermidade.","Indiferença, louvação e caráter democrático do câncer.","Evolução, sintomas e características gerais de uma doença."])
Q[(8,None)]=dict(tb=["T4"],gab="C",en="08. Sobre a primeira parte do poema, é <u>INCORRETO</u> afirmar:",
 alts=["Há uma alusão a um ditado popular no último verso da estrofe.","O emprego do modo imperativo expressa um tom autoritário.","A posposição dos adjetivos é um recurso ausente no texto.","A presença de vocativo é recorrente nos versos do poema."])
Q[(9,None)]=dict(tb=["T4"],gab="B",en="09. A segunda e terceira partes do poema são caracterizadas, respectivamente, por:",
 alts=["Citação de uma canção e alusão às inúmeras tentativas de cura para o câncer.","Paródia de uma ladainha e abordagem da metástase por uma progressão geométrica.","Paráfrase de uma prece e referência à propagação da doença pela progressão aritmética.","Pastiche de uma lição de medicina e absorção de uma terapia por uma progressão analítica."])
Q[(10,None)]=dict(tb=["T4"],gab="A",en="10. O provérbio que melhor se encaixa ao poema de Vinicius de Moraes é:",
 alts=["Rir é o melhor remédio.","É melhor prevenir do que remediar.","O que não tem remédio, remediado está.","Pra cavalo velho, o remédio é capim novo."])
TB["T5"]=dict(paginas=[9],texto="As questões de **11** a **15** foram elaboradas a partir das obras literárias escolhidas para este concurso: *Urupês*, de Monteiro Lobato, e *Beira-Mar*, de Pedro Nava.")
Q[(11,None)]=dict(tb=["T5"],gab="D",en="""11. Em uma carta a Godofredo Rangel, datada de 18-7-1905, confessando estar vivendo um momento ruim, Monteiro Lobato escreveu:

“Deu-me um tal nojo da vida que me pus a brutalizá-la, como os maridos ciumentos fazem às esposas inocentes. E não tendo a coragem dum rompimento definitivo com a vida por meio de bala nos miolos ou enforcamento na ceroula, brutalizei com mão nervosa a meia dúzia de laços fortes que a ela me prendem, justamente os mais queridos e mais próximos.”

(LOBATO, Monteiro. *A barca de Gleire*. v.1.S.P.: Brasiliense, 1957, p.104.)

Em 1918, Lobato publica *Urupês*, e, em um de seus contos, o protagonista dá cabo à vida da forma inusitada, como o autor sugere na missiva. O conto em questão tem um trecho reproduzido em:""",
 alts=["“E pele grumosa, escamada de escaras cinzentas. Tudo nele quebrava o equilíbrio normal do corpo humano, como se a teratologia caprichasse em criar a sua obra prima.” (“Bocatorta”)","“Ainda tenho na pele o arrepio de horror que me correu pelo corpo ao dar uma topada balofa num corpo mole. Era a cabeça da velha, semi-oculta sob folhas secas.” (“Meu conto de Maupassant”)","“Era fatal a dor que respondia na cacunda. E não mais me aflorava na memória a imagem daqueles humildes urupês, quando me chegou aos ouvidos o zum-zum corrente no bairro...”( “A colcha de retalhos”)","“Em todos os gestos e modos, como no andar, no ler, no comer, nas ações mais triviais da vida, o raio do homem diferençava-se dos demais no sentido de amolecá-los prodigiosamente.” (“O engraçado arrependido”)"])
Q[(12,None)]=dict(tb=["T5"],gab="C",en="12. Em “Pollice verso”, conto de *Urupês*, Monteiro Lobato traça a caricatura de um médico. Assinale, entre as passagens extraídas desse conto, aquela em que melhor se exemplifica a característica negativa do protagonista:",
 alts=["“– É tão mosca-morta o Galeno... gemeu o doente com cara de desconsolo. Andou anos a tratar o Faria do Hotel como diabético, e já o dava por morto quando um curandeiro da roça o pôs saníssimo com um coco da bahia comido em jejum.”","“No queixo trazia barba de médico francês, coisa que muito avulta a ciência do proprietário. Doentes há que entre um doutor barbudo e um glabro, ambos desconhecidos, pegam sem tir-te no peludo, convictos de que pegam no melhor.”","“Como desadorasse a medicina, não vendo nela mais que um meio rápido de enriquecer, nem sequer lhe interessava o “caso clínico” em si, como a muitos.”","“– Descobri a vocação do Nico, disse o arguto sujeito à mulher. Dá um ótimo esculápio. Inda agorinha o vi lá fora dessecando um sanhaço vivo.”"])
Q[(13,None)]=dict(tb=["T5"],gab="A",en="13. Assinale a alternativa em que ambas as passagens de *Urupês*, de Monteiro Lobato, e *Beira-Mar*, de Pedro Nava, exibem os expedientes destacados:",
 alts=["<u>Neologismo e intertextualidade</u>\n\nA ideia de Deus e dos santos torna-se jéco-cêntrica. São os santos os grandes lá de cima, os coronéis celestes, debruçados no azul para espreitar-lhes a vidinha e intervir nela ajudando-os ou castigando-os, como os metediços deuses de Homero.(M.L.)/ Graças a Deus encontrei um Cisalpino meio bêbado que me jogou generosamente a cervejamiga. Outra? Outra geladíssima. Outra. Mais outra. Enfim dezenas de pombas... (P.N.)",
 "<u>Ironia e discurso direto</u>\n\nO cargo mais modesto da administração, uma simples vereança, requer na cara a imobilidade da idiotia que não ri. Não se concebe vereador risonho. Falta ao dito de Rabelais uma exclusão: o riso é próprio à espécie humana, fora o vereador. (M.L.)/ Sempre aborreci dois ovos de uma vez e pedi ao garçom que o meu prato viesse com um só. Ele varou a cervejaria cheia de conversas e do barulhinho seco dos dados do *leg-leg* com um grito de clarim. Salta três a cavalo, dois sangrentos e um *Camões* bem passado. Sim, Camões: ovo só – olho só.(P.N.)",
 "<u>Linguagem chula e metáforas</u>\n\nNesse ponto armou um pincho de gato e despejou-se pela janela fora. Apanharam-no morto, de crânio rachado, a escorrer a couve-flor dos miolos perto da árvore fatal. (M.L.)/ A minhoca gigantesca dos intestinos cheios de merda. Os feijões dos rins, com o fiapo dos ureteres e a bexiga parecendo rã, aplastada e ainda com restos de urina; úteros abrindo trompas para dois ovários franjados. (P.N.)",
 "<u>Coloquialismo e metalinguagem</u>\n\nA democracia opera com manha de Tartufo, arma arapucas, mete dentro rodelas de laranja e espera aleivosamente que, “sponte sua”, caia no laço o passarinho. (M.L.)/ Para mim, esse ano foi o das leituras também de Lobato e Leo Vaz; de Ramalho, Fialho e sempre Eça – que eu lia escondido, dado sua passageira fase de descrédito durante e logo depois do Modernismo e dos anos vinte. (P.N.)"])
Q[(14,None)]=dict(tb=["T5"],gab="D",en="""14. *“Para mim, o grande memorialista mineiro é Pedro Nava. Em suas memórias encontramos importantes informações sobre a Faculdade de Medicina e da Saúde Pública em Minas Gerais.”*

(CISALPINO, Eduardo Osório. *Percursos*. B.H.: Ed. Do Autor, 2014, p.44.)

Assinale a alternativa em que Pedro Nava descreve e narra uma aula na Faculdade de Medicina:""",
 alts=["“A Patologia Geral é, em suma, toda a filosofia médica. Ela estuda as regras, os princípios, as leis de ciência e da arte hipocráticas; ensina nossa linguagem especial, a nomenclatura dos sintomas, dos sinais, das entidades; mostra sua divisão, sistematização e classificação; cuida dos princípios da vida e da morte e estuda o que constitui o estado de moléstia e aqueles comuns a todas ou a quase todas as doenças.”","“De repente chegou o Policarpo e sussurrou perto da mesa do Amanuense que o Dr. Abílio já tinha chegado. O Deolindo pegou uma maçaroca de papéis e precipitou-se. Só, naquela sala, comecei a indagá-la. (...) Voltei sobre os passos e vi quatro estantes noutra parede, e agora em minha frente. Eram modernas, dessas de tampa de vidro que se levanta e faz deslizar sob a parte inferior da prateleira de cima. Continham numerosas obras de higiene em alemão, revistas médicas na mesma língua...”","“Juntei esta não revidada afronta à que eu estava recebendo naquela hora, finquei os pés no ladrilho e berrando também, pus-me taco a taco com o Diretor num vaivém de invectivas, numa troca de desaforos, numa insolência que eu mesmo não me conhecia. Era uma de lá e outra de cá – até que o Rivadávia e o Lucas me tiraram da sala. Saí dali aos trambolhões, passei no quarto dos internos, tirei o avental, vesti um paletó e foi correndo que eu tomei a Praça Quinze, Mantiqueira, Carandaí, subi Guajajaras, embarafustei por Bahia, invadi a casa do Teixeirão e subi as escadas do mirante onde ele estava instalado.”","“Chegou junto à mesa onde havia ossos e segurou um, longo, que eu logo saberia que era o da cana do braço. Com voz agradável, elocução fácil e rápida, começou a falar. Não mudava de tom, jamais mostrava entusiasmo, arrebatamento ou dava a impressão de cansaço. (...) Osso em punho começou a prelecionar e a mostrar com a ponta de um estilete os acidentes anatômicos que descrevia um por um como se Testut, que ele tinha de cor e salteado, estivesse escrito na peça esquelética que ele lia face por face, bordo por bordo, rugosidade por rugosidade, crista por crista, buraco por buraco, extremidade por extremidade.”"])
Q[(15,None)]=dict(tb=["T5"],gab="C",en="""15. Leia o trecho de *Beira-Mar*, de Pedro Nava:

“Para fazer um relato absolutamente cronológico teria de cair no que tenho evitado, que é o diário. Prefiro deixar a memória vogar, ir, vir, parar, voltar. Para *contar* um baralho de cartas a única coisa a fazer seria arrumá-lo diante do interlocutor, naipe por naipe e destes, colocar a seriação que vai do dois ao ás, ao curinga. Mas para explicar um jogo, um simples basto, para dizer duma dama é preciso falar no cinco, no seis, no valete, no rei, é necessário mostrar a barafunda das cartas e depois como elas vão saindo ao acaso e organizando-se em pares, trincas, sequências. Assim os fatos da memória. Para apresentá-los, cumpre dar sua raiz no passado, sua projeção no futuro. Seu desenrolar não é o de uma estória única mas o de várias e é por isto que vim separando os paus de meus estudos, as espadas de minha formação médica, os ouros de minhas convivências literárias e os corações do Movimento Modernista em Minas.”

(NAVA, Pedro. *Beira-Mar*. 2ª ed. R.J.: José Olympio, 1979, p.176.)

Com base na linguagem metafórica utilizada pelo memorialista, numere os trechos a seguir, de acordo com os respectivos naipes:

{{img:1}}

( )“Ora esta! Estamos provando do absinto francês, legítimo, do absinto de Verlaine, de Rimbaud e daquele casal devastado do quadro de Degas.”

( )“Com ele aprendemos a nossa Ortopedia e nunca mais esqueci como reduzir uma fratura, reencaixar uma luxação, imobilizar com talas...”

( )“Eu estava plenamente realizado com o lugar de interno da Santa Casa. Ganhava mais que na Higiene. E tinha um interesse profundo pela vida no hospital que atendia ao paroxismo de paixão que eu sentia pela medicina.”

( )“A Revista foi, cronologicamente, a terceira publicação dos novos surgida no Brasil. Só foi antecedida por Klaxon, de maio de 1922, e Estética, de setembro de 1924.”

A ordem a ser marcada na relação entre naipes e textos é:""",
 imgs=[(11,175,462,665,255)],
 alts=["I - II - III - IV","II - I - IV - III","III - IV - II - I","IV - III - I - II"])
Q[(16,None)]=dict(tb=[],gab="A",en="""16. Analisando uma peça de ouro, um ourives, pela coloração, desconfiou da existência de cobre no material. Pesou, então, a peça, encontrando 1,0kg. Após mergulhar o material num frasco contendo água, observou um deslocamento de água equivalente a 64,0 mL.

Conhecendo as densidades do ouro (19,00 g/mL) e do cobre (9,00 g/mL), o ourives calculou o valor aproximado da massa de cobre existente, que correspondia, em gramas, a:""",
 alts=["194,4.","208.5.","791,5.","805,6."])
Q[(17,None)]=dict(tb=[],gab="D",en="""17. As células de nosso corpo utilizam a “queima” da glicose para obtenção de energia de acordo com a reação representada pela seguinte equação não balanceada:

C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>(s) + O<sub>2</sub>(g) → CO<sub>2</sub>(g) + H<sub>2</sub>O(l)  ΔH° = - 2.803 kJ/mol.

A “queima” completa de 0,9kg de glicose produz""",
 alts=["90 g de água líquida.","134,4 L de gás na totalidade.","264 g de gás carbônico.","14.015 kJ de energia."])
Q[(18,None)]=dict(tb=[],gab="B",en="""18. Os CFCs (clorofluorocarbonos) ocasionam uma diminuição na camada de ozônio, ou seja, camada que protege a superfície da Terra de radiações ultravioleta. A difusão dos CFCs na estratosfera, cerca de 30km, leva à formação de radicais livres cloro, que reagem com ozônio, formando monóxido de cloro e oxigênio molecular.

Uma das alternativas para evitar a redução da camada de ozônio é a substituição dos CFCs pelo HFCs (hidrofluorocarbonos), apesar do alto custo desse processo.

Analisando o texto, é <u>FALSO</u> afirmar que:""",
 alts=["a equação simplificada do fenômeno de destruição da camada pode ser escrita como 2O<sub>3</sub>(g) = 3O<sub>2</sub>(g).","a ligação C-Cℓ é mais forte do que a ligação C-H.","os CFCs não são reativos na troposfera, ou seja, em baixa atmosfera.","os CFCs são praticamente insolúveis em água e, dessa forma, não são removidos pela chuva."])
Q[(19,None)]=dict(tb=[],gab="C",en="""19. Importante substância na medicina homeopática é a água. Essa substância, de acordo com conceito proposto por Jacques Benveniste, é capaz de reter uma memória das partículas nela dissolvidas, mesmo após diluir o suficiente para que não exista nenhuma molécula dessas partículas. A diluição deveria ser seguida de sucção, agitação. Assim, poder-se-ia explicar o poder terapêutico dos medicamentos homeopáticos. Aglomerados de moléculas de água formam os “clusters”, que apresentam natureza dinâmica com moléculas entrando e saindo deles a cada fração de segundo. Entretanto, a macroestrutura se preserva, apesar de tanto movimento.

A alteração na macroestrutura dos “clusters” é uma hipótese de como a informação fica armazenada.

Esses “clusters” são formados através de""",
 alts=["ligações covalentes apolares.","ligações covalentes polares.","ligações de hidrogênio.","ligações dipolos permanentes."])
Q[(20,None)]=dict(tb=[],gab="anulada",en="""20. Esta curva ilustra a variação de energia potencial (E<sub>p</sub>) em função da distância entre átomos, na formação de molécula de **hidrogênio**, a partir dos respectivos átomos constituintes.

{{img:1}}

No caso de formação de molécula de **nitrogênio**, a alteração na distância interatômica e na energia de ligação, no gráfico, seriam, respectivamente:""",
 imgs=[(15,148,175,672,365)],
 alts=["Maior/menor.","Maior/maior.","Menor/menor.","Menor/maior."])
Q[(21,None)]=dict(tb=[],gab="C",en="""21. Esta tabela informa a concentração de eletrólitos nos fluidos corporais extra e intracelulares, em mmol/L.

| Íons | Extracelular em mmol/L | Intracelular em mmol/L |
|---|---|---|
| Na<sup>+</sup> | 140 | 10 |
| K<sup>+</sup> | 4 | 140 |
| Mg<sup>2+</sup> | 1,5 | 30 |
| Ca<sup>2+</sup> | 2,5 | - |
| Cl<sup>-</sup> | 100 | 4 |
| HCO<sub>3</sub><sup>-</sup> | 27 | 10 |
| PO<sub>4</sub><sup>3-</sup> | 2 | 60 |

Analisando a tabela, é <u>INCORRETO</u> afirmar:""",
 alts=["A quantidade de ânions fosfato no fluido intracelular é igual a 5,7 g/L.","A quantidade de íons cloreto no fluido extracelular é de 0,1 mol/L.","O número de cargas positivas no fluido extracelular é igual a 148 mmol/L.","O potássio é o cátion mais importante no fluido intracelular; o sódio, o cátion mais importante no fluido extracelular."])
Q[(22,None)]=dict(tb=[],gab="B",en="""22. As energias relativas dos isômeros de alquenos podem ser estimadas pelas energias de hidrogenação. Este diagrama ilustra o conteúdo relativo de energia dos isômeros do buteno e do produto de hidrogenação, medidos pelos calores de hidrogenação.

Esse conteúdo fornece as estabilidades relativas desses isômeros.

{{img:1}}

Analisando as informações do diagrama, indique a alternativa <u>FALSA</u>.""",
 imgs=[(16,160,220,420,265)],
 alts=["A energia de isomerização cis-trans é, aproximadamente, de 17,9 cal/g.","A maior estabilidade entre os isômeros citados é do n-butano.","O calor de hidrogenação do buteno de maior energia é de 30,3 kcal.mol<sup>-1</sup>.","O calor de hidrogenação do buteno diasteroisômero mais instável é de 28,6 kcal/mol."])
Q[(23,None)]=dict(tb=[],gab="D",en="""23. Este quadro ilustra dados obtidos para a velocidade de desaparecimento do óxido nitroso gasoso – NO(g) – na reação com oxigênio gasoso – O<sub>2</sub>(g) – e formação de dióxido de nitrogênio gasoso – NO<sub>2</sub>(g).

| Experimento | [NO] mol/L | [O<sub>2</sub>] mol/L | Velocidade inicial (mol. L<sup>-1</sup>s<sup>-1</sup>) |
|---|---|---|---|
| I | 0,400 | 0,100 | 0,80 |
| II | 0,100 | 0,400 | 0,20 |
| III | 0,200 | 0,100 | 0,20 |
| IV | 0,400 | 0,300 | 2,40 |

Analisando o quadro, podemos afirmar que a expressão da lei de velocidade para essa reação é:""",
 alts=["V = K [NO]<sup>2</sup>[O<sub>2</sub>]<sup>2</sup>","V = K [NO] [O<sub>2</sub>]<sup>2</sup>","V = K [NO] [O<sub>2</sub>]","V = K [NO]<sup>2</sup>[O<sub>2</sub>]"])
Q[(24,None)]=dict(tb=[],gab="A",en="24. Apenas amônia gasosa – NH<sub>3</sub>(g) – é colocada num recipiente, em determinadas condições. Após fechado o recipiente, estarão presentes no sistema, além da amônia gasosa, gases nitrogênio e hidrogênio. O gráfico que melhor representa o equilíbrio obtido com a variação nas pressões parciais é:",
 imgs=[(17,130,212,185,165),(17,315,212,190,165),(17,497,212,195,165),(17,690,212,190,165)],
 alts=["{{img:1}}","{{img:2}}","{{img:3}}","{{img:4}}"])
Q[(25,None)]=dict(tb=[],gab="B",en="""25. O quadro abaixo exibe algumas características de materiais comuns, a 25ºC.

| | Material | Características |
|---|---|---|
| I | Café | [OH<sup>-</sup>] = 1,0 x 10<sup>-9</sup>mol/L |
| II | Hidróxido de sódio | 40g/L |
| III | Lágrimas | pH = pOH |
| IV | Leite de magnésia | pOH = 4 |
| V | Suco gástrico | [H<sup>+</sup>] = 1,0 x 10<sup>-1</sup>mol/L |

Os valores dos pH's dos materiais I,II,III,IV e V, a 25ºC, são, respectivamente:""",
 alts=["5 – 13 – 7 – 10 – 13.","5 – 14 – 7 – 10 – 1.","9 – 0 – 7 – 4 – 1.","9 – 0 – 7 – 4 – 13."])
Q[(26,None)]=dict(tb=[],gab="A",en="""26. O sistema tampão ácido carbônico–bicarbonato é o principal sistema tampão usado no controle de pH do sangue humano. Equilíbrios importantes nesse sistema podem ser representados da seguinte forma:

H<sup>+</sup>(aq) + HCO<sub>3</sub><sup>-</sup>(aq) = H<sub>2</sub>CO<sub>3</sub>(aq) = CO<sub>2</sub>(g) + H<sub>2</sub>O(l).

Analisando essas informações, é <u>FALSO</u> afirmar que:""",
 alts=["a pressão não afeta esse sistema químico homogêneo em equilíbrio.","a remoção de gás carbônico, por exalação, pode provocar uma alcalose com aumento do pH.","o ácido carbônico e o bicarbonato constituem um par ácido-base conjugado.","o aumento na concentração de CO<sub>2</sub>(g), por má expiração do ar, pode provocar uma acidose."])
Q[(27,None)]=dict(tb=[],gab="D",en="""27. Esta tabela fornece alguns potenciais-padrão de redução, em água a 25ºC, correspondentes a semi-equações representativas de semi-reações de redução.

| Semirreação | Potencial |
|---|---|
| Mg<sup>2+</sup>(aq) + 2e<sup>-</sup> → Mg(s) | E° = - 2,37 v |
| Al<sup>3+</sup>(aq) + 3e<sup>-</sup> → Al(s) | E° = - 1,66 v |
| Zn<sup>2+</sup>(aq) + 2e<sup>-</sup> → Zn(s) | E° = - 0,76 v |
| Fe<sup>2+</sup>(aq) + 2e<sup>-</sup> → Fe(s) | E° = - 0,44 v |
| 2H<sup>+</sup>(aq) + 2e<sup>-</sup> → H<sub>2</sub>(g) | E° = 0,00 v |
| Cu<sup>2+</sup>(aq) + 2e<sup>-</sup> → Cu(s) | E° = + 0,34 v |
| Ag<sup>+</sup>(aq) + e<sup>-</sup> → Ag(s) | E° = + 0,80 v |

Analisando apenas as informações dessa tabela e baseando-se em seus conhecimentos de eletroquímica, foram feitas as seguintes afirmativas:

I- A diferença de potencial padrão (ΔE°) da pilha formada entre alumínio e prata é de + 4,06v.

II- A prata metálica é o oxidante mais forte entre os presentes na tabela.

III- O magnésio é o metal que sofre oxidação mais facilmente.

IV- O metal mais provável de ser encontrado livre na natureza é a prata.

V- Uma solução azul de sulfato de cobre (II) não descora quando colocada num recipiente de ferro.

Estão <u>CORRETAS</u> apenas as afirmativas""",
 alts=["I e II.","I, III e V.","II, IV e V.","III e IV."])
Q[(28,None)]=dict(tb=[],gab="A",en="""28. A **merbromina** (comercializada como **mercurocromo**) é um antisséptico tópico, descoberto em 1919, que ainda é usado em alguns países, para pequenos cortes e ferimentos. No Brasil e também em outros países, não é mais utilizado, devido à presença de mercúrio em sua composição. Outra razão de sua exclusão do mercado é o fato de a cor vermelho-escura tingir a pele, tornando muito mais difícil a detecção de qualquer eritema ou inflamação, indicativos de infecção. Além disso, bactérias mais agressivas são capazes de crescer no vidro de mercurocromo. A merbromina é um sal dissódico, composto de organomercúrio e fluoresceína, cuja estrutura está representada abaixo.

{{img:1}}

Analisando essa espécie química, indique a afirmativa <u>INCORRETA</u>.

A estrutura apresenta""",
 imgs=[(19,250,280,330,260)],
 alts=["cinco anéis aromáticos.","onze insaturações.","átomos de carbono primário, secundário e terciário.","fórmula molecular: C<sub>20</sub>H<sub>8</sub>Br<sub>2</sub>HgNa<sub>2</sub>O<sub>6</sub>."])
Q[(29,None)]=dict(tb=[],gab="C",en="""29. As prostaglandinas apresentam grande variedade de efeitos fisiológicos. Parecem estar envolvidas nas defesas naturais do corpo contra todas as formas de mudança. Estimulam a produção de esteróides pelas glândulas suprarrenais e a liberação de insulina do pâncreas.

{{img:1}}

Analisando a estrutura da PGE<sub>1</sub>, é <u>INCORRETO</u> afirmar que ela é constituída de""",
 imgs=[(19,205,825,385,205)],
 alts=["uma cadeia lateral, contendo um grupo hidroxila da função álcool.","uma cadeia lateral terminada com grupo carboxila de ácido carboxílico.","um diasteroisômero geométrico, representado por uma configuração cis.","um ácido graxo de 20 carbonos, contendo um anel de cinco membros."])
Q[(30,None)]=dict(tb=[],gab="A",en="""30. Lipídeos simples são ésteres de ácidos graxos que podem ser óleos ou gorduras, normalmente sendo insaturados ou saturados. Observe, nesta tabela, alguns ácidos graxos comuns.

| Ácidos graxos | Fórmulas | Fonte | Temperatura de fusão (ºC) |
|---|---|---|---|
| Esteárico | C<sub>17</sub>H<sub>35</sub>COOH | Toucinho | ? |
| Linoleico | C<sub>17</sub>H<sub>31</sub>COOH | Óleo de linhaça | -5 |
| Oleico | C<sub>17</sub>H<sub>33</sub>COOH | Óleo de Olivas | 13 |
| Palmítico | C<sub>15</sub>H<sub>31</sub>COOH | Semente de algodão | 63 |

Analisando a tabela, assinale a alternativa <u>INCORRETA</u>.""",
 alts=["A fórmula do triglicerídeo formado com ácido oleico é C<sub>21</sub>H<sub>38</sub>O<sub>4</sub>.","A temperatura de fusão do ácido esteárico é maior do que 63ºC.","O número de insaturações na cadeia do ácido linoleico é 2.","Os ácidos saturados, na tabela, são Esteárico e Palmítico."])

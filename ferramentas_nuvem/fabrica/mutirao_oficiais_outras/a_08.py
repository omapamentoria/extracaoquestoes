exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/hdr.py').read())
P='P0795-Q%03d'
fora(L,P%1,'a questão depende do texto-base e da tirinha do Hagar (página 2: "Quando pensamos em comunicação…"), que não entraram em nenhuma questão nem nos textos-base; o recorte só mostra a pergunta')
fora(L,P%4,'o espectro eletromagnético e a tabela de intervalos de frequência são desenho vetorial; as imagens extraídas são só fragmentos ("luz visível", cabeçalhos girados da tabela) e o texto solto está embaralhado; precisa refazer o recorte das figuras')
marca(L,P%12,'conferido no recorte: fluxograma (imagem grande) e tabela P1–P4 corretos; alternativas corretas')
marca(L,P%19,'conferido no JSON: tabela em imagem mantida, fonte e alternativas corretas')
ed(L,P%23,alts=['Mistura ácida: iii; mistura básica: i; mistura neutra: ii','Mistura ácida: ii; mistura básica: i; mistura neutra: iii','Mistura ácida: i; mistura básica: iii; mistura neutra: ii','Mistura ácida: ii; mistura básica: iii; mistura neutra: i','Mistura ácida: i; mistura básica: ii; mistura neutra: iii'],motivo='alternativas eram o quadro (Mistura ácida / básica / neutra), cinco linhas A–E conferidas com o recorte da Q23; as tabelas soltas no fim do enunciado foram retiradas')
sub_st(P%23,r'(?s)\n\n\| \*\*Mistura ácida\*\*.*\Z','')
# Q024: texto-base das 25–29 colado na alternativa E
d=pend(P%24); E=d['alternativas'][-1]['texto']; i=E.index('**PSYCHOLOGY OF MONEY**'); t=E[i:]
t=t.replace('**PSYCHOLOGY OF MONEY** ','**PSYCHOLOGY OF MONEY**\n\nWant happiness? Don’t Buy More Stuff — Go on Vacation\n\n') if False else t
t=t.replace('**PSYCHOLOGY OF MONEY** Want happiness? Don’t Buy More Stuff — Go on Vacation When it comes','**PSYCHOLOGY OF MONEY**\n\n**Want happiness? Don’t Buy More Stuff — Go on Vacation**\n\nWhen it comes')
t=t.replace('By Gary Belsky & tom Gilovich | July 21, 2011 Given','By Gary Belsky & Tom Gilovich | July 21, 2011\n\nGiven')
t=t.replace('we must be selective. that raises','we must be selective.\n\nThat raises').replace('at tom’s home','at Tom’s home').replace('buck. indeed,','buck.\n\nIndeed,').replace('“money well spent¨. this **might**','“money well spent”.\n\nThis **might**').replace('there’s been','There’s been').replace('in one sense','In one sense')
t='**Leia o texto para responder às questões de números 25 a 29.**\n\n'+t
ed(L,P%24,alts=[None,None,None,None,'25.'],motivo='texto-base em inglês (Q25–29) que veio colado na alternativa E levado para essas questões; maiúsculas iniciais restauradas (versaletes do PDF)')
for n in range(25,30): prefixo(P%n,t,'texto-base (veio colado na alternativa E da Q24) posto no começo da questão')
ed(L,P%29,pares=[(' matemática','')],motivo='título de seção "MATEMÁTICA" colado na alternativa E retirado')
full(L,P%32,'Uma estrada em obra de ampliação tem no acostamento três montes de terra, todos na forma de um cone circular reto de mesma altura e mesma base. A altura do cone mede 1,0 metro e o diâmetro da base 2,0 metros. Sabe-se que a quantidade total de terra é suficiente para preencher completamente, sem sobra, um cubo cuja aresta mede x metros.\n\nO valor de x é\n\nAdote \\(\\pi = 3\\)',alts=['\\(\\sqrt[3]{2}\\).','\\(\\sqrt[3]{3}\\).','\\(\\sqrt[3]{4}\\).','\\(\\sqrt[3]{5}\\).','\\(\\sqrt[3]{6}\\).'],motivo='enunciado e raízes cúbicas lidos no recorte; "Adote π = 3" estava no meio das alternativas')
ed(L,P%34,pares=[('{{img:2}}','')] if False else (),alts=['a função f é definida por \\(f(x) = 2 + 3 \\cdot \\operatorname{sen} x\\).','f é crescente para todo x tal que \\(x \\in [\\pi; 2\\pi]\\).','o conjunto imagem da função f é [2; 4].','para \\(y = f\\left(\\frac{19\\pi}{4}\\right)\\), tem-se \\(2 < y < 4\\).','o período de f é \\(\\pi\\).'],remove=[2],motivo='alternativas C e D com "19π/4" lido no recorte; imagem 2 era só o cabeçalho "Questão 35 / FÍSICA" e foi retirada')
marca(L,P%39,'conferido no JSON: figura do pêndulo mantida; enunciado e alternativas corretos')
ed(L,P%42,alts=[None,None,None,None,'planeja a expansão das lavouras, barrando o desmatamento e os impactos ambientais.'],pares=[('autossuficiência nas matérias-primas para a indústria. (B) planeja a expansão das lavouras, barrando o desmatamento e os impactos ambientais.','autossuficiência nas matérias-primas para a indústria.')],motivo='a 5ª alternativa veio colada na D; no PDF ela está rotulada "(B)" por erro de impressão; separada como alternativa E, texto copiado igual')
ed(L,P%44,pares=[('***DOMíNIOS MORfOcLIMáTIcOS***','**DOMÍNIOS MORFOCLIMÁTICOS**')],motivo='conferido: mapa (imagem) mantido; título em versaletes normalizado')
ed(L,P%46,pares=[('Glicose Glicólise Ácido pirúvico Fermentação Etanol, CO e ATP 2','Glicose → Glicólise → Ácido pirúvico → Fermentação → Etanol, CO\\(_2\\) e ATP'),('Glicose Glicólise Ácido pirúvico Fermentação Ácido láctico e ATP','Glicose → Glicólise → Ácido pirúvico → Fermentação → Ácido láctico e ATP'),('Glicose Glicólise Ácido pirúvico Ciclo de Krebs Cadeia respiratória H O, CO e ATP 2 2','Glicose → Glicólise → Ácido pirúvico → Ciclo de Krebs → Cadeia respiratória → H\\(_2\\)O, CO\\(_2\\) e ATP')],motivo='esquemas lidos no recorte (setas e subíndices); tabela conferida')
# Q052 / Q054
lirica='**Texto II: MUTANTE**\n\nQuando eu me sinto um pouco rejeitada  \nMe dá um nó na garganta  \nChoro até secar a alma de toda mágoa  \nDepois eu passo pra outra\n\nComo um mutante  \nno fundo sempre sozinha  \nSeguindo o meu caminho  \nAi de mim que sou romântica!\n\n(Rita Lee e Roberto de Carvalho) (http: //www.vagalume.com.br/rita-lee/mutante.html Acesso em: 25.09.2011. Adaptado.)'
sub_st(P%52,r'\{\{fonte:1\}\}\n\n','')
setf(P%52,fontes=[])
ed(L,P%52,pares=[(' **Texto II: MUTaNTE** Quando eu me sinto um pouco rejeitada Me dá um nó na garganta Choro até secar a alma de toda mágoa Depois eu passo pra outra','')],motivo='conferido: a letra "Mutante" (Texto II) que veio colada na E e depois das alternativas, com a fonte (Rita Lee e Roberto de Carvalho) que estava no começo, foi levada para as Q53 e Q54')
descarta_apos(L,P%52,'estrofe final da letra "Mutante" levada junto com o Texto II para as Q53 e Q54')
for n in (53,54): prefixo(P%n,lirica,'Texto II (letra "Mutante", veio colada na Q52) posto no começo da questão')
sub_st(P%54,r'\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n','')
setf(P%54,fontes=[])
ed(L,P%54,pares=[(' É consenso pensar em *network* como uma rede de relações sociais, no mundo virtual ou real, que favorece o auxílio mútuo entre pessoas que sejam amigas. Essas redes sociais promovem o apoio mútuo para a ascensão no trabalho, para o acesso a espaços de lazer e para a solução de problemas diversos do cotidiano.','')],motivo='conferido: as duas fontes no começo (Cícero e Montesquieu) são dos Textos I e II da proposta de Redação; o texto "É consenso pensar em network…" e a proposta de Redação depois da E não são desta questão; retirados')
descarta_apos(L,P%54,'proposta de Redação depois da alternativa E não é desta questão')

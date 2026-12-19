exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/hdr.py').read())
P='P0797-Q%03d'
marca(L,P%2,'conferido no JSON: gráfico em imagem mantido, fontes e alternativas corretas; "MULTIDISCIPLINAR" é título de seção')
fora(L,P%10,'figura do enunciado e as cinco alternativas A–E são imagens (logo Fatec girado/espelhado); a extração separou 6 imagens fora de ordem e não dá para ter certeza de qual imagem é cada alternativa (a correta é a única só rotacionada, sem espelhamento)')
full(L,P%14,'Considere uma sequência finita formada por números inteiros positivos. Escolhido o primeiro termo (\\(a_1\\)) da sequência; adota-se, a partir do segundo termo, o seguinte procedimento para a obtenção do n-ésimo termo (\\(a_n\\)):\n\n\\(a_n = \\begin{cases} \\dfrac{a_{n-1}}{2}, & \\text{se } a_{n-1} \\text{ é par} \\\\ 3\\cdot a_{n-1} + 1, & \\text{se } a_{n-1} \\text{ é ímpar} \\end{cases}\\)\n\npara **n** natural maior ou igual a 2.\n\nO último termo da sequência é obtido quando, ao aplicar o procedimento, se obtém pela primeira vez o número 1.\n\nNessas condições, se \\(a_1 = 12\\), então a quantidade de termos da sequência obtida é',motivo='fórmula por partes (chave desenhada) lida no recorte e transcrita em KaTeX; conferido: 12, 6, 3, 10, 5, 16, 8, 4, 2, 1 → 10 termos')
descarta_apos(L,P%14,'"HISTÓRIA" depois da E é título de seção')
# Q024 + base inglês
d=pend(P%24); base=limpa_base(d['apos_alternativas']).strip()+'\n\n(*Newsweek*, 14.10.2011. Adaptado)\n\n*on behalf of: em nome de*  \n*murder: assassinato*  \n*crack down: usar de repressão com punição severa*'
sub_st(P%24,r'\n\n\{\{fonte:1\}\}','')
setf(P%24,fontes=[])
ed(L,P%24,pares=[(' **INgLÊS**','')],motivo='conferido no recorte: modelo molecular (imagem) mantido; a fonte (Newsweek) e o glossário que estavam depois da figura são do texto em inglês e foram levados com ele para as Q25–29; título "INGLÊS" retirado')
descarta_apos(L,P%24,'texto em inglês "Fight the Violence!" (Q25–29) levado para essas questões')
for n in range(25,30): prefixo(P%n,base,'texto-base em inglês (veio depois da alternativa E da Q24) posto no começo da questão')
ed(L,P%29,alts=[None,None,None,'They had been implementing Kennedy’s Operation Ceasefire, as it has come to be known, in more than 70 cities.','They have been implementing Kennedy’s Operation Ceasefire, as it has come to be known, in more than 70 cities.'],remove=[1],motivo='hífen de quebra de linha "Cease-fire" → "Ceasefire" (como no enunciado); imagem 1 era só a faixa do título da próxima seção e foi retirada')
full(L,P%33,'Considere a matriz \\(M = \\begin{bmatrix} 0 & \\operatorname{sen} x \\\\ \\cos x & 0 \\end{bmatrix}\\). A soma dos elementos da matriz \\(M^2\\) é',alts=['\\(\\operatorname{sen} 2x\\).','\\(\\operatorname{sen}\\frac{x}{2}\\).','\\(\\operatorname{sen} x^2\\).','con 2x.','\\(\\operatorname{sen}\\frac{x}{2}\\).'],remove=[1],motivo='enunciado (matriz) lido no recorte; imagem retirada porque a matriz foi transcrita; alternativas conferidas: B e E são iguais e D é "con 2x" no próprio PDF (cópia fiel)')
sub_st(P%37,r'\n\n\(I\)\n\n\{\{img:1\}\}','\n\n{{img:1}}',)
setf(P%37,motivo='conferido no recorte: figura com as 3 montagens (I, II, III) mantida; rótulo solto "(I)" retirado do texto')
descarta_apos(L,P%44,'"BIOLOGIA" depois da E é título de seção')
marca(L,P%44,'conferido no JSON: afirmações e alternativas corretas')
ed(L,P%46,alts=['Giardíase — Tomar vacinas.','Amarelão — Usar calçados.','Teníase — Lavar bem as frutas e verduras.','Ascaridíase — Combater os mosquitos transmissores.','Esquistossomose — Evitar comer carne crua ou mal cozida.'],motivo='alternativas eram tabela (doença parasitária / medida profilática); cada linha virou "doença — medida"')
# Q049
d=pend(P%49); E=d['alternativas'][-1]['texto']; j=E.index('**Leia o texto a seguir')
head='**Leia o texto a seguir para responder às questões de números 50 a 53.**'
p1=E[j:].split('** ',1)[1].split('\n\n{{img:2}}')[0].strip()
b49=head+'\n\n'+p1+'\n\n'+limpa_base(d['apos_alternativas']).strip().replace('es-corridas','escorridas')+'\n\n(MONTEIRO, Karla. A pior escola do Brasil? Revista *Samuel*, número 1, 2012, p.36-39. Adaptado).'
ed(L,P%49,alts=[None,None,None,None,'*Plantae* agrupa seres vivos pluricelulares, clorofilados e eucariontes.'],remove=[2],motivo='texto-base das Q50–53 que veio colado na E e depois dela levado para essas questões; imagem 2 era só a faixa "PORTUGUÊS"; fonte do texto (Monteiro) levada junto')
sub_st(P%49,r'\n\n\{\{fonte:2\}\}','')
setf(P%49,fontes=['(César da Silva Júnior & Sezar Sasson. *Biologia 2 – Seres vivos.* São Paulo: Saraiva 2002.)'])
descarta_apos(L,P%49,'texto-base das Q50–53 levado para essas questões')
for n in range(50,54): prefixo(P%n,b49,'texto-base (veio depois da alternativa E da Q49) posto no começo da questão')
sub_st(P%54,r'\n\n\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n\{\{fonte:3\}\}','')
setf(P%54,fontes=[],motivo='conferido: as 3 fontes (Monja Cohen, Klavdianos, Moreira) e o texto "Dizem que estar zen…" depois da E são da proposta de Redação, não desta questão; retirados')
descarta_apos(L,P%54,'proposta de Redação depois da alternativa E não é desta questão')

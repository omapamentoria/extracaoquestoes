exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
# ---------- P1332 ----------
# Texto 1 (Drummond) para a Q009, montado do texto do PDF (p.2)
lin=open('/tmp/claude-0/s/304092147065/scratchpad/tx/P1332.txt').read().split('\n')
i0=[k for k,l in enumerate(lin) if 'DIVAGAÇÕES SOBRE AS ILHAS' in l][0]
i1=[k for k,l in enumerate(lin) if 'CARLOS DRUMMOND DE ANDRADE' in l][0]
corpo=[]
for l in lin[i0+1:i1]:
    s=l.strip()
    if not s: continue
    m=re.match(r'^(\d{1,2})\s{2,}(.*)$',s)
    corpo.append(('**%s** '%m.group(1)+m.group(2)) if m else s)
t=' '.join(corpo)
t=re.sub(r'\s+',' ',t)
for a,b in [('pecúnia1','pecúnia<sup>1</sup>'),('pélago2','pélago<sup>2</sup>'),('sovertesse3','sovertesse<sup>3</sup>'),('Pasárgada4','Pasárgada<sup>4</sup>')]: assert a in t,a; t=t.replace(a,b)
for ini in ['De há muito sonho','A ilha que traço','E por que nos seduz']:
    k=t.index(ini); 
    # número de linha pode estar colado antes do início do parágrafo
    m=re.search(r'(\*\*\d+\*\* )?'+re.escape(ini),t); t=t[:m.start()]+'\n\n'+t[m.start():]
t=t.replace('Objetais-me','Objetais-me')
T1='**TEXTO 1**\n\n**DIVAGAÇÕES SOBRE AS ILHAS**\n\n'+t+'\n\n**CARLOS DRUMMOND DE ANDRADE**  \n**Adaptado de Poesia e prosa. Rio de Janeiro: Nova Aguilar, 1979.**\n\n<sup>1</sup> Pecúnia: pagamento.  \n<sup>2</sup> Pélago: profundidade.  \n<sup>3</sup> Soverter: fazer desaparecer.  \n<sup>4</sup> Pasárgada: localidade fictícia em poema de Manuel Bandeira onde o eu lírico seria sempre feliz.'
open('/tmp/claude-0/s/304092147065/scratchpad/T1_1332.txt','w').write(T1)
# Q009
subs(L,'P1332-Q009',[('  \nTEXTO','')],'"TEXTO" depois da alternativa D é cabeçalho do texto seguinte')
st_sub('P1332-Q009',r'\n\n\{\{fonte:2\}\}','','a fonte 2 (Bauman) é do Texto 2, não desta questão')
prefixo('P1332-Q009',T1,'Texto 1 (Drummond), citado nas alternativas pelas linhas, posto no começo da questão (extrator não o trouxe)')
upd('P1332-Q009',fontes=['**Adaptado de nanihumor.com/2013/10/solidao.html.**'])
T2=base_de('P1332-Q009',corta=r'A SOLIDÃO É A GRANDE')
T2='**TEXTO 2**\n\n'+T2.replace('A SOLIDÃO É A GRANDE AMEAÇA','**A SOLIDÃO É A GRANDE AMEAÇA**',1)+'\n\n**ZYGMUNT BAUMAN**  \n**Adaptado de fronteiras.com/artigos/zygmunt-bauman-la-solidao-e-a-grande-ameaca.**'
dist('P1332-Q009',[f'P1332-Q{k:03d}' for k in (10,11,12,13)],T2,'texto-base (Texto 2, Bauman) que veio depois da alternativa D levado para as questões 10–13 que o usam')
# Q013: alt D "LINGUAGENS" colado; Texto 3 (cartum) vai para Q014 e Q015
subs(L,'P1332-Q013',[(' LINGUAGENS','')],'"LINGUAGENS" depois da D é cabeçalho de página')
img3=R+'/_banco/questoes/USS/2019/P1332/img/Q013_img1.png'
T3='**TEXTO 3**\n\n{{imgx:1}}\n\n**malvados.com.br**'
upd('P1332-Q013',remove_imagens=[1])
descarta_apos(L,'P1332-Q013','Texto 3 (tirinha Malvados) que veio depois da alternativa D levado para as questões 14 e 15, que se referem aos quadrinhos')
for q in ('P1332-Q014','P1332-Q015'): prefixo(q,T3,'Texto 3 (tirinha) posto no começo da questão',[img3])
# Q015: fonte 1 (diaridetarragona) é da notícia em espanhol; proposta de redação descartada; texto espanhol vai às Q016–Q020-ESP
st_sub('P1332-Q015',r'\{\{fonte:1\}\}\n\n','','a fonte "diaridetarragona" pertence à notícia em espanhol (Q16–Q20 ESP), não a esta questão')
upd('P1332-Q015',fontes=[])
ESP=base_de('P1332-Q015',corta=r'ENFERMEDADES ERRADICADAS')
ESP=ESP.replace('ENFERMEDADES ERRADICADAS REBROTAN POR LA  \nMOVILIDAD Y LOS MOVIMIENTOS ANTIVACUNAS','**ENFERMEDADES ERRADICADAS REBROTAN POR LA MOVILIDAD Y LOS MOVIMIENTOS ANTIVACUNAS**',1)+'\n\n**Adaptado de www.diaridetarragona.com**'
dist('P1332-Q015',[f'P1332-Q{k:03d}-ESP' for k in range(16,21)],ESP,'texto-base em espanhol que veio depois da alternativa D (e a proposta de redação, que não é desta questão) — espanhol levado para Q16–Q20-ESP; redação descartada')
# Q020-ESP: texto em inglês -> Q016–Q020-ING
subs(L,'P1332-Q020-ESP',[('  \nLINGUAGENS INGLÊS','')],'"LINGUAGENS INGLÊS" depois da D é cabeçalho da seção seguinte')
ING=base_de('P1332-Q020-ESP',fim=r'\n+LINGUAGENS INGLÊS\s*$')
ING=ING.replace('WHY THE REFUSAL TO VACCINATE YOUR CHILDREN  \nIS DANGEROUS FOR YOUR ENTIRE COMMUNITY','**WHY THE REFUSAL TO VACCINATE YOUR CHILDREN IS DANGEROUS FOR YOUR ENTIRE COMMUNITY**',1)
dist('P1332-Q020-ESP',[f'P1332-Q{k:03d}-ING' for k in range(16,21)],ING,'texto-base em inglês que veio depois da alternativa D levado para Q16–Q20-ING')
marca(L,'P1332-Q035','conferido no recorte: foto da clivagem mantida; "brasilescola.uol.com.br" é a fonte da figura')
marca(L,'P1332-Q055','conferido no recorte: charge do Henfil mantida; o endereço é a fonte da charge')
# Q054: legenda + 4 alternativas são figuras
pg=26
leg=crop('P1332-Q054',pg,(334,242,727,483),'leg')
al=[crop('P1332-Q054',pg,b,n) for n,b in zip('ABCD',[(52,593,379,866),(490,593,818,866),(52,881,379,1153),(490,881,818,1153)])]
full(L,'P1332-Q054','Nem sempre as representações do espaço precisam seguir as proporções da escala cartográfica. Nas anamorfoses, a área de cada território é representada, de acordo com a grandeza de uma variável e não de acordo com a sua superfície em quilômetros quadrados.\n\n{{imgx:1}}\n\nConsiderando a legenda acima, a anamorfose que representa, de forma adequada, a proporção de habitantes do Brasil em cada macrorregião é',
     alts=['{{imgx:%d}}'%k for k in (2,3,4,5)],remove=[1,2,3,4,5],extra=[leg]+al,motivo='legenda e as 4 anamorfoses (A–D) recortadas nítidas da página 26 (a extração tinha figuras cortadas e a B faltava)')
# Q060: tabela periódica é apêndice da prova
subs(L,'P1332-Q060',[(' CLASSIFICAÇÃO PERIÓDICA DOS ELEMENTOS (Adaptado da IUPAC - 2018)','')],'título da tabela periódica (apêndice da prova) colado na alternativa D saiu')
descarta_apos(L,'P1332-Q060','a tabela periódica depois das alternativas é apêndice da prova (não é desta questão)')
upd('P1332-Q060',remove_imagens=[2],motivo='imagem 2 = tabela periódica do apêndice, removida; mapa (imagem 1) conferido no recorte')

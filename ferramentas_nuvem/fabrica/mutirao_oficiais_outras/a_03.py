exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/hdr.py').read())
# Q042: alternativas em tabela + texto multidisciplinar que veio no fim
d=pend('P0787-Q042'); st=d['statement']
i=st.index('**multiDisCipliNAr**'); multi=st[i:].replace('**multiDisCipliNAr**','').strip()
multi=multi.replace('{{fonte:2}}','(http://www.comciencia.br/comciencia/?section=8&edicao=32&id=379, acessado em 14.09.2009. Adaptado.)')
# o texto termina antes da fonte? (a fonte aparece no meio no extrator; recoloca no fim)
multi=multi.replace('\n\n(http://www.comciencia.br/comciencia/?section=8&edicao=32&id=379, acessado em 14.09.2009. Adaptado.)','')+'\n\n(http://www.comciencia.br/comciencia/?section=8&edicao=32&id=379, acessado em 14.09.2009. Adaptado.)'
sub_st('P0787-Q042',r'(?s)\n\n\*\*multiDisCipliNAr\*\*.*\Z','')
rows=[('Transcrição','Tradução','mARN','Aminoácido','tARN','Ribossomo','Proteína'),('Tradução','Transcrição','tARN','Polipeptídeo','rARN','mARN','Proteína'),('Transcrição','Tradução','rARN','Aminoácido','tARN','Ribossomo','Glicerol'),('Tradução','Transcrição','rARN','Proteína','tARN','Proteína','mARN'),('Transcrição','Transcrição','tARN','Glicerol','mARN','Aminoácido','rARN')]
alts=['A: %s; B: %s; 1: %s; 2: %s; 3: %s; 4: %s; 5: %s'%r for r in rows]
setf('P0787-Q042',alternativas=dict(zip('ABCDE',alts)),fontes=['(Adaptado de http://www.geocities.com/ctv11ano/imsinpro.jpg . Acessado em 20.09.2009)'],motivo='conferido no recorte: figura mantida; quadro de alternativas transcrito (cada linha = A: …; B: …; 1…5); título "MULTIDISCIPLINAR" e texto "Resíduo eletrônico" saíram do fim da questão e foram levados às questões 43–48')
for n in range(43,49):
    prefixo('P0787-Q%03d'%n,'**Resíduo eletrônico: redução, reutilização e reciclagem**\n\n'+multi.split('**Resíduo eletrônico: redução, reutilização e reciclagem**',1)[1].strip(),'texto-base "Resíduo eletrônico" (seção Multidisciplinar), que veio no fim da Q42, posto no começo da questão')
# Q045
sub_st('P0787-Q045',r'\n\n\{\{fonte:1\}\}','')
setf('P0787-Q045',fontes=[],alternativas=dict(zip('ABCDE',['II – I – IV – III.','III – II – IV – I.','I – III – II – IV.','III – IV – II – I.','II – IV – I – III.'])),motivo='conferido no recorte: figura da placa mantida; alternativas separadas; o texto "Técnica permite reciclagem…" que veio colado na E foi levado para a Q46')
prefixo('P0787-Q046','**Leia o texto a seguir.**\n\n**Técnica permite reciclagem de placas de circuito impresso e recuperação de metais**\n\nCircuitos eletrônicos de computadores, telefones celulares e outros equipamentos poderão agora ser reciclados de forma menos prejudicial ao ambiente graças a uma técnica que envolve a moagem de placas de circuito impresso. O material moído é submetido a um campo elétrico de alta tensão para separar os materiais metálicos dos não-metálicos, visto que a enorme diferença entre a condutividade elétrica dos dois tipos de materiais permite que eles sejam separados.\n\n(http://www.inovacaotecnologica.com.br/noticias/noticia.php?artigo=010125070306, acessado em 04.09.2009. Adaptado.)','texto-base que veio colado na alternativa E da Q45 (e sua fonte), posto no começo da questão')
# Q048
d=pend('P0787-Q048'); base=limpa_base(d['apos_alternativas']).strip()
fonte='(CARLOS, Newton. Narcotráfico corrói a estabilidade do estado mexicano. *In: Mundo – geografia e política internacional*. edição 100, ano 17, n. 4, agosto/2009, p. 11. Adaptado)'
base=base.replace('**Leia o texto e responda às questões**\n\n**49 a 52.**','**Leia o texto e responda às questões 49 a 52.**')+'\n\n'+fonte
descarta_apos(L,'P0787-Q048','texto-base das questões 49–52 (e a seção "Português") que veio depois da alternativa E, levado para as Q49–52')
sub_st('P0787-Q048',r'\n\n\{\{fonte:1\}\}','')
ed(L,'P0787-Q048',pares=[(' **pOrtuguês**','')],motivo='título de seção "PORTUGUÊS" colado na alternativa E retirado')
setf('P0787-Q048',fontes=[])
for n in range(49,53): prefixo('P0787-Q%03d'%n,base,'texto-base (veio depois da alternativa E da Q48) posto no começo da questão')
# Q050 / Q054
ed(L,'P0787-Q050',pares=[('eximi-do','eximido')],motivo='hífen de quebra de linha: "eximi-do" → "eximido" (alternativa B)')
descarta_apos(L,'P0787-Q054','texto da proposta de redação ("Temos presenciado…") que veio depois da alternativa E não é desta questão')
ed(L,'P0787-Q054',pares=[(' **rrEEDDAAÇÇÃÃOO**','')],motivo='título de seção "REDAÇÃO" colado na alternativa E retirado')

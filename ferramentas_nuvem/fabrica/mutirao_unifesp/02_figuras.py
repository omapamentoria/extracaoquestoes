# Mutirão Unifesp, passo 2: questões em que as ALTERNATIVAS são figuras (obras de arte, uma por letra) e o quadrinho-base das questões 31–33 de 2018.
# As figuras foram recortadas do PDF por crop_alts.py (correcoes/unifesp_img/); as legendas das obras foram lidas no recorte da página.
import json,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp.json'; IMG=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp_img'
C=json.load(open(CF))
for o in [o for o in C if isinstance(C[o],dict) and C[o].get('_script')=='02_figuras']: del C[o]
def alts(pid,q,legs):
    return [(f'{{{{imgx:{k}}}}}'+('\n\n'+l if l else '')) for k,l in enumerate(legs,1)],[f'{IMG}/{pid}_Q{q:03d}_{L}.png' for L in 'ABCDE'[:len(legs)]]
# 2017 Q030 (Magritte)
a,ex=alts('P9832',30,['(*A cascata*, 1961.)','(*A explicação*, 1954.)','(*O sedutor*, 1953.)','(*As férias de Hegel*, 1958.)','(*Decalcomania*, 1966.)'])
C['P9832-Q030']={'_script':'02_figuras','motivo':'alternativas são figuras (uma por letra, em duas colunas): o extrator as misturou; cada uma recortada da página, na ordem A–E, com a legenda lida no recorte; enunciado reunido num parágrafo só e rótulo "(C)" solto retirado',
 'statement_sub':[['(?s)\\A.*\\Z','Nesta obra, o observador é atraído por uma ideia poética: a de um objeto que assume a substância do material em que se sente à vontade.\n\n{{fonte:1}}\n\nTal comentário aplica-se à seguinte obra do pintor belga René Magritte (1898-1967):']],
 'alternativas_lista':[[L,t] for L,t in zip('ABCDE',a)],'remove_imagens':[1,2,3,4],'imagens_extra':ex}
a,ex=alts('P9837',30,['(René Magritte. *Império das luzes*, 1954.)','(Pablo Picasso. *As senhoritas de Avignon*, 1907.)','(Henri Matisse. *Violinista à janela*, 1917.)','(Roy Lichtenstein. *Luminárias vermelhas*, 1990.)',''])
C['P9837-Q030']={'_script':'02_figuras','motivo':'alternativas são figuras (A–B na coluna da esquerda, C–E na da direita): o extrator juntou o resto com o quadrinho da questão seguinte; cada figura recortada da página, na ordem A–E, com a legenda lida no recorte (a E não tem legenda impressa); enunciado reunido num parágrafo só e rótulo "(C)" solto retirado',
 'statement_sub':[['(?s)\\A.*\\Z','Tal vanguarda rompeu radicalmente com a ideia de arte como imitação da natureza, prevalecente na pintura europeia desde a Renascença. Seus principais adeptos abandonaram as noções tradicionais de perspectiva, tentando representar solidez e volume numa superfície bidimensional, sem converter pela ilusão a tela plana num espaço pictórico tridimensional. Múltiplos aspectos do objeto eram figurados simultaneamente; as formas visíveis eram analisadas e transformadas em planos geométricos, que eram recompostos segundo vários pontos de vista simultâneos. Tal vanguarda era e dizia ser realista, mas tratava-se de um realismo conceitual, e não óptico.\n\n{{fonte:1}}\n\nUma pintura representativa da vanguarda à qual o texto se refere está reproduzida em:']],
 'alternativas_lista':[[L,t] for L,t in zip('ABCDE',a)],'remove_imagens':[1,2,3],'imagens_extra':ex}
a,ex=alts('P9842',30,['(René Magritte. *Variante da tristeza*.)','(Salvador Dalí. *Sonho causado pelo voo de uma abelha ao redor de uma romã um segundo antes de acordar*.)','(Wassily Kandinsky. *Composição VIII*.)','(Roy Lichtenstein. *No carro*.)','(Jackson Pollock. *Sem título*.)'])
C['P9842-Q030']={'_script':'02_figuras','motivo':'alternativas são figuras (A na coluna da esquerda, B–E na da direita): o extrator perdeu as legendas de B e D; cada figura recortada da página, na ordem A–E, com a legenda lida no recorte','alternativas_lista':[[L,t] for L,t in zip('ABCDE',a)],'remove_imagens':[1,2,3],'imagens_extra':ex}
C.setdefault('_casa',{})
# 2018 Q031–Q033: quadrinho-base ("Leia os quadrinhos...") que o extrator deixou na alternativa B da Q030
SNAP=json.load(open(R+'/_fabrica_tmp/unifesp_snap/int_P9837.json')); CAS={x['origem_texto']:x['id_banco'] for x in SNAP['casadas']}
for n in (31,32,33):
    o=f'P9837-Q{n:03d}'
    C[o]={'_script':'02_figuras','motivo':'quadrinho-base (cabeçalho "Leia os quadrinhos… questões 31 a 33", tira e endereço) que o extrator deixou na alternativa B da questão 30, posto no começo da questão','statement_sub':[['\\A','Leia os quadrinhos para responder às questões de **31** a **33**.\n\n{{imgx:1}}\n\n(http://etxerox.blogspot.com.br)\n\n']],'imagens_extra':[IMG+'/P9837_quadrinhos_Q031-33.png']}
    if o in CAS: C[o]['atualiza_texto']=True
    if o in CAS: C['_casa'][o]=[CAS[o],'mesma questão; o quadrinho-base (que o extrator tinha deixado na questão 30) foi posto no começo do enunciado']
C['P9842-Q036']={'_script':'02_figuras','motivo':'conferido no recorte: "(www.pinterest.co.uk)" é a fonte da tirinha, que fica abaixo da figura; nada a mudar'}
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print('ok')

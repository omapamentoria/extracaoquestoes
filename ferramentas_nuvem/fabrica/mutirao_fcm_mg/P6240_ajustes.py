#!/usr/bin/env python3
# FCM-MG Medicina 2016 (P6240): ajustes na extração, feitos lendo o PDF página a página. Idempotente (sempre parte das cópias *.pre_ajustes.json).
# Problemas da extração original:
#  - Q1..Q3 eram as instruções da capa (viraram "questões") e Q4 era o texto "TROTE NUNCA MAIS" colado à Q1; as Q2-Q4 reais
#    estavam dentro de um texto-base (T1). Aqui as Q1-Q4 reais são reconstruídas (gabarito oficial B, C, A, C) e o texto liga às Q1-Q6.
#  - Cabeçalhos de matéria ("QUÍMICA – QUESTÕES DE 16 A 25" etc.) estavam ligados como texto-base: removidos.
#  - Q11-Q15: cabeçalho das obras literárias ligado só à Q11; Q18: lista I-X dividida (parte virou texto-base da Q19).
#  - Q16/Q19: tabelas; Q23: expoente fora de lugar; Q24: figura cortada (faltava o isopreno I); Q36: rótulos 1-4 perdidos;
#    Q44: frase da escala de frequências perdida; Q46-Q50: raízes/frações/expoentes.
#  - Q51-55: só a versão Inglês estava extraída (sem idioma); inclui agora a versão Espanhol (gabarito oficial: C, A, D, A, D).
import json,os,copy,re,shutil
R='/home/user/extracaoquestoes'
D=f'{R}/_banco/questoes/FCM-MG/2016/P6240'
for f in ('questoes','textos_base'):
    if not os.path.exists(f'{D}/{f}.pre_ajustes.json'): shutil.copy(f'{D}/{f}.json',f'{D}/{f}.pre_ajustes.json')
Q0=json.load(open(f'{D}/questoes.pre_ajustes.json')); T0=json.load(open(f'{D}/textos_base.pre_ajustes.json'))
NL=json.load(open(f'{D}/textos_nao_ligados.json'))
por={q['numero']:q for q in Q0}
GAB={1:'B',2:'C',3:'A',4:'C'}
def alts(d): return [{'letra':k,'texto':v} for k,v in d.items()]

# ---------------------------------------------------------------- textos-base
tb_tpl=copy.deepcopy([t for t in T0 if t['id']=='P6240-T2'][0])
def tb(id,texto,questoes,paginas,tpl=tb_tpl):
    t=copy.deepcopy(tpl); t.update(id=id,texto=texto,questoes=questoes,paginas=paginas,alertas=[],fontes=[],imagens=[],recortes=[],faixa_questoes=None)
    t.pop('caixas',None); return t
# texto TROTE NUNCA MAIS (estava dentro do enunciado da antiga Q4)
e4=por[4]['enunciado']; i=e4.index('Para responder às questões'); j=e4.index('01. Sobre o texto')
trote=e4[i:j].strip().replace('<u>*Crônicas para ler na escola*</u>','*Crônicas para ler na escola*')
assert 'TROTE NUNCA MAIS' in trote and trote.rstrip().endswith('p.69-71.)')
t3=[t for t in T0 if t['id']=='P6240-T3'][0]
t9=[t for t in T0 if t['id']=='P6240-T9'][0]
ing=t9['texto'].split('**INSTRUCTIONS',1)[1]; ing='**INSTRUCTIONS'+ing
esp=NL[0]['texto']; esp=esp[esp.index('**“Lanzar'):esp.index('51. El anuncio')].strip()
assert esp.endswith('<u>el Pais</u>')
TB=[tb('P6240-T1',trote,[f'P6240-Q{n:03d}' for n in range(1,7)],[2]),
    [t for t in T0 if t['id']=='P6240-T2'][0],
    tb('P6240-T3',t3['texto'],[f'P6240-Q{n:03d}' for n in range(11,16)],[7],t3),
    tb('P6240-T9',ing,[f'P6240-Q{n:03d}-ING' for n in range(51,56)],[27],t9),
    tb('P6240-T11',esp,[f'P6240-Q{n:03d}-ESP' for n in range(51,56)],[29],t9)]
for n in (7,8,9): TB[1]['questoes']=[f'P6240-Q{n:03d}' for n in (7,8,9)]
TB[1]['alertas']=[]
TB[3]['texto']=ing; TB[4]['texto']=esp
TBID={q:t['id'] for t in TB for q in t['questoes']}

# ---------------------------------------------------------------- questões
out={}
def base(n,tpl=None):
    q=copy.deepcopy(tpl or por[n]); return q
def poe(q,**kw):
    q.update(kw); q['alertas']=kw.get('alertas',[]); q['status_revisao']='ajuste à mão (lido no PDF)'; return q
for n,q in por.items():
    q=copy.deepcopy(q)
    if n>=5: out[(n,None)]=q
tpl=por[5]
Q1=base(1,tpl); poe(Q1,id='P6240-Q001',numero=1,paginas=[2],enunciado='Sobre o texto, pode-se afirmar que:',
  alternativas=por[4]['alternativas'],imagens=[],fontes=[],apos_alternativas='',gabarito='B',anulada=False,recortes=[])
Q2=base(2,tpl); poe(Q2,id='P6240-Q002',numero=2,paginas=[3],enunciado='Assinale a relação INCORRETA entre a passagem do texto e a respectiva interpretação.',
  alternativas=alts({'A':'“O trote ‘se sustenta na ameaça e promove o terror’, como afirma Paulo Denisar Fraga. – Citação',
   'B':'“... o costume ganhou prestígio em Portugal, sobretudo na Universidade de Coimbra, e de lá, como tudo o mais que não presta, veio para o Brasil.” – Sarcasmo',
   'C':'“Passados tantos anos, esquecidos os fantasmas do Quarto Exército, em alguns lugares do Brasil, a instituição do trote continua fazendo suas vítimas.” – Eufemismo',
   'D':'“Subjugado como um judeu num campo de concentração, ou como o próprio Cristo, me empurraram, espancaram, e fizeram de minha perplexidade motivo de riso e vaias.” – Símile'}),
  imagens=[],fontes=[],apos_alternativas='',gabarito='C',anulada=False,recortes=[])
Q3=base(3,tpl); poe(Q3,id='P6240-Q003',numero=3,paginas=[3],enunciado='O texto NÃO se caracteriza por conter:',
  alternativas=alts({'A':'Valorização da metalinguagem como expediente de digressão literária.','B':'Abordagem de diferentes períodos históricos no tratamento de um tema.',
   'C':'Utilização da prática da intertextualidade como reforço de argumentação.','D':'Narração de fatos vivenciados pelo autor, corroborando a gravidade do assunto.'}),
  imagens=[],fontes=[],apos_alternativas='',gabarito='A',anulada=False,recortes=[])
Q4=base(4,tpl); poe(Q4,id='P6240-Q004',numero=4,paginas=[3],
  enunciado='Releia a seguinte passagem:\n\n*“Eu era um estudante vindo do interior do Ceará, que frequentara apenas quatro meses de cursinho, pobre, tímido e feio. Com todos esses predicados desfavoráveis, eu abocanhara uma boa classificação no vestibular das duas faculdades públicas.”*\n\nO início do segundo período desse excerto poderia ser substituído, sem prejuízo de sentido, por:',
  alternativas=alts({'A':'“Além desses predicados desfavoráveis...”','B':'“Em função desses predicados desfavoráveis...”','C':'“Não obstante esses predicados desfavoráveis...”','D':'“Como consequência desses predicados desfavoráveis...”'}),
  imagens=[],fontes=[],apos_alternativas='',gabarito='C',anulada=False,recortes=[])
for q in (Q1,Q2,Q3,Q4): out[(q['numero'],None)]=q

def altx(q,L,txt):
    for a in q['alternativas']:
        if a['letra']==L: a['texto']=txt
def enun(q,t): q['enunciado']=t
def clr(q): q['alertas']=[]

# Q14 e Q15: versos com quebra de linha (como no PDF)
q=out[(14,None)]
for L,t in {'A':'“Terra de tantas lagoas!  \nTerra de tantas colinas!  \nNo fundo de águas podres,  \no turvo reino das febres...”',
 'B':'“Anjos e santos nascendo  \nem mãos de gangrena e lepra.  \nFinas músicas broslando  \nas alfaias das capelas.”',
 'C':'“Pelos cantos das alcovas,  \nhisterias de donzelas.  \nLamparinas, oratórios,  \nbálsamos, pílulas, rezas.”',
 'D':'“Os rumores familiares  \nque a lenta vida atravessam:  \nelefantíase; partos;  \nsarna; torceduras; quedas;  \nsezões; picadas de cobras;  \nsarampos e erisipelas...”'}.items(): altx(q,L,t)
q=out[(15,None)]
for L,t in {'A':'“Não há Conde, não há forca,  \nnão há coroa real  \nmais seguros que estas casas,  \nque estas pedras do arraial,  \ndeste Arraial do Ouro Podre  \nque foi de Mestre Pascoal.”',
 'B':'“(Nossa Senhora da Ajuda,  \nentre os meninos estão  \nrezando aqui na capela,  \num vai ser levado à forca,  \ncom baraço e com pregão!)”',
 'C':'“(E tudo é tão diferente  \ndo que em saudade imaginas!  \nOnde estão os teus amigos?  \nQuem te ampara, quem te salva?  \nmesmo em Minas, mesmo em Minas?)”',
 'D':'“Eles eram muitos cavalos:  \ne alguns foram postos à venda,  \noutros ficaram em seus pastos,  \ne houve uns que, depois da sentença,  \nlevaram o Alferes cortado  \nem braços, pernas e cabeça.  \nE partiram com sua carga  \nna mais dolorosa inocência.”'}.items(): altx(q,L,t)

# Q16: tabela como texto
q=out[(16,None)]
enun(q,'Observe algumas características das substâncias CO<sub>2</sub>(g), SiO<sub>2</sub>(s) e CS<sub>2</sub>(ℓ), não respectivamente:\n\n'
 '| | Temperatura de fusão (<sup>o</sup>C) | Temperatura de ebulição (<sup>o</sup>C) |\n|---|---|---|\n| **I** | -78,5 | Sublima |\n| **II** | -110 | 46,3 |\n| **III** | 1710 | 2230 |\n\n'
 'Analisando a tabela e identificando **I, II** e **III**, assinale a afirmativa FALSA.')
q['imagens']=[]; clr(q)
# Q18: lista I-X completa (parte tinha virado texto-base da Q19)
q=out[(18,None)]
ini=q['enunciado'].split('I- Acidum')[0].rstrip()
enun(q,ini+'\n\nI- Acidum nítricum.  \nII- Belladonna.  \nIII- Graphites.  \nIV- Mercurius solubilis.  \nV- Arnica montana.  \nVI- Natrum muriaticum.  \nVII- Cofeea cruda.  \nVIII- Streptococcus.  \nIX- Sulphur.  \nX- Argentum metallicum.\n\nSão de origem mineral, apenas:')
assert 'Analise a nomenclatura dos seguintes medicamentos homeopáticos:' in ini; clr(q)
# Q19: tabela
q=out[(19,None)]
e=q['enunciado']; k=e.index('Considere a situação')
enun(q,'Utilize os dados da tabela abaixo para responder esta questão.\n\n| Substância | ∆H<sup>o</sup> formação (kJ.mol<sup>-1</sup>) |\n|---|---|\n| C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>(s) | - 1.280 |\n| CO<sub>2</sub>(g) | - 394 |\n| H<sub>2</sub>O(l) | -286 |\n\n'+e[k:]); clr(q)
# Q23: expoente do Kw
q=out[(23,None)]; e=q['enunciado']
e=e.replace('na<sub>-14</sub>temperatura','na temperatura').replace('(Kw) é de 2,4 x 10 e que','(Kw) é de 2,4 x 10<sup>-14</sup> e que'); assert '10<sup>-14</sup>' in e; enun(q,e)
# Q24: figura completa (I, II, III) recortada da página 13
q=out[(24,None)]; e=q['enunciado']
enun(q,e[:e.index('Utilize essas informações')]+'Utilize essas informações, seus conhecimentos e as estruturas abaixo para responder esta questão.\n\n{{img:1}}\n\nAssinale a afirmativa FALSA.')
q['imagens']=[{'id':1,'arquivo':'img/Q024_fig.png','pagina':13,'bbox':[74.9,149.8,504.9,314.9]}]; clr(q)
# Q25: parágrafo partido no meio da frase
q=out[(25,None)]; enun(q,q['enunciado'].replace('inicialmente como\n\nsedativo','inicialmente como sedativo'))
# Q35: idem
q=out[(35,None)]; enun(q,q['enunciado'].replace('encontrar pererecas com\n\nsecreções','encontrar pererecas com secreções'))
# Q36: figura única com os rótulos 1-4
q=out[(36,None)]
enun(q,'Observe os esquemas apresentados abaixo sobre o Sistema de Comunicação de Células Vizinhas, através das JUNÇÕES COMUNICANTES.\n\n{{img:1}}\n\nAssinale a opção que contém uma informação INCORRETA.')
q['imagens']=[{'id':1,'arquivo':'img/Q036_fig.png','pagina':18,'bbox':[46.1,89.8,560.1,657.8]}]; clr(q)
# Q44: frase da escala de frequências
q=out[(44,None)]; e=q['enunciado']
assert 'Três estudantes' in e; enun(q,e.replace('{{img:1}}\n\nTrês estudantes','{{img:1}}\n\nA escala de frequências abaixo mostra alguns sons relativos ao nosso cotidiano.\n\nTrês estudantes'))
# Q46-Q50: fórmulas
q=out[(46,None)]
enun(q,'Uma pessoa tomou 60mg de certa medicação. A bula do remédio informava que sua meia-vida era de 6 horas. Como o paciente não sabia o significado de meia-vida procurou em um dicionário e encontrou a seguinte definição:\n\n'
 'Meia-vida: tempo necessário para que uma grandeza (física, biológica) atinja metade de seu valor inicial.\n\n'
 'Daí, ele conseguiu deduzir que a massa em cada instante *t* é dada por \\(m(t) = 60 \\times 2^{-\\frac{t}{6}}\\), com \\(t \\geq 0\\) dado em horas.\n\n'
 'Após 12 horas de ingestão do remédio, a quantidade do remédio ainda presente no organismo, em mg, é')
q=out[(47,None)]; altx(q,'A','\\(4\\sqrt{3}\\)'); altx(q,'C','\\(2\\sqrt{3}\\)'); clr(q)
q=out[(48,None)]; altx(q,'A','\\(-\\frac{1}{2}\\)'); altx(q,'B','\\(-\\frac{1}{4}\\)')
q=out[(50,None)]; e=q['enunciado']; a=e.index('Primeira regra'); b=e.index('Nas fórmulas acima')
enun(q,e[:a]+'Primeira regra: \\(\\frac{A \\times I}{12 + I}\\); segunda regra: \\(\\frac{A \\times I}{180}\\)\n\n'+e[b:])

# ---------------------------------------------------------------- Inglês (51-55) e Espanhol (51-55)
ENG=[out.pop((n,None)) for n in range(51,56)]
for q in ENG:
    n=q['numero']; q.update(id=f'P6240-Q{n:03d}-ING',idioma='inglês',textos_base_ids=['P6240-T9'],texto_base_id='P6240-T9',gabarito={51:'D',52:'A',53:'D',54:'C',55:'B'}[n],anulada=False,paginas=[28])
    clr(q); out[(n,'inglês')]=q
ESP={51:('El anuncio nos reporta sobre',{'A':'Cachorros dejados en la calle.','B':'Perros tirados por los recintos.','C':'Canes arrojados por los muros.','D':'Perros lanzados por las ventanas.'},'C'),
 52:('Del texto se puede concluir que',{'A':'La Protectora es de Galicia.','B':'Los cachorros no sean perrros.','C':'Gallega es el apodo de Elisabeth.','D':'El hecho viral solo se denunció tres días después.'},'A'),
 53:('Los infinitivos de los verbos hizo, hace y convirtiendo son respectivamente',{'A':'haber, hacer y convirtir.','B':'haber, haber y convirtir.','C':'hacer, haber y convertir.','D':'hacer, hacer y convertir.'},'D'),
 54:('Los numerales que figuran en el texto se escriben por extenso correctamente solo en :',{'A':'ciento diez mil, veinte, ciento setenta.','B':'ciento diez mil, veinti, ciento seteinta.','C':'ciento y diez mil, veinti, ciento y setenta.','D':'ciento y diez mil, viente, ciento y seteinta.'},'A'),
 55:('está <u>**muy**</u> por encima (línea 10) Teniendo en cuenta el adverbio subliñado marca la opción CORRECTA',{'A':'Está muy mejor así.','B':'No por muy o por menos.','C':'Estuvimos por muy tiempo.','D':'Lo han hecho no muy bien.'},'D')}
for n,(e,al,g) in ESP.items():
    q=copy.deepcopy(out[(n,'inglês')]); q.update(id=f'P6240-Q{n:03d}-ESP',idioma='espanhol',textos_base_ids=['P6240-T11'],texto_base_id='P6240-T11',enunciado=e,alternativas=alts(al),gabarito=g,
       anulada=False,paginas=[29],imagens=[],fontes=[],apos_alternativas='',recortes=[],status_revisao='transcrita à mão (lida no PDF)',alertas=[]); out[(n,'espanhol')]=q

# ---------------------------------------------------------------- textos-base de cada questão
for (n,idi),q in out.items():
    ids=[TBID[q['id']]] if q['id'] in TBID else []
    q['textos_base_ids']=ids; q['texto_base_id']=ids[0] if ids else None
    if n in GAB: q['gabarito']=GAB[n]
QS=[out[k] for k in sorted(out,key=lambda k:(k[0],k[1] or ''))]
assert [q['numero'] for q in QS]==list(range(1,51))+[n for n in range(51,56) for _ in (0,1)],[q['numero'] for q in QS]
json.dump(QS,open(f'{D}/questoes.json','w'),ensure_ascii=False,indent=1)
json.dump(TB,open(f'{D}/textos_base.json','w'),ensure_ascii=False,indent=1)
print(len(QS),'questões;',len(TB),'textos-base')

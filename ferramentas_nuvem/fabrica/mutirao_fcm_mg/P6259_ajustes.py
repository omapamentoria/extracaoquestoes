# FCM-MG Medicina 2022 2º sem. (P6259). Ajustes na extração, lendo as páginas do PDF. Idempotente (rodar antes do roda_lote.py; não usar --reextrai).
# 1) o extrator tratou a capa (instruções) como questões 1-7 e colou as questões 1-8 reais na Q008: refeitas (Q1-Q8 + textos-base)
# 2) Q3 sem gabarito na extração: o oficial (P6258, GABARITO PRELIMINAR) traz "3. D"
# 3) transcrições (Q11, Q13-Q15 com versos), fontes/URLs, ℓ, frações, alternativas desenhadas (Q33, Q47), figura da Q28, texto-base de Inglês (Q51-55)
import json,re,os,copy,subprocess
R='/home/user/extracaoquestoes'; PID='P6259'
D=f'{R}/_banco/questoes/FCM-MG/2022/{PID}/'
PDF=f"{R}/DRIVE NOVO/Privadas/FCM-MG/2022/Vestibular de Inverno/FCMMG 2022-2 aplicada em 05-06-22.pdf"
qs=json.load(open(D+'questoes.json')); tbs=json.load(open(D+'textos_base.json'))
if any(q['numero']==8 and q.get('_fcm_refeito') for q in qs):
    print('já aplicado'); raise SystemExit
por={q['numero']:q for q in qs}; tb={t['id']:t for t in tbs}
def junta(t):
    ps=(t or '').split('\n\n'); out=[]
    for p in ps:
        if out and len(out[-1].split('\n')[-1])>=60 and not re.search(r'[.:;!?”")»…\]>}]$',out[-1].rstrip()) and re.match(r'[a-zà-ú(]',p) and not out[-1].rstrip().endswith('  '):
            out[-1]=out[-1].rstrip()+' '+p
        else: out.append(p)
    return '\n\n'.join(out)
def recorta(nome,pg,x,y,w,h,dpi):
    os.system(f'pdftoppm -f {pg} -l {pg} -r {dpi} -x {x} -y {y} -W {w} -H {h} -png -singlefile "{PDF}" "{D}img/{nome}"')
    return f'img/{nome}.png'

# ---------- 1) questões 1-8
cab=por[8]['enunciado']; t3=tb['P6259-T3']['texto']; t2=tb['P6259-T2']['texto']
coracao=cab.split('leia o texto:\n\n',1)[1].split('\n\n{{fonte:1}}')[0]
fonte_cor=por[8]['fontes'][0]
sep=t3.split('\n\n{{fonte:1}}')[0].replace('relação de fachada,\n\nmentirosa','relação de fachada, mentirosa')
fonte_sep=tb['P6259-T3']['fontes'][0]
resto=t3.split('{{fonte:1}}\n\n',1)[1]
blocos=re.split(r'\n\n0(\d)\. ',  '\n\n'+resto.strip())
def parse(txt):
    m=re.split(r'\n\n([A-D])\) ',txt.strip()); stem=junta(m[0].strip()); alts=[(m[i],junta(m[i+1].strip())) for i in range(1,len(m),2)]
    return stem,alts
sepq={}
for i in range(1,len(blocos),2): sepq[int(blocos[i])]=parse(blocos[i+1])
# Q1: alternativas já certas na Q008
q1_stem='Ao abordar o coração como tema, o cronista elabora um texto com o intento de, fundamentalmente:'
q1_alts=[(a['letra'],a['texto']) for a in por[8]['alternativas']]
# Q2/Q3: do texto solto (T1 em textos_nao_ligados)
nl=json.load(open(D+'textos_nao_ligados.json')); t1=[x for x in nl if x['id']=='P6259-T1'][0]['texto']
b2,b3=re.split(r'\n\n03\. ',t1.split('02. ',1)[1])
s2,a2=parse(b2); s3,a3=parse(b3.replace('  \n','\n\n'))
anedota=('**Órgão**\n\nOs amigos se encontram e um deles diz:\n\n— Você está com uma cara horrível. Está doente?\n\n— Estou. Estive no médico, e ele diagnosticou deslocamento de órgãos.\n\n'
         '— Deslocamento de órgãos? Nunca ouvi falar. O que é isso?\n\n— Meu fígado foi pro saco.\n\n{{fonte:1}}')
s4,a4=parse(t2.split('04. ',1)[1])
molde=copy.deepcopy(por[9])
def novo(n,stem,alts,pgs,tbid,gab):
    q=copy.deepcopy(molde); q.update(id=f'{PID}-Q{n:03d}',numero=n,enunciado=stem,alternativas=[{'letra':l,'texto':t} for l,t in alts],apos_alternativas='',
        fontes=[],imagens=[],gabarito=gab,anulada=False,paginas=pgs,alertas=[],itens=[],texto_base_id=tbid,textos_base_ids=[tbid],recortes=[],status_revisao='transcrita à mão',formato='objetiva',_fcm_refeito=True)
    q.pop('caixas',None); return q
gabs={1:'D',2:'B',3:'D',4:'C',5:'C',6:'B',7:'D',8:'B'}
for n in (1,2,3,4,5,6,7,8): assert por[n]['gabarito']==gabs[n] or n==3,(n,por[n]['gabarito'])
TC=f'{PID}-T14'
novos={1:novo(1,q1_stem,q1_alts,[4],TC,'D'),2:novo(2,s2,a2,[4],TC,'B'),3:novo(3,s3,a3,[4],TC,'D'),
       4:novo(4,s4,a4,[5],f'{PID}-T2','C')}
for n in (5,6,7,8): novos[n]=novo(n,sepq[n][0],sepq[n][1],[7],f'{PID}-T3',gabs[n])
qs=[novos[q['numero']] if q['numero'] in novos else q for q in qs]; por={q['numero']:q for q in qs}
tbs=[t for t in tbs if t['id'] not in ('P6259-T2','P6259-T3')]
tbs.append({'id':TC,'texto':'Para responder às questões de **01** a **03**, leia o texto:\n\n'+coracao+'\n\n{{fonte:1}}','fontes':[fonte_cor],'imagens':[],'alertas':[],'paginas':[3],'faixa_questoes':[1,3],'questoes':[f'{PID}-Q00{i}' for i in (1,2,3)],'recortes':[]})
tbs.append({'id':f'{PID}-T2','texto':'Para responder à questão **04**, leia a anedota a seguir.\n\n'+anedota,'fontes':['(Bolinha Murcha. Jornal Super Notícia. Belo Horizonte, 31 de Janeiro de 2022. Seção Variedades, p. 20)'],'imagens':[],'alertas':[],'paginas':[5],'faixa_questoes':[4,4],'questoes':[f'{PID}-Q004'],'recortes':[]})
tbs.append({'id':f'{PID}-T3','texto':sep+'\n\n{{fonte:1}}','fontes':[fonte_sep],'imagens':[],'alertas':[],'paginas':[6],'faixa_questoes':[5,8],'questoes':[f'{PID}-Q00{i}' for i in (5,6,7,8)],'recortes':[]})
tb={t['id']:t for t in tbs}
# a coração Q1-3 e a Separação não têm figura; o T3 antigo trazia as questões coladas (agora separadas)

# ---------- Q9-Q10: poema e cartum já são figura (conferido); Q11-15: textos-base de cabeçalho
# T6 (cabeçalho das obras literárias) vale para Q11-15; T7 (nota "símile") era da Q14; T8-T11 eram só títulos de seção
tb['P6259-T6']['questoes']=[f'{PID}-Q0{i}' for i in range(11,16)]; tb['P6259-T6']['faixa_questoes']=[11,15]
for i in range(12,16):
    por[i]['texto_base_id']='P6259-T6'; por[i]['textos_base_ids']=['P6259-T6']
for tid in ('P6259-T7','P6259-T8','P6259-T9','P6259-T10','P6259-T11'):
    for q in qs:
        if tid in q['textos_base_ids']:
            q['textos_base_ids']=[x for x in q['textos_base_ids'] if x!=tid]; q['texto_base_id']=q['textos_base_ids'][0] if q['textos_base_ids'] else None
tbs=[t for t in tbs if t['id'] not in ('P6259-T7','P6259-T8','P6259-T9','P6259-T10','P6259-T11')]

def img_fora(q,ids_txt=True):
    q['imagens']=[]
# Q11: o trecho (caixa) tem texto no PDF: transcrito no lugar da imagem
q=por[11]; q['imagens']=[]
q['enunciado']=('Leia o trecho de **Terras do sem fim**:\n\n'
 '“— Essa febre se não se atalha logo, não adianta. Ele não passa de hoje… E o senhor deve vir comigo e tomar um banho, lavar as mãos com álcool. Essa febre não brinca para pegar…\n\n'
 'Mas Horácio rira e se demorara na casa de Sílvio até a hora do jantar, prometendo voltar depois. E só antes de sentar na mesa é que lavou as mãos, rindo dos receios do Dr.Jessé, dizendo que a febre o respeitava. [...] Dr.Jessé se demorou em explicações científicas, aquela febre desconhecida era uma das suas preocupações. Matava em poucos dias, não havia remédio para ela. Mas nada alterava a alegria de Horácio nessa noite. Tão alegre estava que voltou à casa de Sílvio para ajudar ao doente. E foi ele quem veio correndo chamar o Dr. Jessé na hora em que o homem entrou em agonia.”\n\n'
 '(AMADO, Jorge. **Terras do sem fim**. 42ª edição. Rio de Janeiro: Record, 1980, p. 233-4.)\n\n'
 'Com base no enredo do romance de Jorge Amado, essa febre teve como consequência o contágio de (do):')
q['alertas']=[a for a in q['alertas'] if 'imagem' not in a]
# Q13-Q15: trechos (caixas) transcritos, versos com a quebra de linha original
def cita(alt): return alt[alt.index('(CAMPOS'):]
def verso(alt,v): return '“'+'  \n'.join(v)+'”\n\n'+cita(alt)
q=por[13]; q['imagens']=[]
q['enunciado']=('Leia a seguir o trecho retirado do romance de Jorge Amado.\n\n“Os cegos cantam, são histórias de espantar:  \n‘Eu vou contar uma história,  \nUma história de espantar.’”\n\n'
  '(AMADO, Jorge. **Terras do sem fim**. 42ª edição. Rio de Janeiro: Record, 1980, p. 211.)\n\n'
  'Assinale a alternativa em que os versos em redondilha maior, de Paulo Mendes Campos, aproximam-se do gênero dos “romances populares” a que se refere o autor baiano.')
V13={'A':['Repito a verdade estranha,','A visão crua, desnuda.','Deu-se nas terras de Espanha:','Um cordeiro branco, branco,','Devorado num barranco','Por negros porcos de Franco.','Quem me contou foi Neruda.'],
     'B':['A besta era serena e atendia','Pelo suave nome de Suzana.','Em nossa mão à tarde ela comia','O sal e a palha da ternura humana.','O cavalo Joaquim era vermelho','Com duas rosas brancas no abdômen;','À noite o vi comer um girassol;'],
     'C':['Meu ser evaporei na lida insana','que no meu tempo foi Copacabana','eu vi a Gioconda em Paris:','mamona lisa nunca vi.'],
     'D':['A própria luz a caminhar cicia','Nos trilhos azulados da manhã.','A espaços, o silêncio coagula','O soturno alarido da ressaca.','O bêbado caminha em direção','De um luzir qualquer no lusco-fusco,','Onde grita a luz fulva dos açougues.']}
for a in q['alternativas']: a['texto']=verso(a['texto'],V13[a['letra']])
q=por[14]; q['imagens']=[]
q['enunciado']=('No poema “Pesquisa”, de Paulo Mendes Campos, há este trecho, com destaque para a palavra “sangue”.\n\n“O tempo goteja  \nComo o sangue.”\n\n'
  '(CAMPOS, Paulo Mendes. Trecho de “Pesquisa”, in **Melhores poemas**. São Paulo: Global, 2000, p. 52.)\n\n'
  'Assinale a passagem de **Terras do sem fim** em que o termo “sangue” aparece na construção de um símile¹.')
q['apos_alternativas']='¹ Define-se “símile” como “similar, característica do que é semelhante”.\n\nSÍMILE. *In*: Dício, Dicionário Online de Português. Porto, 2020. Disponível em: https://www.dicio.com.br/simile/. Acesso em 24/05/2022.'
q=por[15]; q['imagens']=[]
q['enunciado']=('Nos poemas de Paulo Mendes Campos, há constantes referências ao alcoolismo, como se vê neste trecho do poema “Os lados”:\n\n“Há um lado em mim que está sempre no bar,  \nBebendo sem parar.”\n\n'
  '(CAMPOS, Paulo Mendes. Trecho de “Os lados”, in **Melhores poemas**. São Paulo: Global, 2000, p. 32.)\n\nAssinale a alternativa em que esse tema se expressa de forma metafórica.')
c15={a['letra']:a['texto'] for a in q['alternativas']}
V15={'A':('“Abre o centeio sua espiga, sangue dourado nos meus fusos de cristal  \nIrriga a linfa os arquipélagos do corpo interrompido em seu fluir.  \nAi âncoras de minha vida, quem vos soergueu dos mares de meu mal?  \nNo girassol cinzento de meu fígado (meu vesperal amigo como um cão)  \nÉ a estação do outono; cedo vem os granizos do inverno furiosos  \nCom suas campânulas de oxigênio para aprender a rã do coração.”','(CAMPOS, Paulo Mendes. Trecho de “Long John”, in **Melhores poemas**. São Paulo: Global, 2000, p. 108.)'),
     'B':('O ruído da água na caixa o concentra, porque a vida  \nNão se vê de um lance, apenas se adivinha dentro das paredes,  \nE se articula e se desfaz sob tantas indiretas alusões.  \n[…]  \nComo está longe e tão perto o momento à beira do lago,  \n[…]  \nDivergentes são seus caminhos de ida e de volta.”','(CAMPOS, Paulo Mendes. Trecho de “Retrato do artista aos 7 anos”, in **Melhores poemas**. São Paulo: Global, 2000, p. 109; 111.)'),
     'C':('“Há gente que não duvida  \nquando quer ir ao cinema;  \nduvido de minha dúvida  \nno meu bar em Ipanema.  \nOutros, felizes, não bebem,  \nnão fumam; eu bebo, fumo,  \nfaço, finjo, forço, fungo,  \nfuço na noite sem rumo.”','(CAMPOS, Paulo Mendes. Trecho de “Balada do homem de fora”, in **Melhores poemas**. São Paulo: Global, 2000, p. 120 - 122.)'),
     'D':('“O bêbado ficou mais bêbado  \nFoi de tanto tropeçar,  \nSeu rosto ficou mais pálido,  \nMais estranho o seu olhar.”','(CAMPOS, Paulo Mendes. Trecho de “A festa”, in **Melhores poemas**. São Paulo: Global, 2015, p. 108.)')}
for a in q['alternativas']: v,c=V15[a['letra']]; a['texto']=v+'\n\n'+c
for n in (11,13,14,15): por[n]['alertas']=[a for a in por[n]['alertas'] if 'imagem' not in a]; por[n]['status_revisao']='transcrita à mão'

# ---------- Biologia: URLs partidas ao meio, ordem da Q24
def sub(n,a,b,campo=None):
    q=por[n]; k=0
    for c in ('enunciado','apos_alternativas'):
        if a in q[c]: q[c]=q[c].replace(a,b); k+=1
    for al in q['alternativas']:
        if a in al['texto']: al['texto']=al['texto'].replace(a,b); k+=1
    for i,f in enumerate(q['fontes']):
        if a in f: q['fontes'][i]=f.replace(a,b); k+=1
    assert k==1,(n,a,k)
sub(16,'copam-aprova-licenca\n\nambiental','copam-aprova-licenca-ambiental')
sub(18,'131934 2/limpeza','1319342/limpeza') if '131934 2/limpeza' in por[18]['enunciado'] else sub(18,'131934\n\n2/limpeza','1319342/limpeza')
q=por[24]
q['enunciado']='Leia o texto abaixo e observe a figura:\n\n{{img:1}}\n\nDisponível em: Revista Científica da Faculdade de Educação e Meio Ambiente: Revista da Faculdade de Educação e Meio Ambiente - FAEMA, Ariquemes, v. 10, n. 1, p. 108-116, jan.-jun. 2019. ADAPTADO.\n\n*Curcuma longa* L.: 1. Aspecto geral; 2. Detalhe da inflorescência; 3. Sistema subterrâneo constituído por rizomas e raízes adventícias; 4. Detalhe dos rizomas.\n\nDisponível em: Revista Eletrônica Thesis, São Paulo, ano XIV, n.28, p.117-129, 2º semestre, 2017. ISSN 1806-762X. Acesso em 30/04/2022.\n\nDe acordo com a temática abordada sobre a *Curcuma longa*, assinale a alternativa **CORRETA**.'
# ---------- Q28: figuras A-D recortadas juntas (legendas incluídas)
q=por[28]
img=recorta('Q028_fig',22,70,125,700,725,100)
q['imagens']=[{'id':1,'arquivo':img,'pagina':22,'bbox':[50,90,540,610]}]; q['fontes']=[]
q['enunciado']='Observe as figuras abaixo:\n\n{{img:1}}\n\nDe acordo com a análise das figuras, assinale a alternativa **CORRETA**.'
# ---------- Química
sub(32,'concentrar- -se','concentrar-se')
q=por[33]
img=recorta('Q033_quadro',26,150,1190,1000,400,150)
q['imagens']=[{'id':1,'arquivo':img,'pagina':26,'bbox':[72,571,552,763]}]
q['enunciado']='O quadro abaixo ilustra tipos de sólidos cristalinos e algumas de suas características.\n\n{{img:1}}\n\nAponte a alternativa que indica a linha de correlações **CORRETAS** do quadro apresentado.'
L33={'A':'Covalente; átomos ligados por ligações covalentes; ligações covalentes; diamante, grafita, SiC.','B':'Iônico; íons positivos e negativos; cátions e elétrons livres; NaCℓ, MgO, Fe<sub>2</sub>O<sub>3</sub>.',
     'C':'Metálico; cátions e moléculas; ligações metálicas; Fe, Cu, Zn.','D':'Molecular; átomos e moléculas; dipolos, ligações de hidrogênio; CH<sub>4</sub>, SiO<sub>2</sub>, C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>.'}
q['alternativas']=[{'letra':k,'texto':v} for k,v in L33.items()]
q['enunciado']=q['enunciado']
# ℓ perdido (Cℓ, HCℓO)
q=por[35]
q['alternativas'][0]['texto']=q['alternativas'][0]['texto'].replace('C**l**<sup>-</sup>','Cℓ<sup>-</sup>')
assert 'Cℓ' in q['alternativas'][0]['texto']
q=por[37]
q['alternativas'][2]['texto']=q['alternativas'][2]['texto'].replace('HC**l**O','HCℓO'); assert 'HCℓO' in q['alternativas'][2]['texto']
q['alternativas'][3]['texto']='Quando um ácido é forte, seu ânion terá grande tendência para retirar próton do íon hidrônio (H<sub>3</sub>O<sup>+</sup>).'
sub(37,'Bronsted- Lowry','Bronsted-Lowry')
# ---------- Física / Matemática
q=por[41]; q['enunciado']=q['enunciado'].replace('As distâncias d valem 1 m.\n\n{{img:1}}','As distâncias d valem 1 m.\n\nSabe-se que sen 45° = cos 45° = √2/2.\n\n{{img:1}}'); assert '√2/2' in q['enunciado']
q=por[43]
q['imagens']=q['imagens'][:1]
q['enunciado']=('Quando observamos uma haste vertical por meio de uma lâmina de vidro, tem-se a impressão que a haste partiu e a vemos deslocada de sua posição, como na figura da esquerda. Para explicar esse fato, observa-se a lâmina de faces paralelas imersas no ar, vista de cima, como na figura da direita.\n\n{{img:1}}\n\n'
 'Um raio de luz sai da haste e penetra na lâmina transparente de largura (L) de 1 cm sob um ângulo de 60º, como representado na figura. Ao deixar a face paralela, o raio é desviado de uma distância (d) em relação a direção do raio incidente inicial.\n\n'
 'Sabe-se que sen 60° = √3/2 e que sen 30° = 1/2.\n\nConsiderando o índice de refração do ar igual a 1 e o da lâmina transparente igual a √3, o valor de d será igual a:')
q['alternativas']=[{'letra':l,'texto':t} for l,t in zip('ABCD',['√3/3 cm.','√3/2 cm.','1/2 cm.','1/3 cm.'])]
q['alertas']=[a for a in q['alertas'] if 'imagem' not in a]
q=por[47]
q['enunciado']=q['enunciado'].rstrip()
q['alternativas']=[{'letra':'A','texto':'{{img:2}}'},{'letra':'B','texto':'{{img:4}}'},{'letra':'C','texto':'{{img:3}}'},{'letra':'D','texto':'{{img:5}}'}]
q['alertas']=[a for a in q['alertas'] if 'alternativas' not in a]
sub(49,'Considerando- -se','Considerando-se')
# ---------- Inglês: texto-base ligado às Q51-55, legenda e frase final recompostas
t=tb['P6259-T12']
x=t['texto']
for a,b in [('**INGLÊS** - QUESTÕES DE 51 A 55\n\n',''),('bugs in\n\nFloripa. Centers','bugs in Floripa. Centers'),('genetically-\n\nmodified','genetically-modified')]:
    x=x.replace(a,b)
assert 'in Floripa. Centers' in x and 'in the two states.' in x
t['texto']=x; t['questoes']=[f'{PID}-Q0{i}' for i in range(51,56)]; t['faixa_questoes']=[51,55]
for i in range(52,56): por[i]['texto_base_id']='P6259-T12'; por[i]['textos_base_ids']=['P6259-T12']

# ---------- junta linhas partidas no meio da frase (primeira linha do enunciado etc.) nas questões não refeitas
for q in qs:
    if q.get('_fcm_refeito') or q['numero'] in (11,13,14,15,24,28,33,43): continue
    q['enunciado']=junta(q['enunciado']); q['apos_alternativas']=junta(q['apos_alternativas'])
    for a in q['alternativas']: a['texto']=junta(a['texto'])
por[5]['enunciado']=por[5]['enunciado'].replace('no\n\nBrasil','no Brasil')
por[31]['enunciado']=por[31]['enunciado'].replace('no tubo I,\n\n10,0','no tubo I, 10,0')
por[8]['alternativas'][2]['texto']=por[8]['alternativas'][2]['texto'].replace('**as fundações.”**','**as fundações**.”')
por[48]['alertas']=[]   # equação conferida na página (texto já correto)
por[8]['_fcm_refeito']=True
for q in qs:
    if q['numero']<=8 and q['id'].startswith(PID): q['_fcm_refeito']=True
json.dump(qs,open(D+'questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'textos_base.json','w'),ensure_ascii=False,indent=1)
print('P6259 ajustado')

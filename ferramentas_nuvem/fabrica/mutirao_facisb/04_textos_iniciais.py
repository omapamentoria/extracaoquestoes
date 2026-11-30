# Textos-base que o extrator perdeu (ficam no alto da página, antes da 1ª questão, ou são tira/charge/gráfico em vetor).
# Lidos direto do PDF (texto selecionável, por coluna; figuras recortadas por bbox da página). Idempotente (marca "m04" no texto-base).
# Rodar depois do 00 e do 01. Cada caso: prova, página, ligar às questões lo..hi.
import json,glob,os,re,subprocess,sys,copy
R='/home/user/extracaoquestoes'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _extrai_coluna import extrai
sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
def pdf(pid): return f"{R}/{CAT[pid]['caminho']}"
def carrega(pid):
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/FACISB/*/{pid}/questoes.json')[0])
    return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def recorta(pid,D,pg,bb,nome):
    x0,y0,x1,y1=[v*150/72 for v in bb]; os.makedirs(D+'/img',exist_ok=True)
    subprocess.run(['pdftoppm','-f',str(pg),'-l',str(pg),'-r','150','-x',str(int(x0)),'-y',str(int(y0)),'-W',str(int(x1-x0)),'-H',str(int(y1-y0)),'-png','-singlefile',pdf(pid),f'{D}/img/{nome}'],check=True)
    return {'id':0,'arquivo':f'img/{nome}.png','pagina':pg,'bbox':list(bb)}
def liga(qs,tbs,pid,tb,lo,hi):
    por={q['numero']:q for q in qs}; n=max([int(x['id'].split('-T')[1]) for x in tbs]+[0])+1; tb['id']=f'{pid}-T{n}'
    tb.update(alertas=[],faixa_questoes=[lo,hi],questoes=[por[k]['id'] for k in range(lo,hi+1) if k in por],recortes=[],m04=True)
    tbs.append(tb)
    for k in range(lo,hi+1):
        if k in por: por[k]['textos_base_ids']=(por[k].get('textos_base_ids') or [])+[tb['id']]; por[k]['texto_base_id']=por[k].get('texto_base_id') or tb['id']
def reset():   # refaz tudo do zero: tira os textos-base m04 e as ligações
    for D in glob.glob(f'{R}/_banco/questoes/FACISB/*/P*'):
        tbs=json.load(open(D+'/textos_base.json')); ids={t['id'] for t in tbs if t.get('m04')}
        if not ids: continue
        qs=json.load(open(D+'/questoes.json'))
        for q in qs: q['textos_base_ids']=[b for b in q.get('textos_base_ids') or [] if b not in ids]; q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
        json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump([t for t in tbs if not t.get('m04')],open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
reset()
def novo(pid,tag,header,lo,hi,pg=None,texto_bbox=None,modo='prosa',extra_par='',fonte=None,imgs=(),antes_fonte='',col_x0=None,subs=()):
    D,qs,tbs=carrega(pid)
    if any(t.get('m04') and t.get('tag')==tag for t in tbs): return
    partes=[header]
    if texto_bbox:
        corpo=extrai(pdf(pid),pg,texto_bbox,modo,col_x0).split('\n\n')
        if fonte and re.match(r'^\*?\(.*\)\*?$',corpo[-1].strip()): corpo=corpo[:-1]   # a fonte vem separada
        c='\n\n'.join(corpo)
        for a,b in subs: assert a in c,(pid,a); c=c.replace(a,b)
        partes.append(c)
    if extra_par: partes.append(extra_par)
    im=[]
    for k,(ipg,bb,nome) in enumerate(imgs,1):
        i=recorta(pid,D,ipg,bb,nome); i['id']=k; im.append(i); partes.append('{{img:%d}}'%k)
    if antes_fonte: partes.append(antes_fonte)
    if fonte: partes.append('{{fonte:1}}')
    tb={'texto':'\n\n'.join(partes),'fontes':[fonte] if fonte else [],'imagens':im,'paginas':[pg or (imgs[0][0] if imgs else 0)],'tag':tag}
    liga(qs,tbs,pid,tb,lo,hi); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
    print(pid,tag,'-> questões',lo,'a',hi)
# ---- 2014 (P6107): a tira, as duas crônicas e o texto das questões 09-10 ficam no alto das páginas e o extrator os perdeu;
#      as fontes ficaram coladas nas questões seguintes (Q2, Q5, Q8) e saem.
def limpa_fonte(pid,numero):
    D,qs,tbs=carrega(pid); q=[x for x in qs if x['numero']==numero][0]
    if q['fontes'] and q['enunciado'].startswith('{{fonte:1}}'):
        q['enunciado']=re.sub(r'^\{\{fonte:1\}\}\s*','',q['enunciado']); q['fontes']=[]; json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
for n in (2,5,8): limpa_fonte('P6107',n)
novo('P6107','t12','Leia a tira para responder às questões de números **01** e **02**.',1,2,imgs=[(3,(35,52,290,291),'TB04_P6107_tira')],fonte='(www.tiras-snoopy.blogspot.com.br)')
novo('P6107','t35','Leia o fragmento do texto *A última crônica*, de Fernando Sabino, para responder às questões de números **03** a **05**.',3,6,3,(34,692,291,800),modo='prosa',extra_par=extrai(pdf('P6107'),3,(305,28,561,606),'prosa',305),fonte='(*A companheira de viagem*, 1965.)')
novo('P6107','t68','Leia o trecho de *Os jornais*, de Rubem Braga, para responder às questões de números **06** a **08**.',6,8,4,(34,430,291,795),fonte='(*A borboleta amarela,* 1980. Adaptado.)')
novo('P6107','t910','Considere o trecho publicado no *Diário da Saúde*, em 22.07.2011, para responder às questões de números **09** e **10**.',9,10,5,(34,60,291,436),fonte='(Tom de Castella. www.diariodasaude.com.br. Adaptado.)')
# Q4 não achada pelo extrator (o cabeçalho "04" fica no alto da página 4): transcrita lendo a página; "Este" em negrito no texto
D,qs,tbs=carrega('P6107'); t5=[t for t in tbs if t.get('tag')=='t35'][0]
if 'Este** ouve' not in t5['texto']:
    t5['texto']=t5['texto'].replace('Este ouve, concentrado','**Este** ouve, concentrado'); assert '**Este**' in t5['texto']
    json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
if not any(q['numero']==4 for q in qs):
    q=copy.deepcopy([x for x in qs if x['numero']==3][0])
    q.update(id='P6107-Q004',numero=4,enunciado='O pronome *este*, em destaque no texto (4.º parágrafo), funciona como elemento de coesão textual e retoma, na frase, o termo',
        alternativas=[{'letra':l,'texto':t} for l,t in zip('ABCDE',['pai.','homem.','dinheiro.','bolso.','garçom.'])],apos_alternativas='',fontes=[],imagens=[],
        textos_base_ids=[t5['id']],texto_base_id=t5['id'],gabarito=None,anulada=False,alertas=['ajuste à mão: questão que o extrator não achou, transcrita lendo a página 4 do PDF'],status_revisao='transcrita à mão',recortes=[],paginas=[4])
    qs.append(q); qs.sort(key=lambda x:(x['numero'],x.get('idioma') or '')); t5['questoes']=sorted(set(t5['questoes']+['P6107-Q004']))
    for i,a in enumerate(qs):pass
    json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); print('P6107 Q4 inserida')
# ---- Provas 2015 (P6111), 2020 (P6127), 2023 (P6132), 2018 (P6121), 2017 (P6119)
def tira_fonte(pid,numero):   # tira a fonte colada na questão errada ({{fonte:1}} em qualquer ponto do enunciado)
    D,qs,tbs=carrega(pid); q=[x for x in qs if x['numero']==numero][0]
    if len(q['fontes'])==1 and '{{fonte:1}}' in q['enunciado']:
        q['enunciado']=re.sub(r'\n*\{\{fonte:1\}\}\n*',lambda m:'\n\n' if m.start()>0 and m.end()<len(q['enunciado']) else '',q['enunciado']).strip(); q['fontes']=[]
        json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
# P6111 (2015): fontes coladas: Q4 (poema 05-07), Q7 (texto 08-10), Q58 (texto 59-60)
for n in (4,7,58): tira_fonte('P6111',n)
novo('P6111','t14','Leia o texto de Renan Truffi para responder às questões de números **01** a **04**.',1,4,3,(34,55,291,517),fonte='(*Carta Capital*, 07.07.2014. Adaptado.)')
novo('P6111','t57','Leia o poema de Carlos Drummond de Andrade para responder às questões de números **05** a **07**.',5,7,4,(34,55,291,297),modo='verso',fonte='(*Reunião*, 1976.)')
novo('P6111','t810','Leia o texto de Antonio Candido para responder às questões de números **08** a **10**.',8,10,5,(34,55,291,591),fonte='(*Literatura e sociedade*, 2008. Adaptado.)')
novo('P6111','t5960','Leia o texto para responder às questões de números **59** e **60**.',59,60,20,(305,50,561,404),col_x0=305,fonte='(www.inovacaotecnologica.com.br. Adaptado.)',subs=[('norte- -americana','norte-americana')])
# P6127 (2020): Q1 tem a figura (cartum); a fonte do conto de Machado de Assis estava colada nela
tira_fonte('P6127',1)
novo('P6127','t29','Leia o trecho do conto “Marcha fúnebre”, de Machado de Assis, para responder às questões de **02** a **09**.',2,9,3,(34,430,291,805),extra_par=extrai(pdf('P6127'),3,(305,28,561,168),'prosa',305),fonte='(Machado de Assis. *Contos: uma antologia*, vol. 2, 1998.)')
# P6132 (2023): Q1 tem a figura (cartum); fontes do conto (Q1), do soneto (Q5) e do comentário crítico (Q8) coladas nas questões seguintes
for n in (1,5,8): tira_fonte('P6132',n)
novo('P6132','t25','Leia o conto “A opinião em palácio”, de Carlos Drummond de Andrade, para responder às questões de **02** a **05**.',2,5,3,(34,430,291,781),fonte='(Carlos Drummond de Andrade. *Contos plausíveis*, 2012.)')
novo('P6132','t68','Leia o soneto de Luís de Camões para responder às questões de **06** a **08**.',6,8,4,(34,315,291,545),modo='verso',
    fonte='(*20 Sonetos*, 2020. Adaptado.) <sup>1</sup> lasso e trabalhado: cansado e experiente. <sup>2</sup> em que: ainda que. <sup>3</sup> bonançoso: calmo. <sup>4</sup> Dá-me por preço ver-vos: obriga-me que a veja.',
    subs=[('trabalhado1','trabalhado<sup>1</sup>'),('que2','que<sup>2</sup>'),('bonançoso3','bonançoso<sup>3</sup>'),('ver-vos4','ver-vos<sup>4</sup>')])
novo('P6132','t910','Leia o comentário crítico de João Pacheco, para responder às questões **09** e **10**.',9,10,4,(305,410,561,562),col_x0=305,fonte='(João Pacheco. *A literatura brasileira*, vol. III, 1963. Adaptado.)')
# P6121 (2018): o cabeçalho do texto das questões 09-10 ficou em textos_nao_ligados.json; completa o cabeçalho do texto-base T5
D,qs,tbs=carrega('P6121'); t=[x for x in tbs if x['id']=='P6121-T5'][0]
if t['texto'].startswith('para responder'):
    t['texto']='Leia o trecho da entrevista de Carl Hart para a revista Época '+t['texto']; json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
if os.path.exists(D+'/textos_nao_ligados.json'):
    nl=[x for x in json.load(open(D+'/textos_nao_ligados.json')) if x['id']!='P6121-T4']
    json.dump(nl,open(D+'/textos_nao_ligados.json','w'),ensure_ascii=False,indent=1)
# P6119 (2017) e P6121 (2018): "Read the text ... questions 11 through 20" vale para as questões 11 a 20 (todas em inglês)
def amplia(pid,tid,lo,hi):
    D,qs,tbs=carrega(pid); t=[x for x in tbs if x['id']==tid][0]; por={q['numero']:q for q in qs}
    t['faixa_questoes']=[lo,hi]; t['questoes']=[por[k]['id'] for k in range(lo,hi+1)]
    for k in range(lo,hi+1):
        q=por[k]
        if tid not in (q.get('textos_base_ids') or []): q['textos_base_ids']=(q.get('textos_base_ids') or [])+[tid]
        q['texto_base_id']=q.get('texto_base_id') or tid
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
amplia('P6119','P6119-T5',11,20); amplia('P6121','P6121-T6',11,20)
# P6115 (2016): o poema de Camões (questões 01 e 02) fica no alto da página 3 e o extrator o perdeu
novo('P6115','poema','Leia o poema de Luís de Camões para responder às questões de números **01** e **02**.',1,2,3,(34,58,291,286),modo='verso',fonte='(*Sonetos de Camões*, 2007.)')

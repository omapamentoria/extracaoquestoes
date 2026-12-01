# UNIFIMES: textos-base que o extrator perdeu, cortou ou deixou colados em questoes vizinhas (apos_alternativas / ultima alternativa).
# 1) Cabecalhos cortados ("para responder às questões ..." sem o "Leia o trecho ... ,"): o inicio estava em textos_nao_ligados.json.
# 2) Textos-base novos (lidos do PDF com _extrai_coluna; cartum/tirinha/infografico = recorte da pagina a 150 dpi).
# 3) Limpeza das questoes de onde o texto saiu (fonte, apos_alternativas, cabecalho colado na alternativa E).
# 4) P7240-Q039: figura (onda senoidal sobre malha) vira imagem da questao.
# Rodar ANTES do roda_lote.py (sem --reextrai). Idempotente (tags "u01_...").
import json,glob,os,re,sys,subprocess
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/fabrica/mutirao_facisb']
from _extrai_coluna import extrai
import pdfplumber
def pdf(p): return f'/tmp/claude-0/u/{p}.pdf'
def carrega(p):
    D=glob.glob(f'{R}/_banco/questoes/UNIFIMES/*/{p}')[0]
    return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json')),json.load(open(D+'/textos_nao_ligados.json'))
def salva(D,qs,tbs,nl):
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
    json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
    json.dump(nl,open(D+'/textos_nao_ligados.json','w'),ensure_ascii=False,indent=1)
def Q(qs,n): return [x for x in qs if x['numero']==n][0]

def sup(t,pares):   # "Febo1" -> "Febo<sup>1</sup>" (marca de nota que o pdfplumber cola na palavra)
    for w,n in pares:
        assert w+str(n) in t,(w,n); t=t.replace(w+str(n),f'{w}<sup>{n}</sup>',1)
    return t
def versos(p,pg,bbox,tam,pares=()):   # poema: estrofes com os tamanhos dados (linhas), quebra de verso = 2 espacos + \n
    L=[l['text'].strip() for l in pdfplumber.open(pdf(p)).pages[pg-1].crop(bbox).extract_text_lines() if l['text'].strip()]
    assert sum(tam)==len(L),(p,pg,len(L),L)
    est=[];i=0
    for k in tam: est.append('  \n'.join(L[i:i+k])); i+=k
    return sup('\n\n'.join(est),pares)
def prosa(p,pg,bbox,pares=()): return sup(extrai(pdf(p),pg,bbox),pares)

def recorta(D,pg,bbox,arq,p):   # recorte da pagina a 150 dpi, png
    s=150/72; x0,y0,x1,y1=bbox
    base=D+'/'+arq[:-4]; os.makedirs(os.path.dirname(D+'/'+arq),exist_ok=True)
    subprocess.run(['pdftoppm','-r','150','-f',str(pg),'-l',str(pg),'-x',str(int(x0*s)),'-y',str(int(y0*s)),'-W',str(round((x1-x0)*s)),'-H',str(round((y1-y0)*s)),'-png','-singlefile',pdf(p),base],check=True)

def novo(p,tag,header,corpo,fontes,lo,hi,pg,img=None,nl_id=None):
    D,qs,tbs,nl=carrega(p)
    if any(t.get('tag')==tag for t in tbs): return
    por={q['numero']:q for q in qs}; n=max([int(x['id'].split('-T')[1]) for x in tbs]+[0])+1; tid=f'{p}-T{n}'
    partes=[header]
    imagens=[]
    if img:
        arq=f'img/T{n}_img1.png'; recorta(D,pg,img,arq,p)
        imagens=[{'id':1,'arquivo':arq,'pagina':pg,'bbox':[round(v,1) for v in img]}]; partes.append('{{img:1}}')
    if corpo: partes.append(corpo)
    for i in range(len(fontes)): partes.append('{{fonte:%d}}'%(i+1))
    tb={'id':tid,'texto':'\n\n'.join(partes),'fontes':fontes,'imagens':imagens,'alertas':[],'paginas':[pg],'faixa_questoes':[lo,hi],
        'questoes':[por[k]['id'] for k in range(lo,hi+1) if k in por],'recortes':[],'tag':tag}
    tbs.append(tb)
    for k in range(lo,hi+1):
        if k in por:
            por[k]['textos_base_ids']=(por[k].get('textos_base_ids') or [])+[tid]; por[k]['texto_base_id']=por[k].get('texto_base_id') or tid
    if nl_id: nl[:]=[x for x in nl if x['id']!=nl_id]
    salva(D,qs,tbs,nl); print(p,tid,tag,'-> questões',lo,'a',hi)

def prefixa(p,tid,inicio=None,nl_id=None):   # tb que comeca em "para responder ..." ganha o inicio do cabecalho
    D,qs,tbs,nl=carrega(p); t=[x for x in tbs if x['id']==tid][0]
    if not t['texto'].startswith('para responder'): return
    if inicio is None: inicio=[x for x in nl if x['id']==nl_id][0]['texto']
    t['texto']=inicio.strip()+' '+t['texto']
    if nl_id: nl[:]=[x for x in nl if x['id']!=nl_id]
    salva(D,qs,tbs,nl); print(p,tid,'cabeçalho completado')

def limpa(p,n,fonte_ids=(),apos=False,alt_cab=False):   # tira da questao o que pertence ao texto-base vizinho
    D,qs,tbs,nl=carrega(p); q=Q(qs,n); mudou=False
    for i in sorted(fonte_ids,reverse=True):   # numeros (1-based) das fontes a remover
        q['enunciado']=re.sub(r'\{\{fonte:%d\}\}\s*'%i,'',q['enunciado']).strip()
        if len(q['fontes'])>=i: del q['fontes'][i-1]; mudou=True
        # renumera {{fonte:k}} k>i
        q['enunciado']=re.sub(r'\{\{fonte:(\d+)\}\}',lambda m:'{{fonte:%d}}'%(int(m.group(1))-1) if int(m.group(1))>i else m.group(0),q['enunciado'])
    if apos and q['apos_alternativas']: q['apos_alternativas']=''; mudou=True
    if alt_cab:
        a=q['alternativas'][-1]; novo_=re.sub(r'\s*(Leia|Examine|Analise)\b.*$','',a['texto'],flags=re.S)
        if novo_!=a['texto']: a['texto']=novo_; mudou=True
    if mudou: salva(D,qs,tbs,nl); print(p,'Q%02d limpa'%n)

def pega(p,n,campo,i=0):
    D,qs,tbs,nl=carrega(p); l=Q(qs,n)[campo]; return l[i] if len(l)>i else ''   # vazio = ja movido (rodada anterior)

# ---------------------------------------------------------------- cabecalhos cortados
prefixa('P7190','P7190-T2',nl_id='P7190-T1')
prefixa('P7190','P7190-T5',nl_id='P7190-T4')
prefixa('P7202','P7202-T2',nl_id='P7202-T1')
prefixa('P7202','P7202-T6',nl_id='P7202-T5')
prefixa('P7203','P7203-T5',nl_id='P7203-T4')
prefixa('P7222','P7222-T3',nl_id='P7222-T2')
prefixa('P7226','P7226-T2',nl_id='P7226-T1')
prefixa('P7231','P7231-T2',nl_id='P7231-T1')
prefixa('P7231','P7231-T6',nl_id='P7231-T5')
prefixa('P7245','P7245-T1','Considere a tirinha do cartunista Alexandre Beck, publicada na página do Facebook @tirasarmandinho, em 26.07.2017,')
prefixa('P7245','P7245-T3',nl_id='P7245-T2')

# ---------------------------------------------------------------- P7190: conto (Q8-10) e cartum Watterson (Q34-35)
f=pega('P7190',7,'fontes')
c=prosa('P7190',5,(34,75,291,468))
novo('P7190','u01_conto','Leia o trecho do conto “As mãos dos pretos”, do escritor moçambicano Luís Bernardo Honwana, para responder às questões de **08** a **10**.',c,[f],8,10,5)
limpa('P7190',7,fonte_ids=[1],apos=True,alt_cab=True)
novo('P7190','u01_cartum','Examine o cartum de Bill Watterson para responder às questões **34** e **35**.','',['(www.teemingbrain.com. Adaptado.)'],34,35,14,img=(34,59,290,625))
limpa('P7190',33,fonte_ids=[1],alt_cab=True)

# ---------------------------------------------------------------- P7193: infografico NASA (Q34-35)
f=pega('P7193',33,'fontes')
novo('P7193','u01_info','Analise o infográfico da agência norte-americana National Aeronautics and Space Administration (NASA) sobre os planetas do Sistema Solar, para responder às questões **34** e **35**.','',[f],34,35,12,img=(35,95,290,412))
limpa('P7193',33,fonte_ids=[1],alt_cab=True)

# ---------------------------------------------------------------- P7195: soneto da Marquesa de Alorna (Q2-5)
f=pega('P7195',1,'fontes',1)
v=versos('P7195',3,(34,455,291,662),[4,4,3,3],[('Febo',1),('Cíntia',2),('Amor',3),('Clísio',4),('Lília',5)])
novo('P7195','u01_soneto','Leia o soneto de Leonor de Almeida Portugal Lorena e Lencastre (1750-1839), também conhecida como Marquesa de Alorna, para responder às questões de **02** a **05**.',v,[f],2,5,3)
limpa('P7195',1,fonte_ids=[2],apos=True)

# ---------------------------------------------------------------- P7215: poema de Bandeira (Q2-3) e conto "As três idades" (Q7-9)
f=pega('P7215',1,'fontes')
v=versos('P7215',3,(34,577,291,721),[8,1,1])
novo('P7215','u01_poema','Leia o poema de Manuel Bandeira para responder às questões **02** e **03**.','Porquinho-da-índia\n\n'+v,[f],2,3,3)
limpa('P7215',1,fonte_ids=[1],apos=True)
f=pega('P7215',6,'fontes',1)
c=prosa('P7215',4,(305,58,561,728),[('camboins',1)])
c=re.sub(r'\n\n(\*\*\*)\n\n','\n\n***\n\n',c)
novo('P7215','u01_conto','Leia o conto “As três idades”, de Cândida Fortes, para responder às questões de **07** a **09**.',c,[f],7,9,4)
limpa('P7215',6,fonte_ids=[2],apos=True,alt_cab=True)

# ---------------------------------------------------------------- P7240: tirinha de Watterson (Q1-2) e figura da Q39
novo('P7240','u01_tirinha','Considere a tirinha de Bill Watterson, publicada no perfil @calvin_haroldo_br do Instagram, para responder às questões **01** e **02**.','',[],1,2,3,img=(49,82,276,367))
D,qs,tbs,nl=carrega('P7240'); q=Q(qs,39)
if not q['imagens']:
    bb=(64,559,261,681); recorta(D,13,bb,'img/Q039_img1.png','P7240')
    q['imagens']=[{'id':1,'arquivo':'img/Q039_img1.png','pagina':13,'bbox':list(bb)}]
    q['enunciado']=re.sub(r'\n\n\|.*\|\n\n','\n\n{{img:1}}\n\n',q['enunciado'],flags=re.S)
    assert '{{img:1}}' in q['enunciado'] and '|' not in q['enunciado']
    salva(D,qs,tbs,nl); print('P7240 Q039 figura')

# ---------------------------------------------------------------- P7245: letra "Samurai" (Q8-10)
v=versos('P7245',4,(300,318,561,702),[14,11])
novo('P7245','u01_samurai','Leia um trecho da letra de canção “Samurai”, composta por Djavan, para responder às perguntas de **08** a **10**.',v,['(www.youtube.com)'],8,10,4)
limpa('P7245',7,apos=True)

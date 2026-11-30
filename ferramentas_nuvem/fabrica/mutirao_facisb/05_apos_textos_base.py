# O texto-base que vem DEPOIS da alternativa E de uma questão (coluna seguinte / topo da página) ficou em apos_alternativas da questão
# anterior, com o cabeçalho ("Leia ... questões X a Y") colado na alternativa E (esse é tirado por alt_sub em correcoes/facisb.json)
# e a fonte colada no enunciado dela. Aqui: vira texto-base ligado às questões X..Y, a fonte vai para ele e apos_alternativas fica vazio.
# Rodar DEPOIS do 04 (cria os textos-base dos outros casos) e ANTES do roda_lote.py (sem --reextrai). Idempotente.
import json,glob,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
R='/home/user/extracaoquestoes'
def carrega(pid):
    D=glob.glob(f'{R}/_banco/questoes/FACISB/*/{pid}')[0]; return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def salva(D,qs,tbs): json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
def tira_fonte(q,k):
    f=q['fontes'][k-1]
    q['enunciado']=re.sub(r'\{\{fonte:%d\}\}\s*'%k,'',q['enunciado'],count=1)
    q['fontes']=q['fontes'][:k-1]+q['fontes'][k:]
    q['enunciado']=re.sub(r'\{\{fonte:(\d+)\}\}',lambda m:'{{fonte:%d}}'%(int(m.group(1))-(1 if int(m.group(1))>k else 0)),q['enunciado'])
    return f
def liga(qs,tbs,pid,tb,lo,hi):
    por={q['numero']:q for q in qs}; n=max([int(x['id'].split('-T')[1]) for x in tbs]+[0])+1; tb['id']=f'{pid}-T{n}'
    tb.update(alertas=[],faixa_questoes=[lo,hi],faixa_ligada=[lo,hi],questoes=[por[k]['id'] for k in range(lo,hi+1) if k in por],recortes=[],m05=True); tbs.append(tb)
    for k in range(lo,hi+1):
        if k in por: por[k]['textos_base_ids']=(por[k].get('textos_base_ids') or [])+[tb['id']]; por[k]['texto_base_id']=por[k].get('texto_base_id') or tb['id']
def limpa(pid,qn,lo):
    """o texto já virou texto-base (04): só zera o apos e confere"""
    D,qs,tbs=carrega(pid); q=[x for x in qs if x['numero']==qn][0]
    assert any(t.get('faixa_ligada',[0])[0]==lo or (t.get('faixa_questoes') or [0])[0]==lo for t in tbs),(pid,qn,'sem texto-base cobrindo',lo)
    if q.get('apos_alternativas'): q['apos_alternativas']=''; salva(D,qs,tbs); print(pid,qn,'apos limpo')
def cria(pid,qn,lo,hi,header=None,fonte_idx=1,extra_fonte=None,fonte_txt=None,antes_de=None,data_apos=None,sup=None):
    D,qs,tbs=carrega(pid); q=[x for x in qs if x['numero']==qn][0]; a=(q.get('apos_alternativas') or '').strip()
    if not a: return
    corpo=a
    if data_apos: corpo=corpo.replace(data_apos[0],data_apos[0]+'\n\n'+data_apos[1],1); tira_fonte(q,fonte_idx); fonte=None
    else:
        _f=tira_fonte(q,fonte_idx) if q['fontes'] else None; fonte=fonte_txt or _f
    partes=[header] if header else []
    if extra_fonte: corpo+=extra_fonte
    if fonte and antes_de: assert antes_de in corpo; corpo=corpo.replace(antes_de,'{{fonte:1}}\n\n'+antes_de,1); fonte_pos='no meio'
    else: fonte_pos='fim'
    partes.append(corpo)
    if fonte and not antes_de: partes.append('{{fonte:1}}')
    imgs=[]
    if '{{img:1}}' in corpo: imgs=[dict(i,id=k) for k,i in enumerate(q['imagens'],1)]; q['imagens']=[]
    tb={'texto':'\n\n'.join(partes),'fontes':[fonte] if fonte else [],'imagens':imgs,'paginas':q.get('paginas') or [],'tag':'apos'}
    liga(qs,tbs,pid,tb,lo,hi); q['apos_alternativas']=''; salva(D,qs,tbs); print(pid,qn,'-> texto-base',lo,hi)
# já viraram texto-base no 04 (P6107 e os 4 casos do agente)
for pid,qn,lo in [('P6107',2,3),('P6107',5,6),('P6107',8,9),('P6111',4,5),('P6111',7,8),('P6111',58,59),('P6127',1,2),('P6132',1,2),('P6132',5,6),('P6132',8,9)]: limpa(pid,qn,lo)
def lim(pid,qn):
    D,qs,tbs=carrega(pid); return [x for x in qs if x['numero']==qn][0]
cria('P6111',10,11,16,header='Read the following text to answer questions **11** through **16**.',data_apos=('By Felix Gussone','July 22, 2014'))
cria('P6111',16,17,20,header='Read the following text to answer questions **17** through **20**.',data_apos=('Why Ebola is so dangerous','July 31, 2014'))
cria('P6111',52,53,55,header='Analise as informações para responder às questões de números **53** a **55**.',antes_de='A imagem ilustra a presença')
cria('P6115',2,3,5,header='Leia o trecho do romance *Memórias póstumas de Brás Cubas*, de Machado de Assis, para responder às questões de **03** a **05**.')
cria('P6130',3,4,7,header='Leia o texto de Bernardo Carvalho para responder às questões de **04** a **07**.')
cria('P6132',10,11,17)
cria('P6125',3,4,6,header='Leia o início do capítulo II do romance *Memórias de um sargento de milícias*, de Manuel Antônio de Almeida, para responder às questões de **04** a **06**.')
cria('P6127',10,11,20,header='Read the text to answer questions **11** to **20**.',fonte_idx=2,extra_fonte=' to Wales for a commemorative exhibition.)',fonte_txt='(Neil Prior. www.bbc.com, 19.05.2019. Adaptado.)\n\n<sup>1</sup>quarry: an open excavation, usually for obtaining building material.')

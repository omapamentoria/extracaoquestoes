# Funções comuns dos ajustes FCM-MG (P6249 e P6251). Idempotente.
import json,re,os,glob
R='/home/user/extracaoquestoes'
def carrega(pid,ano):
    D=f'{R}/_banco/questoes/FCM-MG/{ano}/{pid}'
    return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def grava(D,qs,tbs):
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
def tira_cabecalhos(qs,tbs,ids):
    """textos-base que são só o cabeçalho de seção ('QUÍMICA - QUESTÕES DE 16 A 25') saem, e as questões deixam de apontar para eles"""
    for q in qs:
        q['textos_base_ids']=[i for i in (q.get('textos_base_ids') or []) if i not in ids]
        if q.get('texto_base_id') in ids: q['texto_base_id']=q['textos_base_ids'][0] if q['textos_base_ids'] else None
    return [t for t in tbs if t['id'] not in ids]
def liga(qs,tbs,tid,nums):
    por={q['numero']:q for q in qs}; tb=[t for t in tbs if t['id']==tid][0]
    for n in nums:
        q=por[n]
        if tid not in (q.get('textos_base_ids') or []): q['textos_base_ids']=(q.get('textos_base_ids') or [])+[tid]
        if not q.get('texto_base_id'): q['texto_base_id']=tid
    tb['questoes']=[por[n]['id'] for n in sorted(set(nums)|{por_n for por_n,q in por.items() if q['id'] in tb['questoes']})]
    tb['faixa_questoes']=[min(nums),max(nums)]
def refaz_paragrafos_ingles(t):
    """'§n primeira linha' + '\n\n' + 'resto do parágrafo' (o extrator partiu o parágrafo em duas) -> um parágrafo só; espaço depois de ponto colado (original do PDF: 'right.Science')"""
    ps=t.split('\n\n'); out=[]; i=0
    while i<len(ps):
        p=ps[i]
        if re.match(r'§\d+ ',p) and i+1<len(ps) and not ps[i+1].startswith(('§','{{')):
            p=p+' '+ps[i+1]; i+=1
        out.append(p); i+=1
    out=[p for p in out if not re.match(r'\*\*INGL[ÊE]S\*\* - QUEST',p)]
    t='\n\n'.join(out)
    t=re.sub(r'(?<=[0-9]\.)(?=[A-Z][a-z])',' ',t)
    t=re.sub(r'(?<=[a-z]\.)(?=[A-Z])(?![A-Z]\.)',' ',t)
    t=re.sub(r'(?<=\.”)(?=[A-Z])',' ',t)
    return t
def junta_pt(t):
    ps=t.split('\n\n'); out=[]
    for p in ps:
        if out and len(out[-1].split('\n')[-1])>=45 and not re.search(r'[.:;!?”")»…\]>}]$',out[-1].rstrip()) and re.match(r'[a-zà-ú]',p) and not out[-1].rstrip().endswith('  '):
            out[-1]=out[-1].rstrip()+' '+p
        else: out.append(p)
    return '\n\n'.join(out)

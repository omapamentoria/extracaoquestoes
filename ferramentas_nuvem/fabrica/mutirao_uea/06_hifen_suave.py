# UEA 2018/2019 (P7858, P7863, ...): o PDF usa hífen suave (U+00AD) na quebra de linha ("osmó\xad tica", "ampla\xad mente").
# Junta a palavra (ênclise mantém o hífen: "agadanha\xadse" -> "agadanha-se"). Roda antes do roda_lote; idempotente.
import json,glob,sys
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
import mutirao_util as U
R='/home/user/extracaoquestoes'; n=0
def lim(t):
    global n
    if not isinstance(t,str) or '\xad' not in t: return t
    n+=1; return U.limpa_base(t)
for F in glob.glob(f'{R}/_banco/questoes/UEA/*/P*/questoes.json')+glob.glob(f'{R}/_banco/questoes/UEA/*/P*/textos_base.json'):
    d=json.load(open(F)); mud=False
    for q in d:
        for k in ('enunciado','texto','apos_alternativas'):
            if k in q and '\xad' in (q[k] or ''): q[k]=lim(q[k]); mud=True
        for a in q.get('alternativas',[]):
            if '\xad' in a['texto']: a['texto']=lim(a['texto']); mud=True
        if q.get('fontes') and any('\xad' in f for f in q['fontes']): q['fontes']=[lim(f) for f in q['fontes']]; mud=True
    if mud: json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('trechos com hífen suave corrigidos:',n)

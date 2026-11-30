# Ajuda das provas de Enfermagem (P6236, P6239, P6245): edita questoes.json/textos_base.json de forma idempotente.
import json,glob,os
R='/home/user/extracaoquestoes'
def abre(pid):
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/FCM-MG/*/{pid}/questoes.json')[0])
    return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def salva(D,qs,tbs):
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
def tira_base(qs,tbs,tid):
    """apaga um texto-base que e so proposta de redacao / cabecalho de secao: desliga das questoes e remove"""
    for q in qs:
        if tid in (q.get('textos_base_ids') or []):
            q['textos_base_ids']=[x for x in q['textos_base_ids'] if x!=tid]
            if q.get('texto_base_id')==tid: q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
    tbs[:]=[t for t in tbs if t['id']!=tid]
def troca(tb,velho,novo):
    if velho in tb['texto']: tb['texto']=tb['texto'].replace(velho,novo,1)
    return tb
def por_id(tbs,tid): return [t for t in tbs if t['id']==tid]

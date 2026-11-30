# FCM-MG 2023 2º sem (P6263): ajustes da extração. Idempotente.
import json,re
R='/home/user/extracaoquestoes'; D=R+'/_banco/questoes/FCM-MG/2023/P6263'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json'))
por={q['numero']:q for q in qs}; tb={t['id']:t for t in tbs}
def liga(tid,nums):
    for n in nums:
        q=por[n]
        if tid not in q['textos_base_ids']: q['textos_base_ids']=q['textos_base_ids']+[tid]
        q['texto_base_id']=q['textos_base_ids'][0]
    tb[tid]['questoes']=[f'P6263-Q{n:03d}' for n in nums]; tb[tid]['faixa_questoes']=[nums[0],nums[-1]]
for tid in ['P6263-T5','P6263-T6','P6263-T7','P6263-T8']:   # cabeçalhos de seção
    for q in qs:
        if tid in q['textos_base_ids']:
            q['textos_base_ids']=[x for x in q['textos_base_ids'] if x!=tid]; q['texto_base_id']=q['textos_base_ids'][0] if q['textos_base_ids'] else None
    tb.pop(tid,None)
liga('P6263-T1',[11,12,13,14,15]); liga('P6263-T4',[18,19,20])
def fixl(t): return re.sub(r'<sub>\(</sub><sub>ℓ</sub><sub>\)</sub>','<sub>(ℓ)</sub>',t.replace('','ℓ'))
for n in (46,47,50):
    q=por[n]; q['enunciado']=fixl(q['enunciado'])
    for a in q['alternativas']: a['texto']=fixl(a['texto'])
    q['alertas']=[]
q=por[47]
for a in q['alternativas']: a['texto']=re.sub(r'C(?=ℓ)','C',a['texto'])
q=por[9]; q['enunciado']=q['enunciado'].replace('primeira semana\n\nda Liga','primeira semana da Liga').replace('atual\n\ncampeã','atual campeã')
for n in (11,15,53,59): por[n]['alertas']=[]
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(list(tb.values()),open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
print('P6263 ok')

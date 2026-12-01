# O extrator liga cada texto-base só à PRIMEIRA questão da faixa ("Leia o texto para responder às questões 05 a 07" ficou só na Q05).
# Este script lê a faixa no cabeçalho do texto-base e liga o texto a todas as questões X..Y. Idempotente. Rodar ANTES do 01.
import json,glob,re,os
R='/home/user/extracaoquestoes'
RX=re.compile(r'quest[õo]es?(?:\s+de(?:\s+n[úu]meros)?)?\s*\**\s*(\d+)\s*\**\s*(?:(e|a|à|até|,)\s*\**\s*(\d+)\s*\**)?',re.I)
for D in sorted(glob.glob(f'{R}/_banco/questoes/*/*/P74??')):
    pid=os.path.basename(D)
    if not os.path.exists(D+'/textos_base.json'): continue
    qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['numero']:q for q in qs}
    for t in tbs:
        head=re.sub(r'<[^>]+>','',t['texto'][:400])
        m=RX.search(head)
        if not m:
            if not t.get('faixa_questoes'): print(pid,t['id'],'SEM FAIXA:',head[:100].replace('\n',' '))
            continue
        lo=int(m.group(1)); hi=int(m.group(3)) if m.group(3) else lo
        if hi<lo or hi-lo>12: print(pid,t['id'],'FAIXA ESTRANHA',lo,hi); continue
        for n in range(lo,hi+1):
            q=por.get(n)
            if q is None or t['id'] in (q.get('textos_base_ids') or []): continue
            q['textos_base_ids']=(q.get('textos_base_ids') or [])+[t['id']]; q['texto_base_id']=q.get('texto_base_id') or t['id']
            if q['id'] not in t['questoes']: t['questoes'].append(q['id'])
        t['faixa_ligada']=[lo,hi]
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)

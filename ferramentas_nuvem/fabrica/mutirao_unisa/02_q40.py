# Q40: a proposta de redação (textos/fontes) vem colada na última questão. O 01 já limpou o apos_alternativas; aqui saem o
# rótulo "redação" grudado na alternativa E e as fontes da redação ({{fonte:N}} no enunciado). Idempotente.
import json,re,glob
R='/home/user/extracaoquestoes'
for D in sorted(glob.glob(f'{R}/_banco/questoes/*/*/P74??')):
    f=D+'/questoes.json'; qs=json.load(open(f)); pid=D.split('/')[-1]; ch=0
    for q in qs:
        for a in q['alternativas']:
            n=re.sub(r'\s*\*\*\s*re\s*d\s*a[çc]\s*[ãa]\s*o\s*\*\*','',a['texto'],flags=re.I)
            n=re.sub(r'\s*\*\*\s*reda[çc][ãa]o\s*\*\*','',n,flags=re.I)
            if n!=a['texto']: a['texto']=n.strip(); ch+=1
        if q['numero']==40 and q['fontes']:
            manter=1 if pid=='P7467' else 0   # P7467: a 1ª fonte (stlchirocenter) é da figura da questão
            for k in range(len(q['fontes']),manter,-1): q['enunciado']=re.sub(r'\s*\{\{fonte:%d\}\}'%k,'',q['enunciado'])
            q['enunciado']=q['enunciado'].strip(); q['fontes']=q['fontes'][:manter]; ch+=1
    json.dump(qs,open(f,'w'),ensure_ascii=False,indent=1); print(pid,'alterações',ch)

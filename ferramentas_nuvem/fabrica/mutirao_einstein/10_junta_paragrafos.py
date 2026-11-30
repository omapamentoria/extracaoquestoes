# Quebra de coluna/página no meio da frase vira "\n\n" no extrator. Junta o parágrafo que termina sem pontuação final com o seguinte
# quando este começa em minúscula (só prosa: parágrafo anterior longo e sem quebras de verso). Roda antes do roda_lote; idempotente.
import json,glob,re
R='/home/user/extracaoquestoes'; n=0
FIM=tuple('.!?:;”"…)]>*') 
def junta(t):
    global n
    if not isinstance(t,str) or '\n\n' not in t: return t
    P=t.split('\n\n'); out=[P[0]]
    for p in P[1:]:
        a=out[-1]; s=p.lstrip()
        if (a and s and len(a.rstrip())>=60 and '  \n' not in a and not a.rstrip().endswith(FIM) and (s[0].islower() or s[0] in ',') and not s.startswith('{{') and '{{' not in a[-12:]
            and not a.lstrip().startswith(('|','•','-','(')) ):
            out[-1]=a.rstrip()+(' ' if s[0]!=',' else '')+s; n+=1
        else: out.append(p)
    return '\n\n'.join(out)
for f in glob.glob(R+'/_banco/questoes/Einstein/*/P60*/questoes.json'):
    d=json.load(open(f)); ch=False
    for q in d:
        for k in ('enunciado',):
            v=junta(q[k])
            if v!=q[k]: q[k]=v; ch=True
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
for f in glob.glob(R+'/_banco/questoes/Einstein/*/P60*/textos_base.json'):
    d=json.load(open(f)); ch=False
    for t in d:
        v=junta(t['texto'])
        if v!=t['texto']: t['texto']=v; ch=True
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('parágrafos juntados:',n)

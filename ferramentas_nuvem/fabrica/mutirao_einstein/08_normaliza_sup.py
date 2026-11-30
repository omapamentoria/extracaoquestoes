# Expoentes negativos saem do extrator com negrito no sinal: 10**<sup>–</sup>**<sup>3</sup>  ->  10<sup>–3</sup>. Roda antes do roda_lote; idempotente.
import json,glob,re
R='/home/user/extracaoquestoes'; n=0
def fix(t):
    global n
    if not isinstance(t,str): return t
    o=t
    t=re.sub(r"\*\*<sup>([^<]+)</sup>\*\*<sup>([^<]+)</sup>",r"<sup>\1\2</sup>",t)
    t=re.sub(r"<sup>([^<]+)</sup>\*\*<sup>([^<]+)</sup>",r"<sup>\1\2</sup>",t)
    t=re.sub(r"\*\*<sup>([^<]+)</sup>\*\*",r"<sup>\1</sup>",t)
    if t!=o: n+=1
    return t
def walk(x):
    if isinstance(x,dict): return {k:(walk(v) if k not in('caixas',) else v) for k,v in x.items()}
    if isinstance(x,list): return [walk(v) for v in x]
    return fix(x)
for f in glob.glob(R+'/_banco/questoes/Einstein/*/P60*/questoes.json')+glob.glob(R+'/_banco/questoes/Einstein/*/P60*/textos_base.json'):
    d=json.load(open(f)); d2=walk(d)
    if d2!=d: json.dump(d2,open(f,'w'),ensure_ascii=False,indent=1)
print('campos corrigidos:',n)

# UECE: "-" no fim da linha seguido de quebra de parágrafo e minúscula ("Tour-France-⏎⏎patrimoine...", "configuram-⏎⏎se") = a linha continua: junta.
# Roda sobre _banco/questoes/UECE/*/P*/{questoes,textos_base}.json (antes do roda_lote) e, com --banco <arquivo.json>, sobre o parte publicada.
import json,glob,re,sys
RX=re.compile(r"(?<=[\w/.:%])-\n\n(?=[a-zà-ú])")
n=0
def lim(t):
    global n
    if isinstance(t,str):
        t2,k=RX.subn("-",t); n+=k; return t2
    return t
def trata(d):
    for q in d:
        for k in ('enunciado','texto','apos_alternativas','statement'):
            if k in q: q[k]=lim(q[k])
        for a in q.get('alternativas') or []:
            if isinstance(a,dict) and 'texto' in a: a['texto']=lim(a['texto'])
if '--banco' in sys.argv:
    f=sys.argv[sys.argv.index('--banco')+1]; d=json.load(open(f)); trata(d)
    raw=open(f).read(); json.dump(d,open(f,'w'),ensure_ascii=False,indent=None if raw.count('\n')<=1 else 1)
else:
    for f in glob.glob('/home/user/extracaoquestoes/_banco/questoes/UECE/*/P*/questoes.json')+glob.glob('/home/user/extracaoquestoes/_banco/questoes/UECE/*/P*/textos_base.json'):
        d=json.load(open(f)); trata(d); json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('quebras de parágrafo juntadas:',n)

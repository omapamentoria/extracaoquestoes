# UECE: o caderno traz a palavra "R A S C U N H O" (letras espaçadas) na margem das páginas de Matemática/Física etc.; o extrator a
# deixa colada no enunciado/alternativas. Tira só a palavra (cópia fiel do resto). Roda antes do roda_lote (sem --reextrai); idempotente.
import json,glob,re
R='/home/user/extracaoquestoes'; n=0
RX=re.compile(r"[ \t]*\**R A S C U N H O\**[ \t]*(?:\n)?")
def lim(t):
    global n
    if not isinstance(t,str): return t
    novo,k=RX.subn("",t); n+=k; return novo
for F in glob.glob(f'{R}/_banco/questoes/UECE/*/P*/questoes.json')+glob.glob(f'{R}/_banco/questoes/UECE/*/P*/textos_base.json'):
    d=json.load(open(F)); mud=False
    for q in d:
        for k in ('enunciado','texto','apos_alternativas'):
            if k in q and q[k] and RX.search(q[k]): q[k]=lim(q[k]); mud=True
        for a in q.get('alternativas',[]) or []:
            if isinstance(a,dict) and a.get('texto') and RX.search(a['texto']): a['texto']=lim(a['texto']); mud=True
    if mud: json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('"R A S C U N H O" retirado de',n,'trechos')
# Título da próxima disciplina colado no fim da última alternativa (ex.: "... **GEOGRAFIA**"): sai.
TX=re.compile(r"\s*\**\s*(HISTÓRIA|GEOGRAFIA|FÍSICA|QUÍMICA|BIOLOGIA|EDUCAÇÃO FÍSICA|FILOSOFIA|SOCIOLOGIA|MATEMÁTICA|LÍNGUA ESTRANGEIRA)\s*\**\s*$")
m=0
for F in glob.glob(f'{R}/_banco/questoes/UECE/*/P*/questoes.json'):
    d=json.load(open(F)); mud=False
    for q in d:
        for a in q.get('alternativas',[]) or []:
            if isinstance(a,dict) and a.get('texto') and TX.search(a['texto']): a['texto']=TX.sub('',a['texto']); mud=True; m+=1
    if mud: json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('títulos de disciplina retirados do fim de alternativas:',m)

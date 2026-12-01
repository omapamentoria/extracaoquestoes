# Audita: texto que saiu do "apos_alternativas" (correções) precisa estar em outra questão da mesma prova; senão o texto-base se perdeu.
import json,glob,re,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufu')
from ufuh import *
BQ='/home/user/bq'; Q=[q for f in glob.glob(BQ+'/final/partes/*.json') for q in json.load(open(f))]
c=load(); n=re.compile(r"[\*_\s]+"); res=[]
def body(t):
    t=n.sub(' ',re.sub(r'\{\{[^}]*\}\}','',t)); t=re.sub(r"(?i)^(\s*(Biologia|Física|FÍSICA|Química|Matemática|História|Geografia|Sociologia|Filosofia|Literatura|Língua Portuguesa|LÍNGUA PORTUGUESA|Língua Estrangeira|Inglês|Espanhol|Página \d+|QUÍMICA|HISTÓRIA|GEOGRAFIA|LITERATURA|SOCIOLOGIA|MATEMÁTICA|FILOSOFIA|BIOLOGIA)\b)+","",t).strip(); return t
for d in pend():
    o=d['origem']
    if o not in c or c[o].get('apos_alternativas',None)!='' or not d['apos_alternativas'].strip(): continue
    t=body(d['apos_alternativas'])
    if len(t)<50: continue
    pid=d['prova']; outros=[n.sub(' ',q['statement']) for q in Q if (q.get('origem_texto') or '').startswith(pid+'-') and q['origem_texto']!=o]
    blob=' '.join(outros)
    partes=[t[i:i+60] for i in range(0,max(1,len(t)-60),max(60,len(t)//4))][:4]
    falta=[p for p in partes if p not in blob]
    if falta: res.append((o,len(t),len(falta),t[:90]))
for r in res: print(r)
print(len(res),'questões com texto removido que NÃO está em outra questão')

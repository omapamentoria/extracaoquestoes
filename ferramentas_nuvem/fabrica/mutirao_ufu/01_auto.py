import sys,re; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufu')
from ufuh import *
AREA=r"(língua portuguesa|literatura|biologia|física|química|matemática|história|geografia|sociologia|filosofia|inglês|espanhol|língua estrangeira[\s\-:–]*(inglês|espanhol)?|linguagens.*|ciências.*)"
def hdr(t):
    t=re.sub(r"[\*_]","",t); t=re.sub(r"Página\s*\d+","",t,flags=re.I).strip()
    return bool(re.fullmatch(AREA,t,flags=re.I)) or t==""
c=load(); n=0
for d in pend():
    o=d['origem']; ok=True; kw={}; mot=[]
    for x in d['motivos']:
        t=x['tipo']
        if t=='texto depois das alternativas' and hdr(d['apos_alternativas']): kw['apos_alternativas']=''; mot.append('título de área/página no fim da questão; removido')
        elif t=='outro' and re.search(r'não entrou em nenhuma questão: “([^”]+)”',x['texto']) and hdr(re.search(r'“([^”]+)”',x['texto']).group(1)): mot.append('título de área da prova; não pertence a questão')
        elif t=='hífen':
            txt=d['statement']+'\n'+'\n'.join(a['texto'] for a in d['alternativas'])+'\n'+d['apos_alternativas']
            if re.search(r'[A-Za-zà-ú]-\s*\n?\s*[a-zà-ú]+',txt) : mot.append('hífen conferido: palavra composta/ênclise legítima, sem quebra de linha')
            else: ok=False
        else: ok=False
    if ok and mot:
        kw['motivo']='; '.join(sorted(set(mot))); c.setdefault(o,{}).update(kw); n+=1
save(c); print('auto',n)

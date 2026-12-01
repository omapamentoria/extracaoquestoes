import sys,re,json,glob; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufu')
from ufuh import *
import unicodedata
AR=r"(l[ií]ngua portuguesa|literatura|biologia|f[ií]sica|qu[ií]mica|matem[aá]tica|hist[oó]ria|geografia|sociologia|filosofia|l[ií]ngua estrangeira(?:\s*[:\-–]?\s*(?:ingl[eê]s|espanhol))?|ingl[eê]s|espanhol|universidade federal.*|processo seletivo.*)"
def split_hdr(t):
    """tira do começo os títulos de área/página; devolve o resto (texto que sobrou)"""
    t=re.sub(r"[\*_]","",t); t=re.sub(r"P[áa]gina\s*\d+"," ",t,flags=re.I)
    t=re.sub(r"\s+"," ",t).strip(); ch=True
    while ch:
        ch=False
        m=re.match(r"(?i)^"+AR+r"(?=\s|$)\s*",t)
        if m and (m.end()>0): t=t[m.end():]; ch=True
    return t.strip()
C={}
def conhecido(pid,ano,trecho):
    k=pid
    if k not in C:
        pa=glob.glob(f"{R}/_banco/questoes/UFU/{ano}/{pid}")[0]; qs=json.load(open(pa+'/questoes.json'))
        tb=json.load(open(pa+'/textos_base.json')) if glob.glob(pa+'/textos_base.json') else []
        blob=" ".join(q['enunciado'] for q in qs)+" "+json.dumps(tb,ensure_ascii=False); C[k]=re.sub(r"[\*_\s]+"," ",blob)
    t=re.sub(r"[\*_\s]+"," ",trecho)[:80]
    return t in C[k]
c=load(); n=0; ex=0
for d in pend():
    o=d['origem']
    if o in c: continue
    ok=True; kw={}; mot=[]
    for x in d['motivos']:
        t=x['tipo']
        if t=='texto depois das alternativas':
            resto=split_hdr(d['apos_alternativas'])
            if resto=="" : kw['apos_alternativas']=''; mot.append('título de área/página no fim da questão; removido')
            elif len(resto)>40 and conhecido(d['prova'],d['arquivo'].split('/')[-2] if False else re.search(r'/(\d{4})/',d['arquivo']).group(1),resto):
                kw['apos_alternativas']=''; mot.append('fim da questão traz título de área + texto-base da questão seguinte, que já está nela; removido daqui')
            else: ok=False
        elif t=='outro' and re.search(r'não entrou em nenhuma questão: “([^”]+)”',x['texto']) and split_hdr(re.search(r'“([^”]+)”',x['texto']).group(1))=="": mot.append('título de área da prova; não pertence a questão')
        elif t=='hífen':
            txt=d['statement']+'\n'+'\n'.join(a['texto'] for a in d['alternativas'])+'\n'+d['apos_alternativas']
            if re.search(r'[A-Za-zà-ú]-\s*\n?\s*[a-zà-ú]+',txt): mot.append('hífen conferido: palavra composta/ênclise legítima, sem quebra de linha')
            else: ok=False
        else: ok=False
    if ok and mot:
        kw['motivo']='; '.join(sorted(set(mot))); c.setdefault(o,{}).update(kw); n+=1
save(c); print('auto2',n)

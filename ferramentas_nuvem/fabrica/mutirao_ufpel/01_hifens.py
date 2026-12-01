# Hifen de quebra de linha nas pendentes "hifen" da UFPEL: confere no texto do PDF (pdftotext junta as palavras quebradas e mantem o hifen verdadeiro).
# "a-b" ou "a\xad b" (hifen suave): se "a-b" existe no PDF, e hifen da palavra (fica "a-b"); se so "ab" existe, era quebra de linha (junta).
# Rodar com as pendentes do ultimo roda_lote; idempotente.
import json,glob,re,subprocess,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fc import addsub,R
sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
TX={}
KEEP={'bem-casado','mão-de','não-ligação','beta-talassemia','chance-evolutiva','de-aco','inter-relacionadas','jacaré-açu'}
# corpus: todas as palavras (com e sem hifen) das questoes ja publicadas no banco clonado
CORPUS=set()
for _f in glob.glob('/home/user/banco-de-questoes/final/partes/*.json'):
    for _q in json.load(open(_f)):
        _t=(_q.get('statement') or '')+' '+' '.join(a.get('texto','') for a in _q.get('alternativas',[]))
        CORPUS.update(re.findall(r"[a-zà-ÿ]+(?:-[a-zà-ÿ]+)*",_t.lower()))
CLIT={'se','nos','vos','me','te','lhe','lhes','o','a','os','as','lo','la','los','las','no','na','nas','ei','ás','á','lhos','lhas','nolo','vo','la'}
def txt(pid):
    if pid not in TX:
        c=CAT[pid]; t=subprocess.run(['pdftotext',R+'/'+c['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','-')
        TX[pid]=re.sub(r'\s+',' ',t).lower()
        TX[pid+'j']=re.sub(r'(?<=\w)-\s+','',TX[pid])
    return TX[pid]
for f in sorted(glob.glob(R+'/_banco/pendentes/ufpel/*.json')):
    d=json.load(open(f))
    if not any(m['tipo']=='hífen' for m in d['motivos']): continue
    t=d['statement']+' '+' '.join(a['texto'] for a in d['alternativas'])+' '+d.get('apos_alternativas','')
    T=txt(d['prova']); T2=TX[d['prova']+'j']; pares=[]; duv=[]
    # URL quebrada em duas linhas ("...dispersam-\n\nmais-tipos"): junta sem espaco (o endereco e um so)
    urls=[]
    for m in re.finditer(r'https?://\S*(?:\n\n\S+)*',t):
        u=m.group(0)
        while True:
            m2=re.search(r'(?<=[-/_=&%])\n\n(?=[A-Za-z0-9%])',u)
            if not m2: break
            u=u[:m2.start()]+u[m2.end():]
        if u!=m.group(0): urls.append((re.escape(m.group(0)),u))
    t=re.sub(r'(https?://|www\.)\S+|\S*\.(com|org|gov|br)\S*',' ',re.sub(r'(?<=[-/_=&%])\n\n(?=[A-Za-z0-9%])','',t))   # URLs: hifen de endereco nao se mexe
    for tok in sorted(set(re.findall(r'[A-Za-zÀ-ÿ]{2,}[-\xad] ?[a-zà-ÿ]+',t))):
        a,b=re.split(r'[-\xad] ?',tok,maxsplit=1); h=(a+'-'+b).lower(); j=(a+b).lower()
        bb=re.sub(r'\W','',b.lower()); quebra=('\xad ' in tok or '- ' in tok)
        if bb in CLIT or (bb[:3] in ('lhe',) and len(bb)<=5): novo=a+'-'+b          # pronome depois do verbo: hifen verdadeiro (pode-se, subjuga-los)
        elif quebra and h not in CORPUS: novo=a+b                               # hifen suave + espaco = quebra de linha
        elif h in CORPUS: novo=a+'-'+b
        elif j in CORPUS or j in T: novo=a+b
        elif h in T: novo=a+'-'+b
        elif j in T2: novo=a+b
        else: novo=None
        if novo is None: duv.append(tok); continue
        if novo!=tok: pares.append((tok,novo))
    # o regex do texto_sub e literal: escapa
    pares=[(re.escape(a),b) for a,b in pares if (a.replace('\xad','-').replace(' ','') not in KEEP)]+urls
    for x in duv: print('?',d['origem'],repr(x),[m.start() for m in re.finditer(re.escape(x),t)][:1] and repr(t[max(0,t.find(x)-40):t.find(x)+40]))
    if pares: addsub(d['origem'],'hífen de quebra de linha/suave conferido no texto do PDF: '+', '.join(a+' → '+b for a,b in pares),*pares)
    elif not duv: addsub(d['origem'],'hífens conferidos no texto do PDF: todos são da palavra, nenhum de quebra')

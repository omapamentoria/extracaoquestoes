# Verificador independente do texto extraido (UFPEL), contra o texto do PDF (pdftotext em varios modos):
#  A) emenda: 5 palavras seguidas da questao que nao existem em nenhum lugar do PDF (texto de outra coluna grudado/ordem trocada), >=4 trechos ruins seguidos
#  B) corte: depois da ultima palavra de cada alternativa o PDF tem que seguir com a letra da proxima alternativa (senao a alternativa perdeu linhas)
# Uso: 02_ngrams.py [PID...] -> /tmp/uf/ngrams.json {id: {"A":[..],"B":[..]}}
import json,glob,re,subprocess,sys,os,unicodedata,collections
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
def norm(t):
    t=t.replace('\xad','').replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff')
    t=unicodedata.normalize('NFKD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r'[a-z0-9]+',t)
def modos(pid):
    f=R+'/'+CAT[pid]['caminho']; out=[]
    for opt in ([],['-raw'],['-layout']):
        t=subprocess.run(['pdftotext']+opt+[f,'-'],capture_output=True,text=True).stdout
        t=re.sub(r'(?<=\w)[-\xad]\s*\n\s*','',t)
        if opt==['-layout']: t='\n'.join(re.sub(r'\s{3,}','\n',l) for l in t.split('\n'))
        out.append(norm(t))
    return out
LET='abcde'
def analisa(pid):
    fs=glob.glob(f'{R}/_banco/questoes/UFPEL/*/{pid}/questoes.json')
    if not fs: return {}
    W=modos(pid); G=set()
    for w in W: G|={' '.join(w[i:i+5]) for i in range(len(w)-4)}
    pos=[collections.defaultdict(list) for _ in W]
    for k,w in enumerate(W):
        for i in range(len(w)-2): pos[k][' '.join(w[i:i+3])].append(i)
    res={}
    for q in json.load(open(fs[0])):
        A=[];B=[]
        txt=re.sub(r'\{\{[^}]*\}\}',' ',q['enunciado']+' '+q.get('apos_alternativas',''))
        for a in q['alternativas']: txt+=' '+a['letra'].lower()+' '+a['texto']
        txt+=' f i r'
        w=norm(txt); bad=[' '.join(w[i:i+5]) not in G for i in range(len(w)-4)]
        run=0;mx=0;ex=None
        for i,b in enumerate(bad):
            run=run+1 if b else 0
            if run>mx: mx=run; ex=' '.join(w[i-run+1:i+5])
        if mx>=4: A.append((mx,ex[:90]))
        for j,a in enumerate(q['alternativas']):
            aw=norm(re.sub(r'\{\{[^}]*\}\}',' ',a['texto']))
            if len(aw)<3: continue
            key=' '.join(aw[-3:]); nxt=LET[j+1] if j+1<5 else None; ok=False; vis=False
            for k in range(len(W)):
                for i in pos[k].get(key,[]):
                    vis=True; s=W[k][i+3:i+4]
                    if (nxt and s==[nxt]) or (not nxt and (s in (['f'],['i'],[]) or True and s[:1]==['f'])): ok=True
                    if s==[] : ok=True
            if vis and not ok: B.append(a['letra']+': …'+' '.join(aw[-4:]))
        if A or B: res[q['id']]={'A':A,'B':B}
    return res
if __name__=='__main__':
    pids=sys.argv[1:] or sorted(p for p in CAT if CAT[p].get('vestibular')=='UFPEL' and glob.glob(f'{R}/_banco/questoes/UFPEL/*/{p}'))
    out={}
    for p in pids: out.update(analisa(p))
    json.dump(out,open('/tmp/uf/ngrams.json','w'),ensure_ascii=False,indent=1)
    print(len(out),'questões suspeitas', dict(collections.Counter(k.split('-')[0] for k in out)))

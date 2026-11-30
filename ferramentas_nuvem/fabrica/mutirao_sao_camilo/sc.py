# Ajudantes do mutirão do São Camilo: lê uma região da página do PDF (pdftotext -layout recortado) e monta o texto-base fiel.
#  - parágrafo novo = linha com recuo; poema = um verso por linha (2 espaços no fim), estrofe = linha em branco
#  - hífen de quebra de linha: só some se o PDF cru tem "a-⏎b" e não tem "a-b" no meio da linha (ênclise e composto ficam)
#  - \xad (hífen suave) solto no meio da palavra é marca do PDF: sai
import sys,re,json,os,subprocess,glob,collections
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
CL={"se","me","te","lhe","lhes","nos","vos","o","a","os","as","lo","la","los","las","no","na","nas","lhos","lha","lhas"}
_RAW={}; DEC=[]
def cru(pid):
    if pid not in _RAW: _RAW[pid]=subprocess.run(['pdftotext','-raw',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','')
    return _RAW[pid]
def txt(pid,pg,x0=0,y0=0,x1=595,y1=842):
    r=subprocess.run(['pdftotext','-layout','-f',str(pg),'-l',str(pg),'-x',str(int(x0)),'-y',str(int(y0)),'-W',str(int(x1-x0)),'-H',str(int(y1-y0)),R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout
    return [l.rstrip('\n\f') for l in r.split('\n') if l.strip()]
def junta(pid,a,b):
    m=re.search(r'([A-Za-zÀ-ÿ]+)-$',a); w1=m.group(1) if m else ''
    m2=re.match(r'([A-Za-zÀ-ÿ]+)',b); w2=m2.group(1) if m2 else ''
    if not w1 or not w2 or not w2[0].islower(): return a+' '+b
    mid=re.search(r'(?<![\wÀ-ÿ])'+re.escape(w1+'-'+w2)+r'(?![\wÀ-ÿ])',cru(pid)) is not None
    if w2.lower() in CL or mid: DEC.append((w1+'-'+w2,'mantido')); return a+b
    DEC.append((w1+'-'+w2,w1+w2)); return a[:-1]+b
def formata(pid,L,poema=False,recuo=3):
    L=[l.replace('\xad','') for l in L]
    if not L: return ''
    col=min(len(l)-len(l.lstrip()) for l in L); out=[]; cur=''; mx=max(len(l.strip()) for l in L); prev=''
    for l in L:
        ind=len(l)-len(l.lstrip())-col; s=l.strip()
        curto=bool(prev) and len(prev)<0.62*mx and not prev.endswith('-'); prev=s
        if poema:
            if re.match(r'^\s*$',s): continue
            cur=(cur+'  \n'+s) if cur else s
        else:
            if cur and (ind>=recuo or curto): out.append(cur); cur=s
            elif cur: cur=junta(pid,cur,s) if cur.endswith('-') else cur+' '+s
            else: cur=s
    out.append(cur); return junta_vocab('\n\n'.join(out))
MERGES=[]
def junta_vocab(t):
    v=vocab()
    def f(m):
        a,b=m.group(1),m.group(2)
        if len(a)>=2 and len(b)>=3 and b.lower() not in v and (a+b).lower() in v: MERGES.append(a+' '+b); return a+b
        return m.group(0)
    return re.sub(r'(?<![\wÀ-ÿ])([A-Za-zÀ-ÿ]{1,6}) ([a-zà-ÿ]{2,8})(?![\wÀ-ÿ])',f,t)
def regiao(pid,linhas,mid=297.6):
    """linhas do acha_tb (pg,x0,top,bot,texto) -> texto lido por página (crop da coluna)"""
    por={}
    for pg,x0,t,b,_ in linhas: por.setdefault((pg,0 if x0<mid-10 else 1),[]).append((x0,t,b))
    out=[]
    for (pg,col),L in por.items():
        xa,xb=(0,mid) if col==0 else (mid,595)
        out+=txt(pid,pg,xa,min(t for _,t,_ in L)-2,xb,max(b for _,_,b in L)+2)
    return out
_V=None
def vocab():
    global _V
    if _V is None:
        c=collections.Counter()
        for f in glob.glob('/home/user/banco-de-questoes/final/partes/*.json'):
            for q in json.load(open(f)):
                s=(q.get('statement') or '')+' '+' '.join(a['texto'] for a in q.get('alternativas',[]))
                c.update(re.findall(r"[A-Za-zÀ-ÿ]{2,}",s.lower()))
        _V={w for w,n in c.items() if n>=3}
    return _V
def suspeitas(t):
    v=vocab(); return sorted({w for w in re.findall(r"[A-Za-zÀ-ÿ]{3,}",t) if w.lower() not in v})
if __name__=='__main__':
    pid,pg=sys.argv[1],int(sys.argv[2]); a=[float(x) for x in sys.argv[3:7]] if len(sys.argv)>6 else [0,0,595,842]
    for l in txt(pid,pg,*a): print(l[:130])
_R2={}
def pares_fora(pid,t):
    """pares de palavras vizinhas do texto que NÃO aparecem iguais no texto cru do PDF (espaço a mais/menos, letra trocada)"""
    if pid not in _R2:
        r=subprocess.run(['pdftotext','-raw',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','')
        r=re.sub(r'-\n','-',r); r=re.sub(r'\s+',' ',r); _R2[pid]=r
    raw=re.sub(r'\s+',' ',re.sub(r"[^\wÀ-ÿ’' -]",'',_R2[pid])); raw_nh=raw.replace('- ','-').replace('-','')
    t=re.sub(r'\{\{[^}]*\}\}|\*|<[^>]*>','',t); w=re.findall(r"[A-Za-zÀ-ÿ0-9][\wÀ-ÿ’'-]*",t); bad=[]
    for a,b in zip(w,w[1:]):
        if (a+' '+b) in raw or (a+' '+b).replace('-','') in raw_nh: continue
        bad.append(a+' '+b)
    return bad

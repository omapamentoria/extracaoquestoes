# Acentos soltos (PDFs de 2023.1 e 2023.2 dia 2, feitos em LaTeX): o acento vem como caractere proprio (´ ˜ ˆ ¸) e o pdftotext o coloca
# longe da letra ("per´ıodo", "na˜o", "c¸a˜o"). Aqui: (1) pdfplumber cola cada acento na letra que fica embaixo dele (mesmo x, linha da letra)
# e monta o dicionario de palavras certas da prova; (2) cada palavra quebrada do enunciado so e trocada se a palavra certa for UNICA e tiver
# exatamente os mesmos acentos. O que nao fecha vai para a lista de pendentes (nunca se adivinha).
import re,unicodedata,collections,json,sys
MARK={'´':'́','˜':'̃','ˆ':'̂','¸':'̧','¨':'̈','`':'̀','ˇ':'̌','˙':'̇'}
MK=''.join(MARK)
def skel(w): 
    w=w.replace('ı','i'); return ''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c) and c not in MK).lower()
def marks(w): return sorted(c for c in unicodedata.normalize('NFD',w.replace('ı','i')) if unicodedata.combining(c))
def dicionario(pdf):
    import pdfplumber
    D=collections.defaultdict(collections.Counter); solto=0
    for pg in pdfplumber.open(pdf).pages:
        cs=pg.chars; ac=[c for c in cs if c['text'] in MARK]; bs=[c for c in cs if c['text'] not in MARK]
        add=collections.defaultdict(str)
        for a in ac:
            ax=(a['x0']+a['x1'])/2; best=None
            for i,b in enumerate(bs):
                if not b['text'].strip(): continue
                dy=b['top']-a['top']
                if a['text']=='¸': ok=-1<=dy<=-0.5 or abs(dy)<8 and b['bottom']<a['bottom']+3
                else: ok=-1<dy<14
                dx=abs((b['x0']+b['x1'])/2-ax)
                if ok and dx<4 and (best is None or dx<best[0]): best=(dx,i)
            if best: add[best[1]]+=MARK[a['text']]
            else: solto+=1
        from pdfplumber.utils import extract_words
        L=[]
        for i,b in enumerate(bs):
            t=b['text'].replace('ı','i')
            if i in add: t=unicodedata.normalize('NFC',t+add[i])
            L.append(dict(b,text=t))
        for wd in extract_words(L,x_tolerance=1.2,y_tolerance=2,keep_blank_chars=False):
            for p in re.split(r'[-/]',re.sub(r'^[^\wÀ-ÿ]+|[^\wÀ-ÿ]+$','',wd['text'])):
                if p and any(unicodedata.combining(c) for c in unicodedata.normalize('NFD',p)): D[skel(p)][p]+=1
    return D,solto
TOK=re.compile(r'[A-Za-zÀ-ÿı'+MK+r'\-]*['+MK+r'][A-Za-zÀ-ÿı'+MK+r'\-]*')
INV={v:k for k,v in MARK.items()}
def _sub(mk,c):   # multiset mk dentro de c
    c=list(c)
    for m in mk:
        if m in c: c.remove(m)
        else: return None
    return c   # sobras = acentos que o pdftotext largou longe da palavra
def _naive(p):
    """junta cada acento a letra anterior (ou ao 'ı' que vem logo depois): so serve para desempatar entre duas palavras certas"""
    out=[]; i=0; p=list(p)
    while i<len(p):
        c=p[i]
        if c in MARK:
            if i+1<len(p) and p[i+1]=='ı': out.append(unicodedata.normalize('NFC','i'+MARK[c])); i+=2; continue
            if out: out[-1]=unicodedata.normalize('NFC',out[-1]+MARK[c])
            i+=1; continue
        out.append('i' if c=='ı' else c); i+=1
    return out
def _consistente(p,cand):
    n=_naive(p)
    if len(n)!=len(cand): return True
    return all((not unicodedata.combining(unicodedata.normalize('NFD',a)[-1])) or a==b for a,b in zip(n,cand))
def corrige(txt,D):
    """-> (pares {quebrada: certa}, sem_solucao[tokens], sobras[acentos soltos que as palavras trocadas 'consumiram'])"""
    pares={}; ruins=[]; consumidos=[]
    for m in TOK.finditer(txt):
        tok=m.group()
        if re.fullmatch('['+MK+']+',tok): continue   # acento solto sozinho: tratado no fim
        if tok in pares: continue
        out=[]; ok=True; ex=[]
        for p in tok.split('-'):
            if not any(c in MK for c in p): out.append(p); continue
            mk=sorted(MARK[c] for c in p if c in MK)
            cand=[w for w in D.get(skel(p),{}) if _sub(mk,marks(w)) is not None]
            if len({c.lower() for c in cand})>1: cand=[c for c in cand if _consistente(p,c)]
            if len({c.lower() for c in cand})!=1: ok=False; break
            w=cand[0]; ex+=_sub(mk,marks(w))
            if p[:1].isupper(): w=w[:1].upper()+w[1:]
            if p.isupper() and len(p)>1: w=w.upper()
            out.append(w)
        if ok: pares[tok]='-'.join(out); consumidos+=[(tok,ex)]
        else: ruins.append(tok)
    return pares,ruins,consumidos
OVR=[  # leituras conferidas a mao (palavra quebrada em fim de linha, sem a forma certa no dicionario do PDF)
 ("subsisteˆncia","subsistência"),("hegemoˆnicas","hegemônicas"),("Esta´(a˜o)","Está(ão)"),("ha-de´","há-de"),("pos-colonial´","pós-colonial"),
 ("espeta´culos","espetáculos"),("fenoˆmeno","fenômeno"),("fenomenoˆ","fenômeno"),("org´ aos˜","órgãos"),("socios-torcedores´","sócios-torcedores")]
F_=r'(?<![\w'+MK+r'])%s(?!['+r'\w'+MK+r'])'
def aplica(txt,D):
    """texto quebrado -> (texto certo, falhas, ops[(regex, troca)] na ordem em que valem). 1) palavra com o acento colado: a unica forma certa do dicionario
    do PDF; 2) acento solto que o pdftotext largou depois da palavra (ex.: 'Africa.´', 'nao.˜'): cola na palavra anterior se so houver UMA forma certa."""
    ops=[]; t=txt
    for a,b in OVR:
        if a in t: ops.append((re.escape(a),b)); t=t.replace(a,b)
    pares,ruins,cons=corrige(t,D); falhas=list(ruins)
    orc=collections.Counter()
    for tok,ex in cons:
        n=len(re.findall(F_%re.escape(tok),t))
        for e in ex: orc[INV[e]]+=n
    for a in sorted(pares,key=len,reverse=True):
        if re.search(F_%re.escape(a),t): ops.append((F_%re.escape(a),pares[a])); t=re.sub(F_%re.escape(a),lambda m,b=pares[a]:b,t)
    def cola(pre,ac):
        w=re.search(r'([A-Za-zÀ-ÿ]+)([^A-Za-zÀ-ÿ'+MK+r']{0,6})$',pre)
        if not w: return None
        pal,sep=w.group(1),w.group(2); need=sorted(marks(pal)+[MARK[c] for c in ac])
        cand=[c for c in D.get(skel(pal),{}) if marks(c)==need]
        if len({c.lower() for c in cand})!=1: return None
        c=cand[0]
        if pal[:1].isupper(): c=c[:1].upper()+c[1:]
        if pal.isupper() and len(pal)>1: c=c.upper()
        return pre[:w.start()],c,sep,pal
    while True:
        m=re.search(r'(^.*?)(['+MK+']+)',t,re.S)
        if not m: break
        pre,ac=t[:m.start(2)],m.group(2)
        if re.search(r'[A-Za-zÀ-ÿ]$',pre): falhas.append(pre[-15:]+ac); t=pre+t[m.end(2):]; continue
        r=cola(pre,ac)
        if r:
            ini,c,sep,pal=r; ops.append((re.escape(pal+sep+ac),c+sep)); t=ini+c+sep+t[m.end(2):]; continue
        w=re.search(r'([A-Za-zÀ-ÿ]+[^A-Za-zÀ-ÿ'+MK+r']{0,6})$',pre)
        if all(orc[c]>0 for c in ac) and w:   # acento que uma palavra ja trocada deixou solto: sai
            for c in ac: orc[c]-=1
            ops.append((re.escape(w.group(1)+ac),w.group(1))); t=pre+t[m.end(2):]; continue
        falhas.append(pre[-15:]+ac); t=pre+t[m.end(2):]
    return t,falhas,ops

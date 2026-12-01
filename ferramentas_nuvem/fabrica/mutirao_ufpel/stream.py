# Leitura independente da prova UFPEL em ordem de leitura (colunas/bandas), para conferir o pipeline.
# stream(pdf) -> lista de tokens normalizados; numero de questao sozinho na linha vira "§N". segmentos(stream) -> {N: [tokens...]} (uma entrada por ocorrencia)
import pdfplumber,re,unicodedata,collections
def norm(t):
    t=t.replace('\xad','').replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff'); t=unicodedata.normalize('NFKD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r'[a-z0-9]+',t)
def linhas(ws):
    ws=sorted(ws,key=lambda w:(round(w['top']/2.5),w['x0'])); L=[]
    for w in ws:
        if L and abs(L[-1][0]['top']-w['top'])<=2.5: L[-1].append(w)
        else: L.append([w])
    return L
def tipo(l,mid):
    cruza=any(w['x0']<mid-3 and w['x1']>mid+3 for w in l)
    if cruza: return 'F'
    esq=[w for w in l if w['x1']<=mid+3]; dir_=[w for w in l if w['x0']>=mid-3]
    if esq and dir_:
        gap=min(w['x0'] for w in dir_)-max(w['x1'] for w in esq)
        return 'F' if gap<14 else 'T'
    return 'L' if esq else 'R'
def pagina(pg):
    mid=pg.width/2
    ws=[w for w in pg.extract_words(extra_attrs=['size']) if 28<w['top'] and w['bottom']<pg.height-32]
    # numeracao de linhas dos textos (digitos pequenos na margem): fora
    ws=[w for w in ws if not (re.fullmatch(r'\d{1,3}',w['text']) and w['size']<=8.6)]
    Ls=linhas(ws); ts=[tipo(l,mid) for l in Ls]
    bandas=[]; i=0
    while i<len(Ls):
        if ts[i]=='F':
            j=i
            while j<len(Ls) and ts[j]=='F': j+=1
            bandas.append(('F',Ls[i:j])); i=j
        else:
            j=i
            while j<len(Ls) and ts[j]!='F': j+=1
            seg=Ls[i:j]; lados={('E' if w['x0']<mid else 'D') for l in seg for w in l}
            bandas.append(('C' if len(lados)==2 else 'F',seg)); i=j
    out=[]
    for k,seg in bandas:
        if k=='F':
            for l in seg: out.append(sorted(l,key=lambda w:w['x0']))
        else:
            esq=[sorted([w for w in l if w['x0']<mid],key=lambda w:w['x0']) for l in seg]; dir_=[sorted([w for w in l if w['x0']>=mid],key=lambda w:w['x0']) for l in seg]
            out+= [l for l in esq if l]+[l for l in dir_ if l]
    return out
def stream(pdf):
    toks=[]
    with pdfplumber.open(pdf) as pp:
        for i,pg in enumerate(pp.pages):
            if i==0: continue
            for l in pagina(pg):
                tx=[w['text'] for w in l]
                if len(l)==1 and re.fullmatch(r'\d{1,2}\.?',tx[0]) and l[0]['size']>=9: toks.append('§'+tx[0].rstrip('.')); continue
                if re.fullmatch(r'\d{1,2}\.',tx[0]) and l[0]['size']>=9 and len(tx)>2 and l[0].get('size',10)>=9: toks.append('§'+tx[0].rstrip('.')); tx=tx[1:]
                for t in tx: toks+=norm(t)
    return toks
def segmentos(S):
    seg=collections.defaultdict(list); pos=[(i,int(t[1:])) for i,t in enumerate(S) if t.startswith('§')]
    for k,(i,n) in enumerate(pos):
        j=pos[k+1][0] if k+1<len(pos) else len(S); seg[n].append(S[i+1:j])
    return seg

# Leitor de gabarito oficial da PUC-MG (tabelas por disciplina, uma coluna "numero letra" por disciplina; BH: por area).
# Leitura A: pdfplumber (palavras); leitura B: pdftotext -bbox (poppler). As duas acham pares "numero letra" na mesma linha,
# agrupam por coluna (x do numero) e secao (lacuna vertical); colunas da pagina seguinte que CONTINUAM a numeracao (32,33 depois de 31)
# sao juntadas pela ordem. Cada prova escolhe as colunas (SPEC) e a uniao tem de dar 1..N sem repetir nem faltar.
import re,subprocess,sys,json
R="/home/user/extracaoquestoes"
def _pares(words):
    """words: [(x0,top,x1,bottom,text)] -> [(x0,top,num,letra)]"""
    out=[]; ws=sorted(words,key=lambda w:(round((w[1]+w[3])/2),w[0]))
    for a in ws:
        if not re.fullmatch(r"\d{1,2}",a[4]): continue
        cand=[b for b in words if re.fullmatch(r"[A-E]|\*",b[4]) and 0<=b[0]-a[2]<90 and abs((b[1]+b[3])/2-(a[1]+a[3])/2)<3]
        if cand:
            b=min(cand,key=lambda b:b[0]-a[2]); out.append((a[0],(a[1]+a[3])/2,int(a[4]),"anulada" if b[4]=="*" else b[4]))
    return out
def _colunas(pares):
    """pares de UMA pagina -> secoes [[coluna{pares}]] (cada secao: colunas da esquerda p/ direita)"""
    if not pares: return []
    ys=sorted({round(p[1]) for p in pares}); cortes=[0]
    for a,b in zip(ys,ys[1:]):
        if b-a>45: cortes.append((a+b)/2)       # lacuna maior que a altura de uns 3 linhas = nova secao (tabela)
    cortes.append(1e9); secs=[]
    for lo,hi in zip(cortes,cortes[1:]):
        ps=[p for p in pares if lo<=p[1]<hi]
        if not ps: continue
        xs=sorted({round(p[0]) for p in ps}); grupos=[]
        for x in xs:
            if grupos and x-grupos[-1][-1]<=8: grupos[-1].append(x)
            else: grupos.append([x])
        cols=[]
        for g in grupos:
            c={}
            for p in ps:
                if g[0]-1<=round(p[0])<=g[-1]+1:
                    if p[2] in c and c[p[2]]!=p[3]: c[p[2]]="__conflito__"
                    else: c[p[2]]=p[3]
            cols.append(c)
        secs.append(cols)
    return secs
def tabelas(palavras_por_pagina):
    """-> lista de colunas (dict num->letra) na ordem (secao, x), juntando continuacoes de pagina"""
    todas=[]   # secoes
    for ws in palavras_por_pagina:
        for sec in _colunas(_pares(ws)):
            if todas:
                ant=todas[-1]
                if len(ant)==len(sec) and all(min(c)==max(a)+1 for a,c in zip(ant,sec) if a and c):
                    for a,c in zip(ant,sec): a.update(c)
                    continue
            todas.append(sec)
    return [c for sec in todas for c in sec]
def palavras_A(pdf):
    import pdfplumber
    with pdfplumber.open(pdf) as d:
        return [[(w["x0"],w["top"],w["x1"],w["bottom"],w["text"]) for w in pg.extract_words()] for pg in d.pages]
def palavras_B(pdf):
    t=subprocess.run(["pdftotext","-bbox",pdf,"-"],capture_output=True,text=True).stdout
    pgs=[]
    for pg in t.split("<page ")[1:]:
        pgs.append([(float(a),float(b),float(c),float(d),re.sub(r"&amp;","&",x)) for a,b,c,d,x in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',pg)])
    return pgs
# SPEC: pid da prova -> {"gab": [indices das colunas na ordem (secao,x)], "n": total de questoes, "tabela": k (opcional: so a k-esima tabela de n colunas)}
BH=["PT","GEO","HIS","MAT1","MAT2","FIS1","FIS2","BIO1","BIO2","QUI1","QUI2","LE"]
AREA={1:["PT","GEO","HIS","MAT2","FIS1","BIO1","QUI1","LE"],2:["PT","GEO","HIS","MAT1","FIS1","BIO1","QUI1","LE"],
      3:["PT","GEO","HIS","MAT2","FIS2","BIO1","QUI1","LE"],4:["PT","GEO","HIS","MAT1","FIS1","BIO2","QUI2","LE"]}
SPEC={}
for pid,ar in (("P6706",1),("P6707",2),("P6708",3),("P6709",4),("P6717",1),("P6718",2),("P6719",3),("P6720",4)):
    SPEC[pid]={"cols":[BH.index(s) for s in AREA[ar]],"n":50}
SPEC["P6711"]={"tabela":(4,0),"cols":[0,1,2,3],"n":40}           # INT 2013: Caderno 1 = 1a tabela (o PDF traz os cadernos 1 a 4)
for _p in ("P6722","P6724","P6726","P6728"): SPEC[_p]={"cols":[0,1,2,3],"n":40}   # INT 2015: um gabarito por caderno
SPEC["P6713"]={"tabela":(4,1),"cols":[0,1,2,3],"n":70}           # MED 2013: duas tabelas (dois cadernos); a 2a e a do caderno 6 do Drive (conferido pelo conteudo: Q1, Q2, Q44)
SPEC["P6715"]={"cols":[0,1,2,3,4,5],"n":70}; SPEC["P6730"]={"cols":[0,1,2,3,4,5],"n":70}   # MED 2014 e 2015
SPEC["P6734"]={"cols":[0,1,2,3,4,5],"n":50}                       # MED 2023-2
# MED 2021-2: gabarito so em imagem; duas leituras visuais (150 dpi e 70 dpi) identicas
MANUAL={"P6732":"DABACACDBDDCABC"+"ABDDCBCBCA"+"CADBDCABCB"+"CABDB"+"CBBDA"+"DBDAC"}
def _uniao(cols,idx,n):
    g={}
    for i in idx:
        for k,v in cols[i].items():
            if k in g: raise SystemExit(f"numero {k} repetido (colunas {idx})")
            g[k]=v
    if "__conflito__" in g.values(): raise SystemExit("conflito de letra")
    falta=[k for k in range(1,n+1) if k not in g]; extra=[k for k in g if k>n or k<1]
    if falta or extra: raise SystemExit(f"gabarito incompleto: faltam {falta}, sobram {extra}")
    return g
def le(pdf,pid,leitor="A"):
    if pid in MANUAL: return {(k+1,None):v for k,v in enumerate(MANUAL[pid])}
    sp=SPEC[pid]; pw=palavras_A(pdf) if leitor=="A" else palavras_B(pdf)
    cols=tabelas(pw)
    if "tabela" in sp:   # k-esima tabela de ncols colunas (ex.: Caderno 1 entre varios cadernos no mesmo PDF)
        nc,k=sp["tabela"]; cols=cols[k*nc:(k+1)*nc]
    idx=sp["cols"] if "cols" in sp else list(range(len(cols)))
    g=_uniao(cols,idx,sp["n"])
    return {(k,None):v for k,v in g.items()}
if __name__=="__main__":
    pdf,pid=sys.argv[1],sys.argv[2]
    a=le(pdf,pid,"A"); b=le(pdf,pid,"B"); print(len(a),len(b),"IGUAIS" if a==b else "DIFERENTES")
    print("".join(a[(k,None)][0] if a[(k,None)]!='anulada' else '*' for k in sorted(k for k,_ in a)))

def le_pid(pdf,pid,leitor="A"): return le(pdf,pid,leitor)

# FPS (Faculdade Pernambucana de Saude): gabarito oficial = quadro "NN L" em colunas por disciplina (1 pagina por tipo A/B/C, ou 1 tipo).
# Grupo I: Ingles e Espanhol repetem os numeros (a coluna da esquerda no quadro = a 1a do cabecalho). Anulada: "X", "*", "Anulada", "N".
# Leitura A (le): pdftotext -layout, pares "NN L" na ordem do texto. Leitura B (le_b): pdfplumber, cada numero + a letra da mesma linha logo a direita.
# Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
TIPOS_RX=r"(?:TIPO|PROVA)\s*:?\s*([ABC123])\b"
def _paginas(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return t.split("\f")
def _pag_tipo(pdf,tipo):
    pgs=_paginas(pdf); idx=[]
    for i,p in enumerate(pgs):
        m=re.findall(TIPOS_RX,p.upper())
        if not p.strip(): continue
        if tipo is None: idx.append(i)
        elif m and str(tipo).upper() in m and all(x==str(tipo).upper() for x in m): idx.append(i)
    if not idx and tipo is not None and len([p for p in pgs if p.strip()])==1: idx=[0]   # PDF de 1 pagina sem rotulo de tipo
    if not idx: raise SystemExit(f"gab_fps: tipo {tipo} nao achado em {pdf}")
    return idx,pgs
_LET=r"(?:[A-E]|X|\*|[Aa][Nn][Uu][Ll][Aa][Dd][Aa]|[Nn][Uu][Ll][Aa]|N)"
def _idi(ordem_ing_primeiro,dups):
    return ("inglês","espanhol") if ordem_ing_primeiro else ("espanhol","inglês")
def le(pdf,tipo=None):
    idx,pgs=_pag_tipo(pdf,tipo); por={}; ing_primeiro=True
    for i in idx:
        t=pgs[i]
        h=re.search(r"(?i)ingl[êe]s.*?espanhol",t,re.S); h2=re.search(r"(?i)espanhol.*?ingl[êe]s",t,re.S)
        if h and h2: ing_primeiro=h.start()<h2.start()
        for L in t.split("\n"):
            for m in re.finditer(r"(?<![\d/.])(\d{1,2})\s+("+_LET+r")(?![A-Za-z\d/])",L.replace("**"," ")):
                por.setdefault(int(m.group(1)),[]).append(m.group(2))
    return _fim(por,ing_primeiro)
def _v(x): return "anulada" if x.upper() in ("X","*","ANULADA","NULA","N") else x
def _fim(por,ing_primeiro):
    g={}
    for n,v in por.items():
        v=[_v(x) for x in v]
        if len(v)==1: g[(n,None)]=v[0]
        elif len(v)==2:
            a,b=("inglês","espanhol") if ing_primeiro else ("espanhol","inglês"); g[(n,a)]=v[0]; g[(n,b)]=v[1]
        else: raise SystemExit(f"gab_fps: numero {n} aparece {len(v)}x")
    return g
def le_b(pdf,tipo=None):
    # leitura B: caixas de palavras do poppler (pdftotext -bbox): cada numero + a letra da mesma linha logo a direita (nao depende das linhas do -layout)
    import html
    idx,pgs=_pag_tipo(pdf,tipo); por={}; ing_primeiro=True
    for i in idx:
        x=subprocess.run(["pdftotext","-bbox","-f",str(i+1),"-l",str(i+1),pdf,"-"],capture_output=True,text=True).stdout
        ws=[dict(x0=float(a),y0=float(b),x1=float(c),y1=float(d),text=html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',x)]
        tx=" ".join(w["text"] for w in ws).lower(); a=tx.find("ingl"); b=tx.find("espanhol")
        if a>=0 and b>=0: ing_primeiro=a<b
        nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]; lets=[w for w in ws if re.fullmatch(_LET,w["text"].rstrip("*"))]
        cand=[]
        for n in nums:
            cy=(n["y0"]+n["y1"])/2
            c=[l for l in lets if abs((l["y0"]+l["y1"])/2-cy)<6 and 0<=l["x0"]-n["x1"]<100 and not [o for o in nums if o is not n and abs((o["y0"]+o["y1"])/2-cy)<6 and n["x1"]<o["x0"]<l["x0"]]]
            if c: cand.append((round(cy/4),n["x0"],int(n["text"]),min(c,key=lambda l:l["x0"])["text"].rstrip("*")))
        for _,_,n,l in sorted(cand): por.setdefault(n,[]).append(l)
    return _fim(por,ing_primeiro)
if __name__=="__main__":
    import sys,json
    pdf=sys.argv[1]; tipo=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!="-" else None
    a=le(pdf,tipo); b=le_b(pdf,tipo); ks=sorted({k[0] for k in a})
    print(pdf[-60:],"tipo",tipo,"chaves",len(a),"numeros",ks[0],"-",ks[-1],"buracos",[n for n in range(ks[0],ks[-1]+1) if n not in ks],"A==B",a==b,
          "dif",sorted(set(a.items())^set(b.items()))[:6],"anuladas",[k for k,v in a.items() if v=="anulada"],"dup",sorted(k[0] for k in a if k[1]))

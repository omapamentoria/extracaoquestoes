# Gabarito oficial da UFPEL (PAVE, 3 etapas). Um PDF de gabarito pode trazer as 3 etapas (secoes por titulo) ou uma so.
# le(pdf,pid) -> {(numero,None): letra|'anulada'}  (leitura A: pdftotext -layout)   le_b = leitura B independente (pdftotext modo raw, fluxo de tokens)
# ETAPA[pid] = (indice da etapa no PDF de gabarito, 1..3 ou None se o PDF tem so uma)
import re,subprocess
ETAPA={"P8834":1,"P8835":2,"P8836":3,"P8837":1,"P8838":2,"P8839":3,"P8842":None,"P8844":None,"P8850":None,
       "P8847":1,"P8845":2,"P8846":3,"P8852":3,"P8851":1,"P8854":2}
HEAD={"P8833":[r"PRIMEIRA ETAPA",r"SEGUNDA ETAPA",r"TERCEIRA ETAPA"],
      "P8840":[r"ETAPA 1\s*-",r"ETAPA 2\s*-",r"TERCEIRA ETAPA"],
      "P8848":[r"ETAPA\s*[-–]\s*1\b",r"ETAPA\s*[-–]\s*2\b",r"ETAPA\s*[-–]\s*3\b"]}
COLS={"P8853":3}   # tabelas lado a lado: 3 pares por linha (etapa 1 | 2 | 3)
LET=r"(ANULADA|Anulada|anulada|[A-E]|\*)"
def _v(x): return "anulada" if x=="*" or x.lower()=="anulada" else x
def txt(pdf,raw=False): return subprocess.run(["pdftotext"]+([] if raw else ["-layout"])+[pdf,"-"],capture_output=True,text=True).stdout
def _secoes(t,gpid):
    hs=HEAD.get(gpid)
    if not hs: return [t]
    pos=[]
    for h in hs:
        m=re.search(h,t)
        if not m: raise SystemExit(f"{gpid}: titulo {h} nao achado")
        pos.append(m.start())
    pos.append(len(t)); return [t[pos[i]:pos[i+1]] for i in range(len(hs))]
def _pares_linha(t):
    out=[]
    for L in t.split("\n"):
        out.append(re.findall(r"(?<![\w/.,-])(\d{1,2})\s+"+LET+r"(?![\w/])",L))
    return out
def _tab(pares):
    d={}
    for n,l in pares:
        n=int(n)
        if n in d: continue            # 1a ocorrencia (rodape/aviso repetido nao entra)
        d[n]=_v(l)
    return d
def le(pdf,pid,gpid=None,raw=False):
    from catalogo import CAT
    gpid=gpid or (CAT[pid]["gabarito_ids"] or "").split()[0]; et=ETAPA[pid]; t=txt(pdf,raw)
    if gpid in COLS:
        k=COLS[gpid]; d={}
        if raw: raise SystemExit("raw nao serve para colunas")
        for ps in _pares_linha(t):
            if len(ps)==k:
                n,l=ps[et-1]; d.setdefault(int(n),_v(l))
        return {(n,None):v for n,v in d.items()}
    secs=_secoes(t,gpid); sec=secs[(et or 1)-1]
    if raw: pares=re.findall(r"(?<![\w/.,-])(\d{1,2})\s+"+LET+r"(?![\w/])",sec)
    else: pares=[p for ps in _pares_linha(sec) for p in ps]
    return {(n,None):v for n,v in _tab(pares).items()}
def le_b(pdf,pid,gpid=None):
    from catalogo import CAT
    gpid=gpid or (CAT[pid]["gabarito_ids"] or "").split()[0]
    if gpid in COLS:   # B para colunas: pdfplumber, coluna por posicao x
        import pdfplumber
        et=ETAPA[pid]; d={}
        with pdfplumber.open(pdf) as pp:
            for pg in pp.pages:
                ws=pg.extract_words(); xs=sorted({round(w["x0"]) for w in ws if re.fullmatch(r"\d{1,2}",w["text"])})
                nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]
                if not nums: continue
                W=pg.width; col=lambda w:min(2,int(w["x0"]/(W/3)))
                for w in ws:
                    if re.fullmatch(LET,w["text"]) and col(w)==et-1:
                        c=[n for n in nums if abs(n["top"]-w["top"])<3 and n["x1"]<=w["x0"]+1 and col(n)==et-1]
                        if c: n=max(c,key=lambda n:n["x1"]); d.setdefault(int(n["text"]),_v(w["text"]))
        return {(n,None):v for n,v in d.items()}
    try: r=le(pdf,pid,gpid,raw=True)
    except SystemExit: r={}
    if len(r)>=20 and sorted(k[0] for k in r)==list(range(1,len(r)+1)): return r
    # raw embaralhou (tabela vertical ou 2 colunas): pdfplumber, pares numero+letra na mesma linha, so nas paginas da secao
    import pdfplumber
    hs=HEAD.get(gpid); et=ETAPA[pid]; d={}
    with pdfplumber.open(pdf) as pp:
        for i,pg in enumerate(pp.pages):
            if hs and not re.search(hs[(et or 1)-1],txt_pag(pdf,i+1)): continue
            ws=pg.extract_words(); nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]
            for w in ws:
                if re.fullmatch(LET,w["text"]):
                    c=[n for n in nums if abs(n["top"]-w["top"])<3 and n["x1"]<=w["x0"]+1 and w["x0"]-n["x1"]<150]
                    if c: n=max(c,key=lambda n:n["x1"]); d.setdefault(int(n["text"]),_v(w["text"]))
    return {(n,None):v for n,v in d.items()}
def txt_pag(pdf,i): return subprocess.run(["pdftotext","-f",str(i),"-l",str(i),pdf,"-"],capture_output=True,text=True).stdout

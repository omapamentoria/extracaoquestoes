# Leitor de gabarito (preliminar, tratado como oficial) da UFG 2026+: grade "01 02 03 04" com as letras na linha de baixo.
# Matutino: 3 secoes de lingua (INGLES/ESPANHOL/FRANCES); Q1-6 mudam por lingua, Q7-24 iguais. Vespertino: 25-96 sem lingua.
# Chaves: (n,idioma) para Q<=6 do matutino, (n,None) para o resto. Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber).
import re,sys,subprocess
LANG={"INGL":"inglês","ESPA":"espanhol","FRAN":"francês"}
def _lang(t):
    m=re.search(r"(?i)op[çc][ãa]o\s+(ingl|espa|fran)",t)
    return LANG[m.group(1).upper()] if m else None
def _grava(g,conf,n,v,lang,matutino):
    k=(n,lang) if (matutino and lang and n<=6) else (n,None)
    if k in g and g[k]!=v: conf.append((k,g[k],v))
    g.setdefault(k,v)
def le(pdf,cor=None,conf=None):
    conf=conf if conf is not None else []
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n")
    matutino=bool(re.search(r"(?i)MATUTINO","\n".join(t))); g={}; lang=None
    L=[l for l in t if l.strip()]
    for i,l in enumerate(L):
        # o titulo da lingua pode vir em 1 ou 2 linhas ("... OPÇÃO INGLÊS"); olha o texto de cima para baixo
        txt=l
        if re.search(r"(?i)op[çc][ãa]o",l) : lang=_lang(l) or lang
        elif re.search(r"(?i)TECNOLOGIAS",l) and i+0>=0: pass
        nums=re.findall(r"\b\d{2}\b",l)
        if len(nums)>=3 and not re.search(r"[A-Za-zÀ-ú]",l) and i+1<len(L):
            toks=re.findall(r"[A-E]",L[i+1])
            if len(toks)==len(nums) and not re.search(r"\d",L[i+1]):
                for n,v in zip(nums,toks): _grava(g,conf,int(n),v,lang,matutino)
    return g
def le_b(pdf,cor=None,conf=None):
    import pdfplumber
    conf=conf if conf is not None else []; g={}; lang=None
    with pdfplumber.open(pdf) as p:
        full=" ".join((pg.extract_text() or "") for pg in p.pages); matutino=bool(re.search(r"(?i)MATUTINO",full))
        for pg in p.pages:
            W=pg.extract_words()
            marks=[]   # (top, lingua) de cada "OPÇÃO <lingua>"
            for i,w in enumerate(W):
                if re.fullmatch(r"(?i)op[çc][ãa]o",w["text"]) and i+1<len(W):
                    lg=_lang("opção "+W[i+1]["text"])
                    if lg: marks.append((w["top"],lg))
            nums=sorted([w for w in W if re.fullmatch(r"\d{2}",w["text"])],key=lambda w:(w["top"],w["x0"]))
            for n in nums:
                cand=[w for w in W if re.fullmatch(r"[A-E]",w["text"]) and 3<w["top"]-n["top"]<40 and abs((w["x0"]+w["x1"])/2-(n["x0"]+n["x1"])/2)<25]
                if not cand: continue
                c=min(cand,key=lambda w:(w["top"]-n["top"])+abs((w["x0"]+w["x1"])/2-(n["x0"]+n["x1"])/2))
                for tp,lg in marks:
                    if tp<n["top"]: lang=lg
                _grava(g,conf,int(n["text"]),c["text"],lang,matutino)
    return g
if __name__=="__main__":
    for f in (le,le_b):
        c=[]; g=f(sys.argv[1],None,c); print(f.__name__,len(g),"conflitos",c); print({f"{k[0]}{(k[1] or '')[:2]}":v for k,v in sorted(g.items(),key=lambda x:(x[0][0],x[0][1] or ''))})

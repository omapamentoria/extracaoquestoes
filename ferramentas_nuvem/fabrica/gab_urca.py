# URCA (Processo Seletivo Unificado): gabarito em 1 pagina; sob o titulo de cada materia vem uma linha de numeros e, logo abaixo, a linha de letras
# ("Nula"/"Anulada" = anulada). Dia 2: 46-60 repetem em ESPANHOL e INGLES (o titulo da lingua vem antes). 2020.2: um unico PDF com os 2 dias.
# Leitura A (le): pdftotext -layout, linha de numeros + linha de letras por posicao. Leitura B (le_b): pdfplumber, cada numero + a letra abaixo (mesmo x).
# Devolve {(numero, idioma|None): letra|"anulada"}; idioma so em numero repetido. dia=1|2 recorta o bloco "DIA 06/07 DE FEVEREIRO" de 2020.
import re,subprocess
LET=r"ANULAD[AO]|NULA|[A-E]"
def _v(x): return "anulada" if x.upper().startswith(("ANUL","NULA")) else x
def _idi(L):
    u=L.upper()
    if "ESPANHOL" in u: return "espanhol"
    if "INGL" in u: return "inglês"
    return None
def _recorta(linhas,dia):
    if dia is None: return linhas
    ini=None
    for i,l in enumerate(linhas):
        m=re.search(r"PROVAS?\s+DIA\s+(\d+)\s+DE",l.upper())
        if m: 
            d=1 if ini is None else 2
            if ini is None: ini=[]
            ini.append(i)
    if not ini: return linhas
    if dia==1: return linhas[ini[0]:ini[1]] if len(ini)>1 else linhas[ini[0]:]
    return linhas[ini[1]:] if len(ini)>1 else []
def le(pdf,dia=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n")
    t=_recorta(t,dia); g={}; idi=None
    for i,l in enumerate(t):
        if re.search(r"[A-Za-zÀ-ú]{4}",l) and not re.fullmatch(r"\s*(?:(?:%s)\s*)+"%LET,l,re.I):
            u=_idi(l)
            if u or "ESTRANGEIRA" in l.upper() or "HIST" in l.upper() or "GEOGRAF" in l.upper() or "PORTUG" in l.upper() or "F[ÍI]SICA" in l.upper() or re.search("F[ÍI]SICA|MATEM|QU[ÍI]MICA|BIOLOG",l.upper()): idi=u
        ns=list(re.finditer(r"(?<!\d)\d{1,2}(?!\d)",l))
        if len(ns)<4 or re.search(r"[A-Za-z]{3}",l): continue
        j=i+1
        while j<len(t) and not t[j].strip(): j+=1
        if j>=len(t): continue
        ls=[m.group() for m in re.finditer(r"(?<![A-Za-z])(?:%s)(?![A-Za-z])"%LET,t[j],re.I)]
        if len(ls)!=len(ns): raise SystemExit(f"URCA gab A: linha {i}: {len(ns)} numeros e {len(ls)} letras")
        for m,x in zip(ns,ls):
            n_=int(m.group()); n_+=15 if (idi and 31<=n_<=45) else 0   # 2022.1 dia 2: bloco ESPANHOL numerado 31-45 por erro do PDF (sao as 46-60 da lingua)
            k=(n_,idi if n_>=46 and idi else None); 
            if k in g: raise SystemExit(f"URCA gab A: {k} repetido")
            g[k]=_v(x.upper() if len(x)==1 else x)
    return g
def le_b(pdf,dia=None):
    import pdfplumber
    pg=pdfplumber.open(pdf).pages[0]; ws=pg.extract_words(); g={}
    cab=[(w["top"],_idi(w["text"])) for w in ws if _idi(w["text"])]
    nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]; let=[w for w in ws if re.fullmatch(LET,w["text"],re.I)]
    if dia is not None:   # 2020.2: dois dias na mesma pagina; separa pelo titulo "DIA 07"
        tops=[w["top"] for w in ws if w["text"].upper()=="DIA" ]
        dd=sorted(w["top"] for w in ws if w["text"].upper()=="PROVAS")
        if len(dd)>1: nums=[w for w in nums if (w["top"]<dd[1])==(dia==1) and w["top"]>dd[0]-1]; let=[w for w in let if (w["top"]<dd[1])==(dia==1) and w["top"]>dd[0]-1]; cab=[c for c in cab if (c[0]<dd[1])==(dia==1)]
    for n in sorted(nums,key=lambda w:w["top"]):
        c=[l for l in let if 3<l["top"]-n["top"]<30 and abs((l["x0"]+l["x1"])/2-(n["x0"]+n["x1"])/2)<10]
        if len(c)!=1: continue
        k=int(n["text"]); acima=[x for x in cab if x[0]<n["top"]]; idi=acima[-1][1] if (k>=31 and acima) else None
        if idi and 31<=k<=45: k+=15
        if k<46: idi=None
        if (k,idi) in g: raise SystemExit(f"URCA gab B: {(k,idi)} repetido")
        g[(k,idi)]=_v(c[0]["text"].upper() if len(c[0]["text"])==1 else c[0]["text"])
    return g
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        dia=None
        if "@" in p: p,dia=p.split("@"); dia=int(dia)
        a=le(p,dia); b=le_b(p,dia); print(p[-60:],dia,len(a),a==b,sorted(set(a.items())^set(b.items()))[:6],sorted({k[0] for k in a})[0],max(k[0] for k in a),sum(1 for v in a.values() if v=="anulada"))

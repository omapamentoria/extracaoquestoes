#!/usr/bin/env python3
# Gabarito oficial PUC-RS 2020 (Caderno Azul): tabelas "N L"; 1-10 = Espanhol e Ingles lado a lado, 11-50 unicas. 60 chaves: N-ESP, N-ING, N.
import re,subprocess,sys
PAR=re.compile(r"(?<![\d])(\d{1,2})\s+([A-D])(?![\w])")
def _linhas(ls):
    g={}
    for L in ls:
        k=0
        for m in PAR.finditer(L):
            n=int(m.group(1)); v=m.group(2)
            if n<=10 and k<2: ch=f"{n}-{'ESP' if k==0 else 'ING'}"; k+=1
            else: ch=str(n)
            g[ch]=v
    return g
def le_A(pdf): return _linhas(subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n"))
def le_B(pdf):
    import pdfplumber; ls=[]
    with pdfplumber.open(pdf) as P:
        for pg in P.pages:
            rows={}
            for w in pg.extract_words(): rows.setdefault(round(w["top"]/3),[]).append(w)
            for k in sorted(rows): ls.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return _linhas(ls)
if __name__=="__main__":
    a=le_A(sys.argv[1]); b=le_B(sys.argv[1]); print(len(a),len(b),"IGUAL" if a==b else "DIFERENTE"); 
    if a!=b: print({k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})

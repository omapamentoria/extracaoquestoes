#!/usr/bin/env python3
# UNIFEV Medicina: gabarito oficial da prova objetiva. Devolve {(numero, None): letra|"anulada"}.
#  2024 (Prova II, 40 questoes): linhas "N - L" (gabarito "VERSAO 3", mesmo codigo UFEV2301 do caderno).
#  2025 (caderno TIPO 1): tabelas por TIPO, numeros 09..48 (as 8 primeiras questoes sao dissertativas); usa so o TIPO 1.
# Leitura A = pdftotext -layout; leitura B = pdfplumber (palavras). As duas tem que bater.
import re,subprocess
def _txt_a(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def _txt_b(pdf):
    import pdfplumber; L=[]
    with pdfplumber.open(pdf) as d:
        for pg in d.pages:
            rows={}
            for w in pg.extract_words(): rows.setdefault(round(w["top"]/4),[]).append(w)
            for k in sorted(rows): L.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return "\n".join(L)
def _parse(t):
    g={}
    m=re.findall(r"(\d{1,2})\s*-\s*([A-E])\b",t)
    if len(m)>=40 and "TIPO" not in t.upper():   # 2024
        for n,l in m: g[(int(n),None)]=l
        return g
    blk=re.split(r"TIPO\s*(\d)",t)           # 2025: [pre, '1', texto1, '2', texto2, ...]
    for i in range(1,len(blk),2):
        if blk[i]!="1": continue
        nums=None
        for L in blk[i+1].split("\n"):
            s=L.split()
            if s and all(re.fullmatch(r"\d{2}",x) for x in s): nums=[int(x) for x in s]
            elif nums and s and all(re.fullmatch(r"[A-EN]",x) for x in s) and len(s)==len(nums):
                for n,l in zip(nums,s): g[(n,None)]=("anulada" if l=="N" else l)
                nums=None
        break
    return g
def le(pdf,cor=None,*a,**k):
    g=_parse(_txt_a(pdf))
    if len(g)<40: raise SystemExit("UNIFEV: gabarito incompleto")
    return g
def le_b(pdf,cor=None,*a,**k): return _parse(_txt_b(pdf))
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); print(p,len(a),len(b),"iguais" if a==b else "DIFERENTES"); print(sorted(a.items())[:5])

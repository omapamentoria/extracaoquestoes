#!/usr/bin/env python3
# UNAERP (2021-1 a 2023-1): gabarito oficial em tabelas "Tipo 01..05" (colunas por materia, numeros 1-60 seguidos).
# O caderno do Drive traz o numero do Tipo na capa (circulo): TIPO abaixo (lido na capa, imagem).
# Leitura A (pdftotext -layout) e leitura B (pdfplumber). Devolve {(numero, None): letra|"anulada"}.
import re,subprocess,sys
TIPO={"P7168":5,"P7171":5,"P7169":1,"P7173":1}   # 2021-1 outros cursos; 2022-1 exceto Medicina; 2022-2 Medicina; 2022-1 Medicina
PAR=re.compile(r"(?<![\w/])(\d{1,2})\s+(anulada|[A-E])(?![\w/])")
def _tab(linhas,tipo):
    cur=None; g={}
    for L in linhas:
        m=re.search(r"\bTipo\s+0?(\d)\b",L)
        if m: cur=int(m.group(1)); continue
        if cur==tipo:
            for n,l in PAR.findall(L):
                n=int(n)
                if 1<=n<=60: g[(n,None)]=l
    return g
def le(pdf,cor=None,pid=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _tab(t.split("\n"),TIPO[pid] if pid else int(cor))
def le_b(pdf,cor=None,pid=None):
    import pdfplumber; L=[]
    with pdfplumber.open(pdf) as d:
        for pg in d.pages:
            rows={}
            for w in pg.extract_words(): rows.setdefault(round(w["top"]/3),[]).append(w)
            for k in sorted(rows): L.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return _tab(L,TIPO[pid] if pid else int(cor))
if __name__=="__main__":
    a=le(sys.argv[1],None,None) if False else None
    for tp in range(1,6):
        import functools
        x=_tab(subprocess.run(["pdftotext","-layout",sys.argv[1],"-"],capture_output=True,text=True).stdout.split("\n"),tp)
        print(tp,len(x))

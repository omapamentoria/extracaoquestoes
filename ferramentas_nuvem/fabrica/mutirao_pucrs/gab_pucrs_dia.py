#!/usr/bin/env python3
# Gabarito PUC-RS de UM dia (impressao da pagina vestibular.pucrs.br/prova/<edicao>/, 2016 inverno e 2017 verao): 5 colunas "N - L";
# no 2o dia, secoes "Questoes da prova de lingua espanhola/inglesa" (51-60). Leitura A: pdftotext -layout; B: pdfplumber (linhas pelo y). Tem de dar IGUAL.
import re,subprocess,sys
PAR=re.compile(r"(?<![\d])(\d{1,2})\s*[-–]\s*([A-E])\b")
def _linhas(ls):
    g={}; sec=None
    for L in ls:
        low=L.lower()
        if "espanhola" in low and "literatura" not in low: sec="espanhol"
        elif "inglesa" in low and "literatura" not in low: sec="inglês"
        for m in PAR.finditer(L):
            n=int(m.group(1)); g[(sec if n>=51 else None,n)]=m.group(2)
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
    a=le_A(sys.argv[1]); b=le_B(sys.argv[1]); print(len(a),len(b),"IGUAL" if a==b else "DIFERENTE")

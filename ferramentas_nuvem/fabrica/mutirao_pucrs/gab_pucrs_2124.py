#!/usr/bin/env python3
# Leitor do gabarito oficial PUC-RS 2021-2024 (Medicina): tabela de 8 colunas por linha: Espanhol(1-10) | Ingles(1-10) | 11-20 | ... | 61-70.
# Leitura A: pdftotext -layout. Leitura B: pdfplumber (linhas pelo y). Os pares da mesma linha com numero <=10: o 1o e Espanhol, o 2o Ingles.
# Saida: {chave: letra|"anulada"}, chave "N" ou "N-ESP"/"N-ING".
import re,subprocess,sys
PAR=re.compile(r"(?<![\d])(\d{1,2})\s*[–-]\s*([A-E]|[Aa][Nn][Uu][Ll][Aa][Dd][Aa])\b")
def _linhas(ls):
    g={}
    for L in ls:
        pares=[(int(m.group(1)),m.group(2).upper()) for m in PAR.finditer(L)]
        k=0
        for n,v in pares:
            if n<=10 and k<2: ch=f"{n}-{'ESP' if k==0 else 'ING'}"; k+=1
            else: ch=str(n)
            g[ch]="anulada" if v=="ANULADA" else v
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
    if a!=b: print({k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})

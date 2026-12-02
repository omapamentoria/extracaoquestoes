# Anhembi Morumbi 2023.1 (Consultec, 15/01/2023): gabarito definitivo em colunas "N. L" (L = letra, "A*" = alteracao de gabarito, "Anulada").
# Leitura A: pdftotext -layout + regex. Leitura B: pdfplumber (palavras: numero com ponto seguido da resposta na mesma linha).
import re,subprocess
def le(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g={}
    for n,v in re.findall(r"(?<!\d)(\d{1,2})\.\s+(Anulada|[A-E])\*?(?=\s|$)",t): g[(int(n),None)]="anulada" if v=="Anulada" else v
    return g
def le_b(pdf):
    import pdfplumber
    g={}
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(keep_blank_chars=False)
        for w in ws:
            m=re.fullmatch(r"(\d{1,2})\.",w["text"])
            if not m: continue
            cand=[x for x in ws if abs(x["top"]-w["top"])<3 and x["x0"]>w["x1"] and x["x0"]-w["x1"]<80]
            if not cand: continue
            c=min(cand,key=lambda x:x["x0"]); v=c["text"].rstrip("*")
            if v in "ABCDE" and len(v)==1 or v=="Anulada": g[(int(m.group(1)),None)]="anulada" if v=="Anulada" else v
    return g
if __name__=="__main__":
    import sys; a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),a==b); print(sorted(a.items())[:5],[k for k,v in a.items() if v=="anulada"])

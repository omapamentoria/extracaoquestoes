# UFGD: gabarito "N – Inglês X", "N – Espanhol X", "N X" (X = Anulada em 2021). Duas leituras: le (pdftotext) e le_b (pdfplumber).
# Devolve {(numero, idioma|None): letra|"anulada"}
import re,subprocess
TOK=re.compile(r"(?<![\d–-])(\d{1,2})(?:\s*[–-]\s*(Inglês|Espanhol))?\s+([A-EX])(?=\s|$)")
def _monta(linhas):
    g={}
    for l in linhas:
        m=TOK.fullmatch(l.strip())
        if not m: continue
        n,i,a=m.groups(); n=int(n)
        if not 1<=n<=60: continue
        g[(n,i.lower() if i else None)]="anulada" if a=="X" else a
    return g
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _monta(t.splitlines())
def le_b(pdf,cor=None):
    import pdfplumber
    L=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=sorted(pg.extract_words(),key=lambda w:(round(w["top"]/4),w["x0"])); cur=None;ln=[]
        for w in ws:
            k=round(w["top"]/4)
            if k!=cur:
                if ln:L.append(" ".join(ln))
                ln=[];cur=k
            ln.append(w["text"])
        if ln:L.append(" ".join(ln))
    return _monta(L)
if __name__=="__main__":
    import sys; a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),a==b,[k for k in set(a)^set(b)][:5],[k for k in a if k in b and a[k]!=b[k]])

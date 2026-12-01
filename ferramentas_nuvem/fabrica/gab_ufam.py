# UFAM (COMPEC): gabarito em 2 colunas "NN. L"; na língua estrangeira a linha traz 3 letras (Inglês, Espanhol, Francês). "ANULADA" = anulada.
# Duas leituras independentes: le (pdftotext -layout, regex) e le_b (pdfplumber, fila de palavras). Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
IDI=("inglês","espanhol","francês")
TOK=re.compile(r"(?<![\d.])(\d{2})\.\s+(ANULADA|[A-E])\b(?:\s+([A-E])\s+([A-E])\b)?")
def _monta(toks):
    g={}
    for n,a,b,c in toks:
        n=int(n); f=lambda v:"anulada" if v=="ANULADA" else v
        if b: g[(n,"inglês")]=f(a); g[(n,"espanhol")]=b; g[(n,"francês")]=c
        else: g[(n,None)]=f(a)
    return g
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _monta([m.groups() for m in TOK.finditer(t)])
def le_b(pdf,cor=None):
    import pdfplumber
    txt=" ".join(" ".join(w["text"] for w in sorted(pg.extract_words(),key=lambda w:(round(w["top"]/3),w["x0"]))) for pg in pdfplumber.open(pdf).pages)
    # a ordem por linha mistura as colunas: reagrupa por palavra, pegando "NN." e a(s) letra(s) logo depois na ordem de leitura por linha
    return _monta([m.groups() for m in TOK.finditer(txt)])
if __name__=="__main__":
    import sys; a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),a==b, sorted(a.items())[:3])

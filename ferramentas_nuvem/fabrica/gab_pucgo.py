# PUC-GO (vestibular/medicina): gabarito oficial em tabela "N - DISCIPLINA  LETRA" (prova TIPO 1). Duas leituras independentes
# (pdftotext -layout e pdfplumber) que tem de dar igual. Devolve {numero: (letra, disciplina)}.
import re,subprocess
PAT=re.compile(r"(?<!\d)(\d{1,2})\s*[-–]\s*(FIS|[A-Z])\s+([A-E])(?![A-Za-z])")
def _pares(t):
    g={}
    for n,d,l in PAT.findall(t): g.setdefault(int(n),(l,d))
    return g
def le(pdf):
    return _pares(subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout)
def le_b(pdf):
    import pdfplumber
    t="\n".join((p.extract_text() or "") for p in pdfplumber.open(pdf).pages)
    return _pares(t)
if __name__=="__main__":
    import sys
    a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),a==b,sorted(set(range(1,61))-set(a)))

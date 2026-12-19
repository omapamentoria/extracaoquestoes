# FATEC 2025.1: gabarito oficial com duas tabelas ("PROVA TIPO A" e "PROVA TIPO B", formato "01: C"); o caderno do Drive é o TIPO A.
# Duas leituras independentes: le (pdftotext -layout) grava; le_b (pdfplumber) só confere.
import re,subprocess
def _tipoA(txt):
    i=re.search(r"PROVA\s+TIPO\s+A",txt); j=re.search(r"PROVA\s+TIPO\s+B",txt)
    if not i or not j: raise SystemExit("gabarito FATEC: tabelas tipo A/B não achadas")
    return txt[i.end():j.start()]
def _toks(txt): return {(int(n),None):l for n,l in re.findall(r"(?<!\d)(\d{2}):\s*([A-E])\b",txt)}
def le(pdf,cor=None):
    return _toks(_tipoA(subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout))
def le_b(pdf):
    import pdfplumber
    with pdfplumber.open(pdf) as p: txt="\n".join((pg.extract_text() or "") for pg in p.pages)
    return _toks(_tipoA(txt))

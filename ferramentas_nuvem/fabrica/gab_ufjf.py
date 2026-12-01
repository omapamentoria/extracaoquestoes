# Leitor de gabarito oficial da UFJF (PISM): linhas de numeros 01..10 / 11..20 e, logo abaixo, as letras.
# "D/E" (duas letras) e "ANULADA" = anulada. Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber, por posicao).
import re,sys,json,subprocess
def _v(x):
    x=x.strip().upper()
    return "anulada" if ("/" in x or x.startswith("ANUL") or x in ("*","N")) else x
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n")
    g={}; L=[l for l in t if l.strip()]
    for i,l in enumerate(L):
        nums=re.findall(r"\b\d{2}\b",l)
        if len(nums)>=5 and not re.search(r"[A-Za-zÀ-ú]",l) and i+1<len(L):
            toks=re.findall(r"ANULADA|Anulada|[A-E](?:\s*/\s*[A-E])?|\*",L[i+1])
            if len(toks)==len(nums):
                for n,v in zip(nums,toks): g.setdefault((int(n),None),_v(v))
    return g
def le_b(pdf,cor=None):
    import pdfplumber
    g={}
    with pdfplumber.open(pdf) as p:
        for pg in p.pages:
            W=pg.extract_words(keep_blank_chars=False,use_text_flow=False)
            nums=[w for w in W if re.fullmatch(r"\d{2}",w["text"])]
            for n in nums:
                cand=[w for w in W if w["top"]>n["top"]+3 and w["top"]<n["top"]+40 and re.fullmatch(r"[A-E]|[A-E]/[A-E]|ANULADA|Anulada",w["text"]) and abs((w["x0"]+w["x1"])/2-(n["x0"]+n["x1"])/2)<30]
                if cand:
                    c=min(cand,key=lambda w:abs((w["x0"]+w["x1"])/2-(n["x0"]+n["x1"])/2)+w["top"]-n["top"]); g.setdefault((int(n["text"]),None),_v(c["text"]))
    return g
if __name__=="__main__":
    for f in (le,le_b): print(f.__name__,{k[0]:v for k,v in sorted(f(sys.argv[1]).items())})

# UFLA/PAS: gabarito em tabela de duas colunas ("QUESTÃO RESPOSTA"); na língua estrangeira a linha traz 2 letras (Inglês, Espanhol).
# "ANULADA" = anulada. Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber). Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
TOK=re.compile(r"(?<![\d.])(\d{1,2})[ \t]+(ANULADA|[A-E])\b(?:[ \t]+(ANULADA|[A-E])\b)?")
def _monta(toks,lang):
    g={}; f=lambda v:"anulada" if v=="ANULADA" else v
    for n,a,b in toks:
        n=int(n)
        if b and n in lang: g[(n,"inglês")]=f(a); g[(n,"espanhol")]=f(b)
        elif (n,None) not in g and (n,"inglês") not in g: g[(n,None)]=f(a)
    return g
def _lang(t): return set(range(23,31)) if "Inglês" in t else set(range(46,51))
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _monta([m.groups() for m in TOK.finditer(t)],_lang(t))
def le_b(pdf,cor=None):
    # leitura B: pdfplumber, pelas posicoes das palavras (numero da questao + letras na mesma linha, a direita dele)
    import pdfplumber
    toks=[]; t_all=""
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); t_all+=" ".join(w["text"] for w in ws)+" "
        for w in ws:
            if re.fullmatch(r"\d{1,2}",w["text"]): 
                lin=sorted([v for v in ws if abs(v["top"]-w["top"])<3 and v["x0"]>w["x0"]],key=lambda v:v["x0"])
                outros=[v for v in ws if abs(v["top"]-w["top"])<3 and v["x0"]>w["x0"] and re.fullmatch(r"\d{1,2}",v["text"])]
                lim=min([v["x0"] for v in outros]+[1e9])
                L=[v["text"] for v in lin if v["x0"]<lim and re.fullmatch(r"ANULADA|[A-E]",v["text"])]
                if L: toks.append((w["text"],L[0],L[1] if len(L)>1 else None))
    return _monta(toks,set(range(23,31)) if "Inglês" in t_all else set(range(46,51)))
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); print(p,len(a),a==b,[k for k in set(a)|set(b) if a.get(k)!=b.get(k)][:5],[n for n in range(1,61) if not any(k[0]==n for k in a)])

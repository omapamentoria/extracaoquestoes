# UFSM: gabarito em tabelas "Questão / Alternativa" em 1 ou 2 colunas, em PDF de 1 página (ou 1 página por prova no de 2023-2).
# 2023 (extraordinário): "D C" com a 1ª letra RISCADA (traço vermelho) = o gabarito preliminar foi alterado: vale a 2ª letra (conferido pelo traço
# no PDF). Duas letras sem traço = duvidoso -> "anulada" (regra do Matheus). Língua estrangeira: número repetido;
# 1º grupo (de cima para baixo) = Língua Espanhola, 2º = Língua Inglesa, conforme a ordem dos títulos "Língua Espanhola"/"Língua Inglesa" na página.
# Leitura A (le): pdfplumber, número + letra mais próxima à direita na mesma linha. Leitura B (le_b): linhas por faixa vertical, regex "NN LETRAS".
# Devolve {(numero, idioma|None): letra|"anulada"}.
import re
def _v(t): return "anulada" if len(t)>1 else t
def _letras(pg,ws,n,let,nums):
    """todas as letras da linha à direita do número n (até o próximo número ou 140 pt); 2 letras: vale a 2ª só se a 1ª está riscada."""
    prox=min([x["x0"] for x in nums if abs(x["top"]-n["top"])<4 and x["x0"]>n["x1"]]+[n["x1"]+140])
    c=sorted([l for l in let if abs(l["top"]-n["top"])<4 and n["x1"]<l["x0"]<prox],key=lambda l:l["x0"])
    if len(c)<=1: return c[0]["text"] if c else None
    if len(c)==2:
        a=c[0]; tr=[o for o in list(pg.lines)+list(pg.rects)+list(pg.curves) if o["x0"]<=a["x0"]+2 and o["x1"]>=a["x1"]-2 and a["top"]-1<=(o["top"]+o["bottom"])/2<=a["bottom"]+1 and (o["bottom"]-o["top"])<3]
        return c[1]["text"] if tr else c[0]["text"]+c[1]["text"]
    return "".join(l["text"] for l in c)
def _agrupa(toks,heads):
    """toks: [(top,x0,num,letras)]; heads: idiomas na ordem dos títulos. Repetidos: n-ésima ocorrência (por top) -> n-ésimo título."""
    por={}
    for t in sorted(toks): por.setdefault(t[2],[]).append(t)
    g={}
    for n,L in por.items():
        if len(L)==1: g[(n,None)]=_v(L[0][3])
        elif len(L)==len(heads): 
            for t,h in zip(L,heads): g[(n,h)]=_v(t[3])
        else: raise SystemExit(f"UFSM: número {n} aparece {len(L)}x com {len(heads)} títulos de idioma")
    return g
def _heads(ws):
    return ["espanhol" if w["text"].lower().startswith("espanhol") else "inglês" for w in sorted([w for w in ws if re.fullmatch(r"(?i)(espanhola|inglesa)",w["text"])],key=lambda w:w["top"])]
def le(pdf,pagina=0,cor=None):
    import pdfplumber
    pg=pdfplumber.open(pdf).pages[pagina]; ws=pg.extract_words()
    nums=[w for w in ws if re.fullmatch(r"\d{2}",w["text"])]; let=[w for w in ws if re.fullmatch(r"[A-E]{1,2}",w["text"])]
    toks=[]
    for n in nums:
        l=_letras(pg,ws,n,let,nums)
        if l: toks.append((n["top"],n["x0"],int(n["text"]),l))
    return _agrupa(toks,_heads(ws))
def le_b(pdf,pagina=0,cor=None):
    import pdfplumber
    pg=pdfplumber.open(pdf).pages[pagina]; ws=pg.extract_words(); rows={}
    for w in ws: rows.setdefault(round(w["top"]/6),[]).append(w)
    toks=[]
    for k in sorted(rows):
        r=sorted(rows[k],key=lambda w:w["x0"]); s=" ".join(w["text"] for w in r)
        for m in re.finditer(r"(?<![\d.])(\d{2})\s+([A-E]{1,2})(?![A-Za-z\d])",s): toks.append((k,0,int(m.group(1)),m.group(2)))
    return _agrupa(toks,_heads(ws))
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        for pg in range(1 if "GABARITOS" not in p else 2):
            a=le(p,pg); b=le_b(p,pg); print(p[-45:],pg,len(a),a==b,sorted(set(a)^set(b))[:5] if a!=b else "",sorted(k for k,v in a.items() if v=="anulada"),[n for n in range(1,61) if not any(k[0]==n for k in a)][:3])

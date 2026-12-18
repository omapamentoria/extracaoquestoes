# Leitor de gabarito oficial da FUVEST (1a fase) POR VERSAO da prova (V/K/Q/X/Z ate 2024; V1..V4 depois; S1..S4 nos simulados).
# O PDF traz uma coluna (par de metades 1-45 / 46-90) por versao; cada prova do Drive e de UMA versao (VERSAO abaixo).
# Uso: gab_fuvest.py <gabarito.pdf> <versao>
import re,subprocess,sys
VERSAO={"P7673":"V","P7678":"V","P7683":"V","P7688":"V","P7693":"V","P7697":"V","P7701":"V","P7705":"V","P7709":"X","P7714":"V",
        "P1087":"V","P1090":"V","P1093":"V","P1096":"V",
        "P7719":"V1","P7724":"V1","P7738":"V1","P7736":"S1","P7740":"S1","P7741":"S1"}
def _v(x): return "anulada" if x in ("*","N","X","ANULADA","anulada") else x
def le(pdf,versao):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g={}
    # formato 2015: "V 01‐ E   V 46‐ B   K 01‐ E ..."
    pr=re.findall(r"\b([VKQXZ])[ \t]*(\d{1,2})[ \t]*[‐\-–][ \t]*([A-E]|\*)",t)
    if pr:
        for v,n,l in pr:
            if v==versao: g.setdefault((int(n),None),_v(l))
        return g
    heads=[h.upper() for h in re.findall(r"(?i)\bPROVA\s+([VKQXZS]\d?)\b",t)]
    heads=list(dict.fromkeys(heads))
    if versao not in heads: return {}
    i=heads.index(versao); k=len(heads)
    for L in t.split("\n"):
        toks=re.findall(r"(?<![\w])(\d{1,2})\s*(?:[‐\-–]\s*|\s+)(ANULADA|[A-E]|\*)(?![\w])",L)
        # cada coluna traz dois pares (primeira e segunda metade)
        if len(toks)==2*k: ps=toks[2*i:2*i+2]
        elif len(toks)==k: ps=toks[i:i+1]
        else: continue
        for n,l in ps: g.setdefault((int(n),None),_v(l))
    return g
if __name__=="__main__":
    g=le(sys.argv[1],sys.argv[2]); print(len(g),"questoes:"," ".join(f"{k[0]}{v[0] if v!='anulada' else '*'}" for k,v in sorted(g.items())))

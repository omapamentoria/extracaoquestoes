#!/usr/bin/env python3
# Le a RESOLUCAO oficial (texto "QUESTAO NN ... Alternativa X Resolucao: ...") dos PDFs de gabarito/resolucao do simulado Bernoulli.
# Devolve {(numero, idioma): letra}; idioma so para 1-5 ("(opcao ingles)" / "(opcao espanhol)").
import re,subprocess,sys
def le(pdf):
    import pymupdf
    d=pymupdf.open(pdf); partes=[]
    for pg in d:
        meio=pg.rect.width/2
        for lado in (0,1):   # duas colunas: esquerda inteira e depois direita
            ws=[w for w in pg.get_text("words") if ((w[0]+w[2])/2<meio)==(lado==0)]
            ws.sort(key=lambda w:(round(w[1]/3),w[0]))
            partes.append(" ".join(w[4] for w in ws))
    t="\n".join(partes)
    out={}; idi=None
    # divide em eventos em ordem
    ev=[(m.start(),m.group(0)) for m in re.finditer(r"opção\s+(inglês|espanhol)|Questões de 06|Questões de 46|Questões de 91|QUESTÃO\s+\d+|Alternativa\s+[A-E]\b|Anulada|ANULADA",t)]
    num=None
    for pos,s in ev:
        if s.startswith("opção"): idi="inglês" if "inglês" in s else "espanhol"
        elif s.startswith("Questões de"): idi=None
        elif s.startswith("QUESTÃO"): num=int(re.search(r"\d+",s).group(0)); got=False
        elif s.lower().startswith("anulada"):
            if num is not None and not got: out[(num,idi if num<=5 else None)]="anulada"; got=True
        elif num is not None and not got:
            out[(num,idi if num<=5 else None)]=s.split()[-1]; got=True
    return out
if __name__=="__main__":
    r=le(sys.argv[1]); print(len(r)); print(sorted(r.items())[:12])

# ---- conclusao escrita no CORPO da resolucao ("a alternativa X esta correta"), independente do titulo "Alternativa X"
_PAD=[r"alternativa\s+([A-E])\s+(?:é|esta|está)\s+(?:a\s+)?(?:correta|verdadeira|certa)",
      r"(?:está|esta|é)\s+correta\s+a\s+(?:alternativa\s+)?([A-E])\b",
      r"(?:Portanto|Logo|Assim|Dessa forma|Sendo assim|Dessa maneira),?\s+(?:a\s+)?(?:alternativa\s+)?(?:correta\s+)?(?:é\s+)?(?:a\s+)?(?:de\s+)?(?:letra\s+)?([A-E])\b(?=[\.\s,])",
      r"\b([A-E])\)\s*CORRETA",
      r"(?:correta|certa)\s+(?:é|seria)\s+(?:a\s+)?(?:alternativa\s+|letra\s+)?([A-E])\b"]
def blocos(pdf):
    """{(num,idioma): {"cab":letra|None,"corpo":set(letras),"texto":str}}"""
    import pymupdf
    d=pymupdf.open(pdf); partes=[]
    for pg in d:
        meio=pg.rect.width/2
        for lado in (0,1):
            ws=[w for w in pg.get_text("words") if ((w[0]+w[2])/2<meio)==(lado==0)]
            ws.sort(key=lambda w:(round(w[1]/3),w[0])); partes.append(" ".join(w[4] for w in ws))
    t="\n".join(partes); out={}; idi=None
    ev=[(m.start(),m.group(0)) for m in re.finditer(r"opção\s+(?:inglês|espanhol)|Questões de 06|Questões de 46|Questões de 91|QUESTÃO\s+\d+",t)]
    for k,(pos,s) in enumerate(ev):
        if s.startswith("opção"): idi="inglês" if "inglês" in s else "espanhol"; continue
        if s.startswith("Questões"): idi=None; continue
        n=int(re.search(r"\d+",s).group(0)); fim=ev[k+1][0] if k+1<len(ev) else len(t); txt=t[pos:fim]
        m=re.search(r"Alternativa\s+([A-E])\b",txt); corpo=set()
        for p in _PAD:
            for mm in re.finditer(p,txt): corpo.add(mm.group(1))
        out[(n,idi if n<=5 else None)]={"cab":m.group(1) if m else None,"corpo":corpo,"texto":txt}
    return out

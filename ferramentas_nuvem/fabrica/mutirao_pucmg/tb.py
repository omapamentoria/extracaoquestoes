# Le o PDF da PUC-MG por posicao (pdfplumber): cabecalhos de questao, linhas de texto (2 colunas lidas esquerda->direita por faixa)
# e devolve (a) para cada questao: primeira linha do enunciado e (b) os blocos de texto-base (linhas entre o fim das alternativas e o proximo cabecalho).
import re,pdfplumber,sys
HDR=re.compile(r"^(?:Q ?U ?E ?S ?T ?[ÃA] ?O|Q ?U ?E ?S ?T ?I ?O ?N|C ?U ?E ?S ?T ?I ?[ÓO] ?N|P ?R ?E ?G ?U ?N ?T ?A)\s+(\d(?:\s?\d)?)$")
ALT=re.compile(r"^\(?([a-eA-E])\)\s")
def linhas_pagina(pg):
    W,H=pg.width,pg.height; mid=W/2
    ws=[w for w in pg.extract_words(extra_attrs=["size"]) if 40<w["top"]<H-30 and not (w["top"]<70 and re.fullmatch(r"\d{1,2}",w["text"]) and 0.4*W<w["x0"]<0.6*W)]
    ws.sort(key=lambda w:(w["top"],w["x0"])); L=[]
    for w in ws:
        if L and abs(L[-1]["top"]-w["top"])<3: L[-1]["ws"].append(w)
        else: L.append({"top":w["top"],"ws":[w]})
    out=[]
    for l in L:
        ws=l["ws"]; ws.sort(key=lambda w:w["x0"])
        gaps=[(ws[i+1]["x0"]-ws[i]["x1"],i) for i in range(len(ws)-1) if 0.3*W<=ws[i]["x1"]<=0.7*W and ws[i+1]["x0"]>=0.4*W]
        g=max(gaps) if gaps else (0,0)
        if g[0]>=14 and re.match(r"(?i)^(Q ?U ?E ?S ?T|C ?U ?E ?S ?T|P ?R ?E ?G ?U ?N)",texto(ws[:g[1]+1])) and re.fullmatch(r"[\d ]{1,4}",texto(ws[g[1]+1:])): out.append({"top":l["top"],"cols":[ws],"cheia":True})
        elif g[0]>=14: out.append({"top":l["top"],"cols":[ws[:g[1]+1],ws[g[1]+1:]],"mid":(ws[g[1]]["x1"]+ws[g[1]+1]["x0"])/2})
        elif ws[-1]["x1"]<=0.55*W: out.append({"top":l["top"],"cols":[ws,[]]})
        elif ws[0]["x0"]>=0.5*W: out.append({"top":l["top"],"cols":[[],ws]})
        else: out.append({"top":l["top"],"cols":[ws],"cheia":True})
    return out
def ordena(lines):
    res=[]; i=0
    while i<len(lines):
        l=lines[i]
        if l.get("cheia"): res.append((l["top"],l["cols"][0],0)); i+=1; continue
        j=i
        while j<len(lines) and not lines[j].get("cheia"): j+=1
        band=lines[i:j]; both=any(x["cols"][0] and x["cols"][1] for x in band)
        if both:
            for c in (0,1):
                for x in band:
                    if x["cols"][c]: res.append((x["top"],x["cols"][c],c+1))
        else:
            for x in band: res.append((x["top"],[w for c in x["cols"] for w in c],0))
        i=j
    return res
def texto(ws): return " ".join(w["text"] for w in ws)
def le(pdf,pmin=2):
    itens=[]  # (pagina,top,x0,texto,tipo,n)
    with pdfplumber.open(pdf) as d:
        for pn,pg in enumerate(d.pages,1):
            if pn<pmin: continue
            for top,ws,col in ordena(linhas_pagina(pg)):
                t=texto(ws); m=HDR.match(t.replace("  "," "))
                itens.append({"p":pn,"top":top,"x0":ws[0]["x0"],"col":col,"t":t,"h":int(m.group(1).replace(" ","")) if m else None,"hw":t.split()[0] if m else None})
    return itens
if __name__=="__main__" and sys.argv[2:]!=["B"]:
    for it in le(sys.argv[1]):
        if it["p"] in map(int,sys.argv[2:]): print(it["p"],it["col"],round(it["x0"]),it["h"] or "",it["t"][:90])

def analisa(pdf):
    it=le(pdf); hs=[i for i,x in enumerate(it) if x["h"] is not None]
    Q=[]; blocos=[]
    # bloco antes da 1a questao: a partir do titulo "PROVA DE ..." / rotulo
    pre=it[:hs[0]]; ini=None
    for k,x in enumerate(pre):
        if re.match(r"^PROVA DE ",x["t"]) or re.match(r"^(LEIA|RESPONDA|AS QUEST|A QUEST|PARA RESPONDER)",x["t"]): ini=k; break
    if ini is not None: blocos.append({"antes":0,"linhas":pre[ini:]})
    for a,i in enumerate(hs):
        j=hs[a+1] if a+1<len(hs) else len(it); seg=it[i+1:j]
        alts=[k for k,x in enumerate(seg) if ALT.match(x["t"]) and x["x0"]<70]
        stm=seg[:alts[0]] if alts else seg
        fim=len(seg)
        if alts:
            fim=alts[-1]+1
            def _caps(t):
                L=[c for c in t if c.isalpha()]; return len(L)>=18 and sum(c.isupper() for c in L)/len(L)>=0.8
            def _fimalt(x):
                return x["x0"]<70 or re.match(r"^PROVA DE ",x["t"]) or _caps(x["t"]) or re.match(r"^(INSTRUÇÃO|Lea el|Read the)",x["t"])
            while fim<len(seg) and not _fimalt(seg[fim]): fim+=1
        Q.append({"n":it[i]["h"],"hw":it[i]["hw"],"p":it[i]["p"],"stm":[x["t"] for x in stm]})
        if fim<len(seg): blocos.append({"antes":a+1,"linhas":seg[fim:]})
    return Q,blocos
if __name__=="__main__" and sys.argv[2:]==["B"]:
    Q,B=analisa(sys.argv[1])
    for b in B: print("BLOCO apos Q-idx",b["antes"],len(b["linhas"]),"linhas p",b["linhas"][0]["p"],"-",b["linhas"][-1]["p"],"|",b["linhas"][0]["t"][:70],"|",b["linhas"][-1]["t"][:50])

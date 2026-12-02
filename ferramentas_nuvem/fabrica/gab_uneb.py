# UNEB (FLEM): gabarito PRELIMINAR em tabelas "N) L" por CODIGO DE IDENTIFICACAO (1 e 2; o caderno do Drive e o Codigo 1).
# Dia 1: 1-15 Portugues, 16-25 lingua estrangeira (colunas Ingles, Espanhol, Frances: numeros repetem; 1a/2a/3a ocorrencia),
# 26-45 Humanas. Dia 2: 1-15 Matematica, 16-40 Natureza. Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber).
import re,subprocess
LINGUAS=("inglês","espanhol","francês")
def _monta(toks):
    cont={}
    for n,v in toks: cont.setdefault(n,[]).append(v)
    g={}
    for n,vs in cont.items():
        if len(vs)==1: g[(n,None)]=vs[0]
        elif len(vs)==3: g.update({(n,l):v for l,v in zip(LINGUAS,vs)})
        else: raise SystemExit(f"UNEB: numero {n} aparece {len(vs)}x")
    return g
def _v(x): return "anulada" if x.upper().startswith("ANUL") else x.upper()
def _tabela(txt,codigo):
    # recorta o trecho do codigo pedido
    ps=[m for m in re.finditer(r"C[ÓO]DIGO DE IDENTIFICA[ÇC][ÃA]O\s*[–-]\s*(\d)",txt)]
    for i,m in enumerate(ps):
        if int(m.group(1))==codigo: return txt[m.end():(ps[i+1].start() if i+1<len(ps) else len(txt))]
    raise SystemExit(f"UNEB: codigo {codigo} nao achado")
def le(pdf,codigo=1,cor=None,pid=None):
    txt=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    t=_tabela(txt,codigo); toks=[]
    for ln in t.splitlines():
        for m in re.finditer(r"(?<!\d)(\d{1,2})\)\s+(ANULAD[AO]|[A-E])(?![A-Za-z])",ln): toks.append((int(m.group(1)),_v(m.group(2))))
    return _monta(toks)
def le_b(pdf,codigo=1,cor=None,pid=None):
    import pdfplumber
    toks=[]; atual=None
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); txt=pg.extract_text() or ""
        m=re.search(r"C[ÓO]DIGO DE IDENTIFICA[ÇC][ÃA]O\s*[–-]\s*(\d)",txt)
        if m: atual=int(m.group(1))
        if atual!=codigo: continue
        for w in sorted(ws,key=lambda w:(round(w["top"]),w["x0"])):
            mm=re.fullmatch(r"(\d{1,2})\)",w["text"])
            if not mm: continue
            c=[x for x in ws if abs(x["top"]-w["top"])<3 and 0<x["x0"]-w["x1"]<60 and re.fullmatch(r"(ANULAD[AO]|[A-E])",x["text"])]
            if c: toks.append((int(mm.group(1)),_v(min(c,key=lambda x:x["x0"])["text"])))
    return _monta(toks)
# ---- 2022 (dia 1): "VESTIBULAR UNEB - PROVA N"; colunas Port | Ingles | Frances | Espanhol | Humanas ("1 D 16 B 16 E 16 D 26 B")
ORDEM_2022=("inglês","francês","espanhol")
def _monta2(toks,ordem):
    cont={}
    for n,v in toks: cont.setdefault(n,[]).append(v)
    g={}
    for n,vs in cont.items():
        if len(vs)==1: g[(n,None)]=vs[0]
        elif len(vs)==3: g.update({(n,l):v for l,v in zip(ordem,vs)})
        else: raise SystemExit(f"UNEB: numero {n} aparece {len(vs)}x")
    return g
def le2022(pdf,prova=1):
    txt=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    ps=list(re.finditer(r"VESTIBULAR UNEB\s*-\s*PROVA\s+(\d)",txt)); toks=[]
    for i,m in enumerate(ps):
        if int(m.group(1))!=prova: continue
        for ln in txt[m.end():(ps[i+1].start() if i+1<len(ps) else len(txt))].splitlines():
            for mm in re.finditer(r"(?<!\d)(\d{1,2})\s+(ANULAD[AO]|[A-E])(?![A-Za-z0-9])",ln): toks.append((int(mm.group(1)),_v(mm.group(2))))
    return _monta2(toks,ORDEM_2022)
def le2022_b(pdf,prova=1):
    import pdfplumber
    toks=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); mk=sorted([w for w in ws if w["text"]=="PROVA"],key=lambda w:w["top"])
        for i,w in enumerate(mk):
            nxt=[x for x in ws if abs(x["top"]-w["top"])<3 and 0<x["x0"]-w["x1"]<20 and re.fullmatch(r"\d",x["text"])]
            if not nxt or int(nxt[0]["text"])!=prova: continue
            lo=w["top"]; hi=mk[i+1]["top"] if i+1<len(mk) else 1e9
            for x in sorted([x for x in ws if lo<x["top"]<hi and re.fullmatch(r"\d{1,2}",x["text"])],key=lambda x:(round(x["top"]),x["x0"])):
                c=[y for y in ws if abs(y["top"]-x["top"])<3 and 0<y["x0"]-x["x1"]<60 and re.fullmatch(r"(ANULAD[AO]|[A-E])",y["text"])]
                if c: toks.append((int(x["text"]),_v(min(c,key=lambda y:y["x0"])["text"])))
    return _monta2(toks,ORDEM_2022)
def le_pid(pdf,pid):
    """gabarito do caderno da prova (as duas leituras tem que bater)"""
    if pid=="P9504": a,b=le2022(pdf,1),le2022_b(pdf,1)
    else: a,b=le(pdf,1),le_b(pdf,1)
    if a!=b: raise SystemExit(f"UNEB {pid}: leituras A e B divergem: {sorted(set(a.items())^set(b.items()))[:6]}")
    return a
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); print(p[-40:],len(a),a==b,sorted(set(a.items())^set(b.items()))[:6])

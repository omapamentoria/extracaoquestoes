# UEMA (PAES, 60+, UEMANET): gabarito PRELIMINAR em tabela "NN L" com duas colunas de língua estrangeira (Inglesa, Espanhola):
# os números da língua repetem (09-12 ou 16-20); a 1ª ocorrência (linha, da esquerda p/ direita) é Inglês e a 2ª é Espanhol. "nula" = anulada.
# Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber, palavra a palavra pela posição).
import re,subprocess
def _monta(toks):
    cont={}
    for n,v in toks: cont.setdefault(n,[]).append(v)
    g={}
    for n,vs in cont.items():
        if len(vs)==1: g[(n,None)]=vs[0]
        elif len(vs)==2: g[(n,"inglês")]=vs[0]; g[(n,"espanhol")]=vs[1]
        else: raise SystemExit(f"número {n} aparece {len(vs)} vezes")
    return g
def _v(x): return "anulada" if x.lower().startswith("nula") else x.upper()
def le(pdf,cor=None,pid=None):
    txt=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    toks=[]
    for ln in txt.splitlines():
        for m in re.finditer(r"(?<![\d/+])(\d{1,2})\s+(nula|[A-E])(?![A-Za-z0-9/])",ln): toks.append((int(m.group(1)),_v(m.group(2))))
    return _monta([t for t in toks if 1<=t[0]<=60])
def le_b(pdf,cor=None,pid=None):
    import pdfplumber
    toks=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words()
        for w in sorted(ws,key=lambda w:(round(w["top"]),w["x0"])):
            if re.fullmatch(r"\d{1,2}",w["text"]) and 1<=int(w["text"])<=60:
                c=[x for x in ws if abs(x["top"]-w["top"])<3 and 0<x["x0"]-w["x1"]<40 and re.fullmatch(r"(nula|[A-E])",x["text"])]
                if c: toks.append((int(w["text"]),_v(min(c,key=lambda x:x["x0"])["text"])))
    return _monta(toks)

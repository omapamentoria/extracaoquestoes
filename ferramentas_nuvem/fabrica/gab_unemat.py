# UNEMAT (2013+): gabarito em tabela "Questão / Gabarito". Língua estrangeira: números repetidos (34,35 duas vezes); a ordem dos blocos
# é a ordem em que aparecem os rótulos "Inglês" / "Espanhol" no PDF. A* = alteração de gabarito (vale a letra); ANULADA/NULA = anulada.
# Duas leituras independentes: le (pdftotext -layout, linhas) e le_b (pdfplumber, palavra a palavra pela posição).
import re,subprocess,unicodedata
def _sem(s): return unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
def _ordem(txt):
    t=_sem(txt); i=[m.start() for m in re.finditer("ingl",t)]; e=[m.start() for m in re.finditer("espan",t)]
    i=min(i) if i else 10**9; e=min(e) if e else 10**9
    return ["inglês","espanhol"] if i<e else ["espanhol","inglês"]
def _monta(toks,ordem):
    cont={}
    for n,v in toks: cont.setdefault(n,[]).append(v)
    g={}
    for n,vs in cont.items():
        if len(vs)==1: g[(n,None)]=vs[0]
        elif len(vs)==2: g[(n,ordem[0])]=vs[0]; g[(n,ordem[1])]=vs[1]
        else: raise SystemExit(f"número {n} aparece {len(vs)} vezes")
    return g
def _v(x): return "anulada" if x.upper().startswith(("ANULADA","NULA")) else x.upper()[0]
# 2024/1: o Drive só tem o gabarito PRELIMINAR (03/12/2023); o oficial após recursos (15/12/2023, só a Q32 muda: anulada) foi baixado do site da Estratégia Vestibulares
EXTRA={"P9571":"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unemat/gabaritos_extra/unemat_2024_1_gabarito_final_15-12-2023.pdf"}
CAD={"P9556":"I","P9557":"II"}   # 2013/2: o mesmo PDF traz o Caderno I (manhã) e o Caderno II (tarde)
def _cad(txt,pid):
    if pid not in CAD: return txt
    p=re.split(r"(?=GABARITO OFICIAL\s*-\s*CADERNO)",txt)
    return "".join(x for x in p if re.match(r"GABARITO OFICIAL\s*-\s*CADERNO\s*"+CAD[pid]+r"\b",x))
def _antigo(pdf,pid,leitura):
    import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem']
    from catalogo import CAT as _C
    c=_C.get(pid) or {}
    try: ano=int(c.get('ano') or 0)
    except ValueError: ano=0
    if not (2006<=ano<=2012): return None
    import gab_unemat_antigo as A
    cad='II' if re.search(r'_P2\b',c['caminho']) else 'I'
    return A.le(pdf,cad,leitura,ano)
def le(pdf,cor=None,pid=None):
    r=_antigo(pdf,pid,'a')
    if r is not None: return r
    pdf=EXTRA.get(pid,pdf)
    txt=_cad(subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout,pid)
    toks=[(int(m.group(1)),_v(m.group(2))) for m in re.finditer(r"(?<![\d/])(\d{1,2})\s+(ANULADA|NULA|[A-E])\*{0,2}(?![A-Za-z0-9/])",txt) if 1<=int(m.group(1))<=60]
    return _monta(toks,_ordem(txt))
def le_b(pdf,cor=None,pid=None):
    r=_antigo(pdf,pid,'b')
    if r is not None: return r
    import pdfplumber
    pdf=EXTRA.get(pid,pdf)
    toks=[]; alltxt=""
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words()
        if pid in CAD and not re.search(r"CADERNO\s*"+CAD[pid]+r"\b"," ".join(w["text"] for w in ws)): continue
        alltxt+=" ".join(w["text"] for w in ws)+" "
        for w in sorted(ws,key=lambda w:(round(w["top"]),w["x0"])):
            if re.fullmatch(r"\d{1,2}",w["text"]) and 1<=int(w["text"])<=60:
                c=[x for x in ws if abs(x["top"]-w["top"])<3 and 0<x["x0"]-w["x1"]<170 and re.fullmatch(r"(ANULADA|NULA|[A-E])\*{0,2}",x["text"])]
                if c: toks.append((int(w["text"]),_v(min(c,key=lambda x:x["x0"])["text"])))
    return _monta(toks,_ordem(alltxt))

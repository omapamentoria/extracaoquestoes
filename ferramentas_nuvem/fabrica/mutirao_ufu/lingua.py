# Lê, direto do texto do PDF (pdftotext -layout), um bloco de língua estrangeira da UFU que o extrator engoliu dentro de outra questão.
import re,subprocess,unicodedata
MARC=re.compile(r"^\s*QUEST[ÃA]\s?\u0303?\s?O\s+(\d{1,3})\s*$")
def texto(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.replace("A\u0303","Ã").replace("a\u0303","ã").replace("i\u0301","í").split("\n")
def limpa(s):
    s=unicodedata.normalize("NFC",s); s=re.sub(r"Dispon\S*\s*(?:el\s*)?em:","Disponível em:",s)
    return s
RUIDO=re.compile(r"^\s*(Processo Seletivo|Edital|Pró-Reitoria|Diretoria|UNIVERSIDADE|SERVIÇO PÚBLICO|MINISTÉRIO)|^\s*\d{1,3}\s*$|^\s*P[áa]gina\s+\d+")
def bloco(linhas,ini,fim_re=r"^\s*(L[ÍI]NGUA PORTUGUESA|LITERATURA|MATEM[ÁA]TICA|QU[ÍI]MICA|SOCIOLOGIA|HIST[ÓO]RIA|GEOGRAFIA|F[ÍI]SICA|FILOSOFIA|BIOLOGIA)\s*$"):
    """ini = índice da linha do primeiro 'QUESTÃO N' do bloco; devolve {n: {...}} até a próxima área"""
    qs={}; cur=None; buf=[]
    def fecha():
        if cur is None: return
        qs[cur]=_monta(buf)
    for i in range(ini,len(linhas)):
        L=linhas[i]; m=MARC.match(L)
        if m: fecha(); cur=int(m.group(1)); buf=[]; continue
        if re.match(fim_re,L) and cur is not None: break
        if RUIDO.match(L): continue
        buf.append(limpa(L.rstrip()))
    fecha(); return qs
def _monta(buf):
    buf=[re.sub(r"\s+(Disponível em:)",r"\n\n\1",L) if not L.strip().startswith("Disponível") else L for L in buf]
    buf=[x for L in buf for x in L.split("\n")]
    paras=[]; cur=[]
    for L in buf:
        if L.strip()=="":
            if cur: paras.append(" ".join(cur)); cur=[]
        else: cur.append(L.strip())
    if cur: paras.append(" ".join(cur))
    # alternativas: parágrafos/linhas "A) ..." — no texto -layout cada alternativa começa numa linha
    txt="\n".join(buf); alts={}; ent=[]
    ls=[L for L in buf]
    ia=next((k for k,L in enumerate(ls) if re.match(r"^\s*A\)\s",L)),None)
    if ia is None: return {"enunciado":"\n\n".join(paras),"alternativas":{},"fontes":[],"aviso":"sem alternativas"}
    pre=ls[:ia]; alt_l=ls[ia:]
    atual=None
    for L in alt_l:
        m=re.match(r"^\s*([A-E])\)\s*(.*)$",L)
        if m: atual=m.group(1); alts[atual]=m.group(2).strip()
        elif L.strip() and atual: alts[atual]+=" "+L.strip()
    ps=[]; c=[]
    for L in pre:
        if L.strip()=="":
            if c: ps.append(" ".join(c)); c=[]
        else:
            if re.match(r"^\s*(Disponível em|Available at)",L) and c: ps.append(" ".join(c)); c=[]
            c.append(L.strip())
            if re.match(r"^\s*(Disponível em|Available at)",L): ps.append(" ".join(c)); c=[]
    if c: ps.append(" ".join(c))
    fontes=[]; out=[]
    for p in ps:
        if re.match(r"^(Dispon[ií]vel|Available|Fonte)\b",p): fontes.append(p); out.append("{{fonte:%d}}"%len(fontes))
        else: out.append(p)
    out=[_itens(x) for x in out]
    return {"enunciado":"\n\n".join(out),"alternativas":alts,"fontes":fontes}
def _itens(p):
    """lista de itens corrida num parágrafo (I. ... II. ... / 1. ... 2. ...) volta a ser um item por parágrafo"""
    if re.match(r"^(I|1)\.\s",p) and re.search(r"\s(II|2)\.\s",p):
        return re.sub(r"(?<=[.!?”\"…\)]) (?=(?:[IVX]{1,4}|\d{1,2})\.\s)","\n\n",p)
    return p

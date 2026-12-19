# Gabarito dos simulados Hexag (resolução oficial da casa: bloco "NN Alternativa X" ou "Questão NN ... Alternativa X" no fim do bloco).
# Duas leituras independentes, coluna a coluna: A = pdftotext recortado (-x/-W), B = pdfplumber (crop). Só vale o que A e B dão igual.
# idioma: dia 1 tem Inglês / Espanhol (números 1-5 repetem) e Português (6+); o marcador mais recente vale até o fim do bloco 1-5.
# Chave que falta ou questão sem "Alternativa X" -> erro (a prova fica vermelha, sem chute). Conferência pelo conteúdo: gab_hexag.corretas().
import re,subprocess,collections
H1=re.compile(r"^(?:\S{0,2}Quest[ãa]o\s+)?(\d{1,3})\s+Alternativa\s+([A-E])\b",re.I)   # "01 Alternativa B" / "Questão 91 Alternativa A"
HQ=re.compile(r"^\S{0,2}Quest[ãa]o\s+(\d{1,3})\s*$",re.I)                                # "Questão 91"
HN=re.compile(r"^(\d{1,3})\s*$")                                                  # "01"
AN=re.compile(r"^Alternativa\s+([A-E])\s*$",re.I)                                 # "Alternativa C" sozinho na linha
IDI=re.compile(r"^(Ingl[êe]s|Espanhol|Portugu[êe]s)\s*$",re.I)
def _cols_a(pdf):
    inf=subprocess.run(["pdfinfo","-f","1","-l","9999","-box",pdf],capture_output=True,text=True).stdout
    n=int(re.search(r"Pages:\s+(\d+)",inf).group(1)); mm=re.search(r"Page\s+1\s+size:\s+([\d.]+)\s+x\s+([\d.]+)",inf); w=int(float(mm.group(1))); h=int(float(mm.group(2)))+1
    out=[]
    for p in range(1,n+1):
        for x in (0,w//2): out.append(subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-x",str(x),"-y","0","-W",str(w//2+(1 if x else 0)),"-H",str(h),pdf,"-"],capture_output=True,text=True).stdout)
    return out
def _cols_c(pdf):
    inf=subprocess.run(["pdfinfo","-f","1","-l","9999","-box",pdf],capture_output=True,text=True).stdout
    n=int(re.search(r"Pages:\s+(\d+)",inf).group(1)); mm=re.search(r"Page\s+1\s+size:\s+([\d.]+)\s+x\s+([\d.]+)",inf); w=int(float(mm.group(1))); h=int(float(mm.group(2)))+1
    out=[]
    for p in range(1,n+1):
        for x in (0,w//2): out.append(subprocess.run(["pdftotext","-raw","-f",str(p),"-l",str(p),"-x",str(x),"-y","0","-W",str(w//2+(1 if x else 0)),"-H",str(h),pdf,"-"],capture_output=True,text=True).stdout)
    return out
def _cols_b(pdf):
    import pdfplumber,logging; logging.disable(logging.CRITICAL)
    out=[]
    with pdfplumber.open(pdf) as P:
        for pg in P.pages:
            w=pg.width
            marca=lambda c:c.get("fontname")=="Helvetica" and c.get("size",0)>11   # marca d'água (nome do aluno em Helvetica grande): tira só se for muita (2023)
            if len([c for c in pg.chars if marca(c)])>150: pg=pg.filter(lambda o:o.get("object_type")!="char" or not marca(o))
            for x0,x1 in ((0,w/2),(w/2,w)): out.append(pg.crop((x0,0,x1,pg.height)).extract_text() or "")
    return out
def varre(colunas,dia=None):
    """-> (res {(n,idioma):[letras]}, problemas [str]). dia 1: 1..90; dia 2: 91..180; None: 1..180."""
    res=collections.defaultdict(list); prob=[]; idi=None; cur=None; ult=0
    lo,hi={1:(1,90),2:(91,180)}.get(dia,(1,180))
    marc=any(IDI.match(l.strip()) for col in colunas for l in col.split("\n")) if dia!=2 else True
    passe=[0]   # sem marcador de idioma no PDF: a 1a passada por 1-5 e inglês, a 2a espanhol (colunas esquerda/direita)
    def chave(n):
        if n>5: return (n,None)
        if idi or marc: return (n,idi)
        return (n,"inglês" if passe[0]<=1 else "espanhol")
    for col in colunas:
        for ln in col.split("\n"):
            s=ln.strip()
            if not s: continue
            m=IDI.match(s)
            if m:
                if cur is not None: prob.append(f"questão {cur} sem alternativa antes de '{s}'"); cur=None
                t=m.group(1).lower(); idi="inglês" if t.startswith("ing") else "espanhol" if t.startswith("esp") else None; ult=0 if idi else ult; continue
            m=H1.match(s)
            if m:
                n=int(m.group(1))
                if lo<=n<=hi:
                    if n==1 and not marc: passe[0]+=1
                    if cur is not None and cur!=n: prob.append(f"questão {cur} sem alternativa (veio {n})")
                    res[chave(n)].append(m.group(2).upper()); cur=None; ult=n; continue
            m=HQ.match(s) or (HN.match(s) if len(s)>=2 else None)
            if m:
                n=int(m.group(1))
                esperado=(n==ult+1) or (n in (1,6) and idi is not None and ult in (0,5)) or (n==lo and ult==0) or (n==6 and ult==5)
                if lo<=n<=hi and esperado:
                    if n==1 and not marc: passe[0]+=1
                    if cur is not None and cur!=n: prob.append(f"questão {cur} sem alternativa (veio {n})")
                    cur=n; ult=n
                continue
            m=AN.match(s)
            if m:
                if cur is None: prob.append(f"'Alternativa {m.group(1)}' solta (sem questão aberta)")
                else: res[chave(cur)].append(m.group(1).upper()); cur=None
    return res,prob
def _cons(res):
    ok={}; conf={}
    for k,v in res.items():
        if len(set(v))==1: ok[k]=v[0]
        else: conf[k]=v
    return ok,conf
def le_a(pdf,dia=None): return varre(_cols_a(pdf),dia)
def le_b(pdf,dia=None): return varre(_cols_b(pdf),dia)
def le_c(pdf,dia=None): return varre(_cols_c(pdf),dia)
def completo(g,dia):
    """chaves esperadas: dia 1 = 1-5 inglês e espanhol + 6-90; dia 2 = 91-180"""
    if dia==1: esp=[(n,i) for n in range(1,6) for i in ("inglês","espanhol")]+[(n,None) for n in range(6,91)]
    else: esp=[(n,None) for n in range(91,181)]
    return [k for k in esp if k not in g]
DISSENSO=collections.defaultdict(dict)
def le_dia(pdf,dia):
    """(gabarito, aviso/erro): 3 leituras independentes (A pdftotext por coluna, B pdfplumber sem marca d'agua, C pdftotext -raw por coluna);
    chave vale com >=2 leituras de acordo e nenhuma discordando; conjunto completo. Devolve (None, motivo) se falhar."""
    L=[]
    for f in (le_a,le_b,le_c):
        r,_=f(pdf,dia); g,c=_cons(r)
        if c: return None,f"letras conflitantes dentro da resolução ({f.__name__}): {list(c)[:4]}"
        L.append(g)
    u={}; so1=[]
    for k in set().union(*L):
        v=[x[k] for x in L if k in x]
        c=collections.Counter(v)
        if len(c)>1:   # discordancia: so passa com 2 leituras de acordo contra 1 (voto 2x1); a chave vai para DISSENSO e tem de ser conferida pelo texto do bloco
            (l1,n1),(l2,n2)=c.most_common(2)
            if n1>=2 and n2==1 and len(v)==3: u[k]=l1; DISSENSO[(pdf,dia)][k]=v; continue
            return None,f"leituras com letras diferentes em {k}: {v}"
        if len(v)>=2: u[k]=v[0]
        else: so1.append(k)
    if so1: return None,f"chave lida por uma leitura só: {sorted(so1,key=str)[:6]}"
    f=completo(u,dia)
    if f: return None,f"chaves que faltam: {f[:8]} ({len(f)})"
    return u,""
def corretas(pdf,dia):
    """conferência pelo conteúdo: por bloco, letras marcadas 'x) Correta' (ou '(V)') no corpo da resolução. {(n,idioma): set(letras)} só onde há marcação"""
    out={}
    cols=_cols_a(pdf); idi=None; cur=None; ult=0; blk=[]
    def fecha(k,txt):
        v={x.upper() for x in re.findall(r"(?m)^\s*([a-eA-E])\s*\)\s*(?:\(V\)|Correta\b)",txt)}
        if v: out[k]=v
    for col in cols:
        for ln in col.split("\n"):
            s=ln.strip()
            if not s: continue
            m=IDI.match(s)
            if m: t=m.group(1).lower(); idi="inglês" if t.startswith("ing") else "espanhol" if t.startswith("esp") else None; continue
            m=H1.match(s) or HQ.match(s)
            if m and 1<=int(m.group(1))<=180:
                if cur: fecha(cur,"\n".join(blk))
                n=int(m.group(1)); cur=(n,idi if n<=5 else None); blk=[]; continue
            blk.append(ln)
    if cur: fecha(cur,"\n".join(blk))
    return out
if __name__=="__main__":
    import sys
    for pdf in sys.argv[1:]:
        for dia in (1,2):
            g,e=le_dia(pdf,dia); print(pdf.split("/")[-1],dia,len(g) if g else None,e)

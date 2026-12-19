# Gabarito dos simulados SAS (resolucao oficial da casa: "NN. Resposta correta: X" / "NN. Gabarito: X").
# Leitura A = pdftotext (ordem de leitura); leitura B = pdfplumber (colunas). So vale o que A e B dao igual.
# idioma: numeros 1-5 do dia 1 repetem em "(opcao ingles)" e "(opcao espanhol)"; o marcador mais recente antes do bloco vale ate o numero 6.
# Duplicatas com letras diferentes (PDF com varios cadernos misturados) -> conflito (a prova fica vermelha, sem chute).
import re,subprocess,collections
RX=re.compile(r"(?<![\d.])(\d{1,3})\s*\.\s*(?:[A-Z]\s+)?(?:Resposta\s+correta|Gabarito)\s*:\s*([A-E])\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)|(?i:quest[õo]es\s+de\s+0?6\s+a)",re.I)
COR=re.compile(r"(?i)caderno\s*[:\-]?\s*(azul|amarelo|branco|rosa|verde|cinza|laranja)")
def _texto_a(pdf): return subprocess.run(["pdftotext",pdf,"-"],capture_output=True,text=True).stdout
def _texto_b(pdf):
    import pdfplumber,logging; logging.disable(logging.CRITICAL)
    out=[]
    with pdfplumber.open(pdf) as P:
        for pg in P.pages:
            w=pg.width; t=pg.extract_text() or ""
            out.append(t)
    return "\n".join(out)
def _varre(t):
    r=collections.defaultdict(list); idi=None
    for m in RX.finditer(t):
        if m.group(1):
            n=int(m.group(1)); i=idi if n<=5 else None
            r[(n,i)].append(m.group(2).upper())
        elif m.group(3): idi="inglês" if m.group(3).lower().startswith("ing") else "espanhol"
        else: idi=None
    return r
# formato antigo (2014-2019): cabecalho "NN. C1 H1" (ou so "NN.") e, no fim do bloco, "Resposta correta: X"
RA=re.compile(r"(?m)^\s*(\d{1,3})\s*\.\s*(?:C\s?\d+\s*H\s?\d+\s*)?$|^\s*(\d{1,3})\s*\.\s*C\s?\d+\s*H\s?\d+|Resposta\s+correta\s*:\s*([A-E])\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)|(?i:quest[õo]es\s+de\s+0?6\s+a)",re.I)
def _varre_antigo(t):
    r=collections.defaultdict(list); idi=None; cur=None; ult=0
    for m in RA.finditer(t):
        if m.group(1) or m.group(2):
            n=int(m.group(1) or m.group(2))
            if n>=1 and (cur is None or n>=1): cur=n
        elif m.group(3):
            if cur is not None: r[(cur,idi if cur<=5 else None)].append(m.group(3).upper()); cur=None
        elif m.group(4): idi="inglês" if m.group(4).lower().startswith("ing") else "espanhol"
        else: idi=None
    return r
def _texto_cols(pdf,motor):
    """texto coluna por coluna (cada pagina em duas colunas): motor 'a' = pdfplumber, 'b' = pdftotext com recorte (leitura independente)"""
    import logging; logging.disable(logging.CRITICAL)
    out=[]
    if motor=="a":
        import pdfplumber
        with pdfplumber.open(pdf) as P:
            for pg in P.pages:
                w=pg.width
                for x0,x1 in ((0,w/2),(w/2,w)): out.append(pg.crop((x0,0,x1,pg.height)).extract_text() or "")
    else:
        inf=subprocess.run(["pdfinfo","-f","1","-l","9999","-box",pdf],capture_output=True,text=True).stdout
        n=int(re.search(r"Pages:\s+(\d+)",inf).group(1)); mm=re.search(r"Page\s+1\s+size:\s+([\d.]+)\s+x\s+([\d.]+)",inf); w=int(float(mm.group(1))); h=int(float(mm.group(2)))+1
        for p in range(1,n+1):
            for x in (0,w//2): out.append(subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-x",str(x),"-y","0","-W",str(w//2+(1 if x else 0)),"-H",str(h),pdf,"-"],capture_output=True,text=True).stdout)
    return "\n".join(out)
RA2=re.compile(r"(?m)^\s*(\d{1,3})\s*\.\s*(?:C\s?\d+\s*)?H\s?\d+|^\s*(\d{1,3})\s*\.(?=\s)(?!\s*(?:NULA|ANULADA)\b)|Resposta\s+correta\s*:\s*([A-E])\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)|^\s*(\d{1,3})\s*\.\s*(NULA|ANULADA)\b",re.I)
def _varre_cols(t):
    """formato antigo, coluna a coluna: cabecalho 'NN. C1 H1' (ou 'NN. ' no inicio da linha) abre o bloco; 'Resposta correta: X' fecha (so vale uma por bloco)"""
    com_ch=len(re.findall(r"(?m)^\s*\d{1,3}\s*\.\s*(?:C\s?\d+\s*)?H\s?\d+",t))>=10
    r=collections.defaultdict(list); cur=None; idi=None; ult=0
    for m in RA2.finditer(t):
        if m.group(5): 
            n=int(m.group(5)); r[(n,idi if n<=5 else None)].append("anulada"); cur=None; ult=max(ult,n); continue
        if m.group(1) or (m.group(2) and not com_ch):
            n=int(m.group(1) or m.group(2))
            if n>=ult or n==1: cur=n; ult=n
        elif m.group(3):
            if cur is not None: r[(cur,idi if cur<=5 else None)].append(m.group(3).upper()); cur=None
        elif m.group(4): idi="inglês" if m.group(4).lower().startswith("ing") else "espanhol"
        elif m.group(5):
            n=int(m.group(5)); r[(n,idi if n<=5 else None)].append("anulada"); cur=None; ult=max(ult,n)
    return r
def le_cols(pdf,motor="a"): return _cons(_varre_cols(_texto_cols(pdf,motor)))[0]
def conflitos_cols(pdf): return _cons(_varre_cols(_texto_cols(pdf,"a")))[1]
def _varre_auto(t):
    r=_varre(t)
    if len(r)>=10: return r
    return _varre_antigo(t)
def _cons(r):
    ok={}; conf={}
    for k,v in r.items():
        if len(set(v))==1: ok[k]=v[0]
        else: conf[k]=v
    return ok,conf
_ESTILO={}
def estilo(pdf):
    """'novo' (NN. Resposta correta/Gabarito: X, 2020+) ou 'antigo' (bloco por coluna, 2014-2019)"""
    if pdf not in _ESTILO:
        nn=len([k for k in _cons(_varre(_texto_a(pdf)))[0] if k[0]<=180])
        _ESTILO[pdf]="novo" if nn>=60 else ("antigo" if len([k for k in le_cols(pdf,"a") if k[0]<=180])>nn else "novo")
    return _ESTILO[pdf]
def le(pdf,texto=None):
    if texto is None and estilo(pdf)=="antigo": return le_cols(pdf,"a")
    return _cons(_varre(texto if texto is not None else _texto_a(pdf)))[0]
def le_b(pdf,cor=None):
    if estilo(pdf)=="antigo": return le_cols(pdf,"b")
    return le(pdf,_texto_b(pdf))
def conflitos(pdf):
    if estilo(pdf)=="antigo": return conflitos_cols(pdf)
    return _cons(_varre(_texto_a(pdf)))[1]
def cadernos(pdf): return sorted({c.lower() for c in COR.findall(_texto_a(pdf))})
if __name__=="__main__":
    import sys
    a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),a==b,conflitos(sys.argv[1]),cadernos(sys.argv[1]))

# Conferencia pelo conteudo da propria resolucao: o bloco de cada questao marca a(s) alternativa(s) "c) CORRETA" / "c) (V)";
# tem que bater com a letra do gabarito. Devolve {(n,idioma): letras marcadas como corretas no bloco}
RB=re.compile(r"(?<![\d.])(\d{1,3})\s*\.\s*(?:[A-Z]\s+)?(?:Resposta\s+correta|Gabarito)\s*:\s*([A-E])\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)",re.I)
def corretas_cols(pdf):
    t=_texto_cols(pdf,"a"); com_ch=len(re.findall(r"(?m)^\s*\d{1,3}\s*\.\s*C\s?\d+\s*H\s?\d+",t))>=10
    ms=[m for m in RA2.finditer(t) if m.group(1) or (m.group(2) and not com_ch) or m.group(3) or m.group(4)]
    out={}; idi=None; cur=None; ini=0; ult=0
    for m in ms:
        if m.group(4): idi="inglês" if m.group(4).lower().startswith("ing") else "espanhol"; continue
        if m.group(1) or m.group(2):
            n=int(m.group(1) or m.group(2))
            if n>=ult or n==1: cur=n; ult=n; ini=m.end()
        elif m.group(3) and cur is not None:
            blk=t[ini:m.start()]; v={x.upper() for x in re.findall(r"(?<![A-Za-z])([a-eA-E])\s*\)\s*(?:\(V\)|CORRETA\b)",blk)}
            out.setdefault((cur,idi if cur<=5 else None),[]).append(v); cur=None
    return out
def corretas(pdf):
    if estilo(pdf)=="antigo": return corretas_cols(pdf)
    t=_texto_a(pdf); ms=list(RB.finditer(t)); out={}; idi=None
    for i,m in enumerate(ms):
        if m.group(3): idi="inglês" if m.group(3).lower().startswith("ing") else "espanhol"; continue
        n=int(m.group(1)); k=(n,idi if n<=5 else None)
        fim=ms[i+1].start() if i+1<len(ms) else len(t); blk=t[m.end():fim]
        v={x.upper() for x in re.findall(r"(?<![A-Za-z])([a-eA-E])\s*\)\s*(?:\(V\)|CORRETA\b)",blk)}
        out.setdefault(k,[]).append(v)
    return out

def cor_prova(pdf):
    t=subprocess.run(["pdftotext","-l","6",pdf,"-"],capture_output=True,text=True).stdout
    c=collections.Counter(w.lower() for w in re.findall(r"\b(AZUL|AMARELO|BRANCO|ROSA|VERDE|CINZA|LARANJA)\b",t))
    return c.most_common(1)[0][0] if c else None

def le_uniao(pdf):
    """A e B nao podem discordar de letra; chave que so uma das leituras achou vale se o bloco da propria resolucao ('x) CORRETA'/'(V)') marca a mesma letra. Devolve (gabarito, motivo_de_erro)"""
    a=le(pdf); b=le_b(pdf)
    if any(a[k]!=b[k] for k in a if k in b): return None,"duas leituras com letras diferentes"
    u={**a,**b}; c=corretas(pdf)
    ruim=[k for k in u if u[k]!='anulada' and (k not in a or k not in b) and (not c.get(k) or any(s!={u[k]} for s in c[k]))]
    if ruim: return None,f"chave lida por uma leitura só e sem confirmação pelo bloco: {ruim[:5]}"
    return u,""


def _texto_c(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def le_c(pdf): return _cons(_varre(_texto_c(pdf)))[0]
def le_tres(pdf):
    """3 leituras independentes (pdftotext, pdfplumber, pdftotext -layout): chave vale com >=2 leituras de acordo e nenhuma discordando; letra tem de ser confirmada tambem pelo bloco quando so 2 leem"""
    L=[le(pdf),le_b(pdf),le_c(pdf),{k:v for k,v in _cons(_varre(_texto_a(pdf)))[0].items() if 1<=k[0]<=180}]; u={}; falta=[]
    for k in set().union(*L):
        v=[x[k] for x in L if k in x]
        if len(set(v))>1: return None,f"leituras com letras diferentes em {k}"
        if len(v)>=2: u[k]=v[0]
        else: falta.append(k)
    if falta: return None,f"chave lida por uma leitura só: {falta[:5]}"
    return u,""

_MEL={}
def le_melhor(pdf):
    """(gabarito, erro): primeiro 2 leituras + confirmacao pelo bloco; senao 3 leituras (>=2 de acordo, nenhuma discordando)"""
    if pdf not in _MEL:
        u,e=le_uniao(pdf)
        if u is None: u,e2=le_tres(pdf); e=e if u is None and not e2 else (e2 if u is None else "")
        _MEL[pdf]=(u,e)
    return _MEL[pdf]

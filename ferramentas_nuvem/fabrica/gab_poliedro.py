#!/usr/bin/env python3
# Gabarito dos simulados Poliedro (resolucao/gabarito oficial da casa). Formatos:
#   - resolucao comentada: "QUESTÃO NN ... Resposta correta: X" (2018) ou "Gabarito: X" (2019+); as de 2023+ vem em duas colunas, fora de ordem
#   - grade de 1 pagina (2019-2021, 2024): "NN  ING  ESP" / "NN  letra"
# Leitura A = pymupdf (blocos ordenados por coluna); leitura B = pymupdf (ordem do fluxo do PDF). So vale o que A e B dao igual;
# a grade (quando existe) e uma terceira fonte e tem de concordar.  Idioma: 1-5 do dia 1 repetem em "(opção inglês)" / "(opção espanhol)".
# Dia 2 numerado 1-90 (2018-2021): a numeracao e deslocada +90 (padrao da plataforma: dia 2 = 91-180).
import re,subprocess,collections,os,sys,json
R="/home/user/extracaoquestoes"
RX=re.compile(r"(?:QUEST[ÃA]O|Quest[ãa]o)\s+0*(\d{1,3})\b|(?:Resposta\s+correta|Gabarito)\s*:\s*([A-E])\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)|foi\s+anulada|(?:Gabarito)\s*:\s*(ANULAD[AO]|NULA)",re.I)
def texto_a(pdf):
    import pymupdf; d=pymupdf.open(pdf); out=[]
    for pg in d:
        w=pg.rect.width; bl=[b for b in pg.get_text("blocks") if b[6]==0]
        def col(b):
            if b[2]-b[0]>0.62*w: return 0
            return 0 if (b[0]+b[2])/2<w/2 else 1
        bl.sort(key=lambda b:(col(b),round(b[1]),b[0]))
        out.append("\n".join(b[4] for b in bl))
    return "\n".join(out)
def texto_b(pdf):
    import pymupdf; d=pymupdf.open(pdf); return "\n".join(p.get_text() for p in d)
def varre(t):
    r=collections.defaultdict(list); cur=None; idi=None
    for m in RX.finditer(t):
        if m.group(1): cur=int(m.group(1))
        elif m.group(2):
            if cur is not None: r[(cur,idi if cur<=5 else None)].append(m.group(2).upper()); cur=None
        elif m.group(3): idi="inglês" if m.group(3).lower().startswith("ing") else "espanhol"
        elif m.group(0).lower().startswith("foi") or m.group(4):
            if cur is not None and (cur,idi if cur<=5 else None) not in r: r[(cur,idi if cur<=5 else None)].append("anulada"); cur=None
    return r
def cons(r):
    ok={}; conf={}
    for k,v in r.items():
        if len(set(v))==1: ok[k]=v[0]
        else: conf[k]=v
    return ok,conf
def le(pdf,motor="a"):
    t=texto_a(pdf) if motor=="a" else texto_b(pdf)
    return cons(varre(t))
def le_melhor(pdf):
    """(dict, erro): so as chaves em que A e B concordam; erro se quase nada foi lido"""
    a,ca=le(pdf,"a"); b,cb=le(pdf,"b")
    ok={k:v for k,v in a.items() if b.get(k)==v}
    # leitura B nao achou a chave (ordem de fluxo do PDF trocou o cabecalho de lugar) e A achou: vale A, desde que B nao tenha lido OUTRA letra
    so_a={k:v for k,v in a.items() if k not in b and k not in cb}
    ok.update(so_a)
    if len(ok)<30: return None,f"so {len(ok)} gabaritos lidos (A {len(a)}, B {len(b)})"
    return ok,""
def divergencias(pdf):
    """chaves em que A e B nao concordam (ou uma delas nao leu) e conflitos de letras repetidas"""
    a,ca=le(pdf,"a"); b,cb=le(pdf,"b")
    return sorted((k for k in set(a)|set(b) if a.get(k)!=b.get(k)),key=str),{**ca,**cb}
# ---- grade de 1 pagina
def grade(pdf,motor="a"):
    if motor=="a": t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    else:
        import pymupdf; t="\n".join(p.get_text("text",sort=True) for p in pymupdf.open(pdf))
    toks=re.findall(r"\d{1,3}|[A-E](?![A-Za-zÀ-ú])|ING:\s*[A-E]|ESP:\s*[A-E]|ANULAD[AO]|NULA",t)
    out={}; i=0
    while i<len(toks):
        if re.fullmatch(r"\d{1,3}",toks[i]):
            n=int(toks[i]); j=i+1; L=[]
            while j<len(toks) and not re.fullmatch(r"\d{1,3}",toks[j]): L.append(toks[j]); j+=1
            if n<=5 and len(L)>=2 and L[0][0] in "IE" and ":" in L[0]: out[(n,"inglês")]=L[0][-1]; out[(n,"espanhol")]=L[1][-1]
            elif n<=5 and len(L)>=2 and all(re.fullmatch(r"[A-E]",x) for x in L[:2]): out[(n,"inglês")]=L[0]; out[(n,"espanhol")]=L[1]
            elif L and re.fullmatch(r"[A-E]",L[0]): out[(n,None)]=L[0]
            elif L and re.match(r"ANULAD|NULA",L[0]): out[(n,None)]="anulada"
            i=j
        else: i+=1
    return out
def desloca(d,dia):
    """dia 2 numerado 1-90 -> 91-180"""
    if str(dia)=="2" and d and max(k[0] for k in d)<=90: return {(k[0]+90,k[1]):v for k,v in d.items()}
    return d
# ---- conteudo: letras declaradas "incorretas" na resolucao (a certa e a que sobra)
RINC=re.compile(r"Alternativas?\s+([a-eA-E](?:\s*(?:,|e|ou)\s*[a-eA-E])*)\s*:\s*incorret",re.I)
def corretas(pdf):
    """{(num,idioma): conjunto de letras que sobram depois de tirar as 'incorretas'} (so quando a resolucao lista >=3 incorretas)"""
    t=texto_b(pdf); idi=None; res={}
    marc=[(m.start(),m) for m in re.finditer(r"(?:QUEST[ÃA]O|Quest[ãa]o)\s+0*(\d{1,3})\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)",t,re.I)]
    for k,(pos,m) in enumerate(marc):
        if m.group(2): idi="inglês" if m.group(2).lower().startswith("ing") else "espanhol"; continue
        n=int(m.group(1)); fim=marc[k+1][0] if k+1<len(marc) else len(t)
        seg=t[pos:fim]; inc=set()
        for mm in RINC.finditer(seg): inc|={x.strip().upper() for x in re.split(r"\s*(?:,|\be\b|\bou\b)\s*",mm.group(1)) if x.strip()}
        if len(inc)>=3: res[(n,idi if n<=5 else None)]=set("ABCDE")-inc
    return res
# ---- por prova (pid do catalogo)
def dia_pdf(pdf):
    """dia que o proprio PDF diz ser (cabecalho; senao pela area): '1' / '2' / None"""
    t=subprocess.run(["pdftotext","-l","3",pdf,"-"],capture_output=True,text=True).stdout
    m=re.search(r"(?i)\bdia\s*[:|]?\s*([12])\b|\b([12])\s*[ºo°]\s*dia\b",t)
    if m: return m.group(1) or m.group(2)
    if re.search(r"(?i)Linguagens,?\s+C[óo]digos",t): return "1"
    if re.search(r"(?i)Ci[êe]ncias da Natureza|Matem[áa]tica e suas",t): return "2"
    return None
def pdfs_gab(pid):
    sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT
    c=CAT[pid]; ids=(c.get("gabarito_ids") or "").split()+(c.get("resolucao_ids") or "").split()
    return [R+"/"+CAT[g]["caminho"] for g in dict.fromkeys(ids)]
def le_final(pid,detalhe=False):
    """gabarito final da prova: resolucao (A==B) e grade (quando existe) tem de concordar; chave com desacordo fica de fora"""
    sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT
    dia=CAT[pid].get("dia"); fontes={}; info={"fontes":[],"conflitos":[]}
    for pdf in pdfs_gab(pid):
        n=os.path.basename(pdf)
        _d=dia_pdf(pdf)
        if _d and dia and str(_d)!=str(dia): info["fontes"].append((n,f"IGNORADA: o PDF e do dia {_d}, a prova e do dia {dia}",0)); continue
        r,_=le_melhor(pdf)
        if r: fontes[n]=desloca(r,dia); info["fontes"].append((n,"resolucao",len(r)))
        else:
            g=grade(pdf); gb=grade(pdf,"b")
            g={k:v for k,v in g.items() if gb.get(k)==v}   # grade: duas leituras (pdftotext -layout e pymupdf) iguais
            if len(g)>=40: fontes[n]=desloca(g,dia); info["fontes"].append((n,"grade",len(g)))
    out={}
    for n,d in fontes.items():
        for k,v in d.items():
            if k in out and out[k]!=v: info["conflitos"].append((k,out[k],v)); out[k]=None
            elif k not in out: out[k]=v
    out={k:v for k,v in out.items() if v}
    return (out,info) if detalhe else out
if __name__=="__main__":
    for pdf in sys.argv[1:]:
        a,ca=le(pdf,"a"); b,cb=le(pdf,"b")
        dif=[k for k in set(a)|set(b) if a.get(k)!=b.get(k)]
        print(os.path.basename(pdf),"A",len(a),"B",len(b),"conf",len(ca),len(cb),"dif",len(dif),sorted(dif,key=str)[:8])

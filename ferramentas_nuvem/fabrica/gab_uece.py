#!/usr/bin/env python3
# Leitor do gabarito oficial da UECE (CEV-UECE). Devolve {(numero, idioma|None): letra|"anulada"} como o gab_enem/gab_upe.
# Formatos (confirmados nos PDFs):
#   A) 2024.1/2026.1 e anteriores: uma pagina por lingua ("LINGUA ESPANHOLA"), blocos "GABARITO 1..4", uma linha de numeros e
#      embaixo uma linha de letras.
#   B) 2025.2: tabela "Questao  Disciplina  Gab.1 Gab.2 Gab.3 Gab.4" (duas colunas de questoes por linha).
#   C) 2026.2: blocos "Gabarito n" por disciplina (Lingua Espanhola/Francesa/Inglesa lado a lado, numeros repetidos 78-85).
# "X" = "questao anulada de oficio". cor = numero do gabarito do caderno (padrao "1"). Dois leitores independentes:
#   le()  = por colunas do texto (pdftotext -layout);  le2() = por coordenadas das palavras (pdfplumber).
import re,subprocess,sys,collections
LING={"ESPANHOL":"espanhol","FRANCES":"francês","INGLES":"inglês"}
def _norm(s): return s.upper().replace("Ê","E").replace("Í","I").replace("É","E")
def _lingua(txt):
    n=_norm(txt)
    if not re.search(r"L[IÍ]NGUA",n): return None
    return "espanhol" if "ESPANHOL" in n else "francês" if "FRANCES" in n else "inglês" if "INGLES" in n else None
def _fecha(brutos,n_lang):
    """brutos: {(num,idioma|None):letra}. Numero igual nas 3 linguas vira (num,None)."""
    por=collections.defaultdict(dict)
    for (n,i),v in brutos.items(): por[n][i]=v
    g={}
    for n,d in por.items():
        if None in d: g[(n,None)]=d[None]; continue
        vs=set(d.values())
        if len(vs)==1 and len(d)>=n_lang: g[(n,None)]=vs.pop()
        else:
            for i,v in d.items(): g[(n,i)]=v
    return {k:("anulada" if v=="X" else v) for k,v in g.items()}
def _tabela(t,cor):
    """formato B"""
    col=int(cor)-1; b={}
    for L in t.split("\n"):
        for m in re.finditer(r"(\d{1,3})\s+((?:L[íi]ngua\s+\w+|[A-Za-zÀ-ÿ]+(?:\s[A-Za-zÀ-ÿ]+)?))\s+((?:[A-DX*]\s+){3}[A-DX*])(?=\s|$)",L):
            n=int(m.group(1)); ls=m.group(3).split(); v=ls[col]
            idi=_lingua(m.group(2)); b[(n,idi)]=("X" if v=="*" else v)
    return b
def le(pdf,cor=None):
    cor=str(cor) if cor and str(cor).isdigit() else "1"
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    if re.search(r"Gab\.?\s*1\s+Gab\.?\s*2",t): return _fecha(_tabela(t,cor),3)
    b={}; n_g=None; pag_lang=None; heads=[]
    paginas=t.split("\f")
    for pg in paginas:
        L=pg.split("\n"); pag_lang=None; n_g=None; heads=[]
        i=0
        while i<len(L):
            s=L[i]
            m=re.fullmatch(r"\s*GABARITO\s*(\d)\s*",s,re.I)
            if m: n_g=m.group(1); i+=1; continue
            if re.fullmatch(r"\s*L[IÍ]NGUA\s+(ESPANHOLA|FRANCESA|INGLESA)\s*",s,re.I): pag_lang=_lingua(s); i+=1; continue
            toks=[(mm.group(0),mm.start(),mm.end()) for mm in re.finditer(r"\S+",s)]
            if toks and len(toks)>=4 and all(re.fullmatch(r"\d{1,3}",x[0]) for x in toks):
                # linha de letras logo abaixo
                j=i+1
                while j<len(L) and not L[j].strip(): j+=1
                lt=[(mm.group(0),mm.start(),mm.end()) for mm in re.finditer(r"\S+",L[j])] if j<len(L) else []
                if lt and all(re.fullmatch(r"[A-DX]",x[0]) for x in lt) and len(lt)==len(toks):
                    pares=[(int(a[0]),b_[0]) for a,b_ in zip(toks,lt)]
                    # ordem das colunas (nao confia em alinhamento) -- confere com alinhamento por centro
                    cent=lambda x:(x[1]+x[2])/2
                    ok=all(abs(cent(a)-cent(b_))<=3.5 for a,b_ in zip(toks,lt))
                    ns=[p[0] for p in pares]
                    # grupos (recomeco da numeracao = outra lingua)
                    grupos=[[]]
                    for k,p in enumerate(pares):
                        if k and p[0]<=pares[k-1][0]: grupos.append([])
                        grupos[-1].append(p)
                    linguas=[h for h in sorted(heads) if h[1]]
                    for gi,gr in enumerate(grupos):
                        idi=pag_lang
                        if len(grupos)>1 and len(linguas)==len(grupos): idi=linguas[gi][1]
                        elif len(grupos)>1 and linguas: idi=linguas[min(gi,len(linguas)-1)][1]
                        if n_g==cor or (n_g is None and cor=="1"):
                            for n,v in gr: b.setdefault((n,idi),v)
                    i=j+1; continue
            # linha de titulos (disciplinas)
            hs=[(( mm.start()+mm.end())/2,_lingua(mm.group(0))) for mm in re.finditer(r"[A-Za-zÀ-ÿ]+(?: [A-Za-zÀ-ÿ]+)*",s)]
            hs=[h for h in hs if len(h[0:2])]
            hh=[]
            for mm in re.finditer(r"L[íi]ngua\s+(?:Espanhola|Francesa|Inglesa)|[A-Za-zÀ-ÿ]{4,}(?: [A-Za-zÀ-ÿ]+)*",s):
                hh.append(((mm.start()+mm.end())/2,_lingua(mm.group(0))))
            if hh and not re.search(r"\d",s) and "GABARITO" not in s.upper(): heads=hh
            i+=1
    return _fecha(b,3)
def le2(pdf,cor=None):
    """segunda leitura, independente: palavras com coordenadas (pdfplumber)"""
    import pdfplumber
    cor=str(cor) if cor and str(cor).isdigit() else "1"
    b={}
    with pdfplumber.open(pdf) as P:
        txt="\n".join((p.extract_text() or "") for p in P.pages)
        if re.search(r"Gab\.?\s*1\s+Gab\.?\s*2",txt):
            col=int(cor)-1
            for p in P.pages:
                ws=p.extract_words(use_text_flow=False,keep_blank_chars=False)
                linhas=collections.defaultdict(list)
                for w in ws: linhas[round(w["top"]/3)].append(w)
                for k,lw in linhas.items():
                    lw.sort(key=lambda w:w["x0"]); tx=[w["text"] for w in lw]
                    # procura: numero ... 4 letras
                    idx=[a for a,x in enumerate(tx) if re.fullmatch(r"\d{1,3}",x) and a+4<len(tx) and all(re.fullmatch(r"[A-DX*]",y) for y in tx[len(tx)-1:len(tx)])]
                    s=" ".join(tx)
                    for m in re.finditer(r"(\d{1,3})\s+((?:L[íi]ngua\s+\w+|[A-Za-zÀ-ÿ]+(?:\s[A-Za-zÀ-ÿ]+)?))\s+((?:[A-DX*]\s+){3}[A-DX*])(?=\s|$)",s):
                        v=m.group(3).split()[col]; b[(int(m.group(1)),_lingua(m.group(2)))]=("X" if v=="*" else v)
            return _fecha(b,3)
        for p in P.pages:
            ws=p.extract_words(); lines=collections.defaultdict(list)
            for w in ws: lines[round(w["top"]/2)].append(w)
            ks=sorted(lines); rows=[sorted(lines[k],key=lambda w:w["x0"]) for k in ks]
            ptxt=p.extract_text() or ""
            n_g=None; pag_lang=None; heads=[]
            for ri,r in enumerate(rows):
                s=" ".join(w["text"] for w in r)
                m=re.fullmatch(r"(?i)GABARITO\s*(\d)",s.strip())
                if m: n_g=m.group(1); continue
                if re.fullmatch(r"(?i)L[IÍ]NGUA\s+(ESPANHOLA|FRANCESA|INGLESA)",s.strip()):
                    pag_lang=_lingua(s); continue
                if len(r)>=4 and all(re.fullmatch(r"\d{1,3}",w["text"]) for w in r) and ri+1<len(rows):
                    nx=rows[ri+1]
                    if all(re.fullmatch(r"[A-DX]",w["text"]) for w in nx) and len(nx)==len(r):
                        pares=[(int(w["text"]),y["text"],0) for w,y in zip(r,nx)]   # mesma quantidade: pareia pela ordem
                        grupos=[[]]
                        for k,pp in enumerate(pares):
                            if k and pp[0]<=pares[k-1][0]: grupos.append([])
                            grupos[-1].append(pp)
                        linguas=[h for h in sorted(heads) if h[1]]
                        for gi,gr in enumerate(grupos):
                            idi=pag_lang
                            if len(grupos)>1 and linguas: idi=linguas[min(gi,len(linguas)-1)][1]
                            if n_g==cor or (n_g is None and cor=="1"):
                                for n,v,_ in gr: b.setdefault((n,idi),v)
                    continue
                if not re.search(r"\d",s) and "GABARITO" not in s.upper():
                    hh=[]; cur=[]
                    for w in r:
                        if cur and w["x0"]-cur[-1]["x1"]>12: hh.append(cur); cur=[]
                        cur.append(w)
                    if cur: hh.append(cur)
                    hd=[]
                    for g in hh:
                        tx=" ".join(w["text"] for w in g); hd.append(((g[0]["x0"]+g[-1]["x1"])/2,_lingua(tx)))
                    heads=hd
    return _fecha(b,3)
if __name__=="__main__":
    f=le2 if "-2" in sys.argv else le
    a=[x for x in sys.argv[1:] if x!="-2"]
    g=f(a[0],a[1] if len(a)>1 else None)
    for k,v in sorted(g.items(),key=lambda x:(x[0][0],str(x[0][1]))): print(k[0],k[1] or "-",v)

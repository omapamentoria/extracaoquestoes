# UNEMAT 2006-2012: gabaritos antigos.
#  2006-2007: grade de quadrados (um █ por questão na coluna da letra; cinco █ = questão anulada).
#  2008-2012: tabela "Questão n / letra" por disciplina (leitura A: pdftotext por linhas; leitura B: pdfplumber por posição).
# le(pdf,caderno) devolve {(numero,idioma|None):letra|"anulada"} do caderno I ou II.
import re,subprocess,unicodedata,collections
def _sem(s): return unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
def _cad_de(txt): m=re.findall(r"CADERNO\s+(I{1,2}|0?[12])\b",txt); return m
def grade(pdf):
    """2006-2007: leitura pela posição das marcas (█ ou X) sob as letras A-E (pdfplumber). Cinco marcas = anulada."""
    import pdfplumber
    g={}
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words()
        hdr=[w for w in ws if w["text"]=="QUESTÃO"]
        if not hdr: continue
        grupos=[]
        for h in hdr:
            letras={w["text"]:w["x0"] for w in ws if len(w["text"])==1 and w["text"] in "ABCDE" and abs(w["top"]-h["top"])<4 and h["x0"]<w["x0"]<h["x0"]+170}
            if len(letras)!=5: raise SystemExit(f"grade: cabeçalho sem 5 letras em {pdf}")
            grupos.append((h["x0"],letras))
        marcas=[w for w in ws if w["text"] in ("█","X","x")]
        nums=[w for w in ws if re.fullmatch(r"\d{2}\*{0,2}",w["text"]) and 1<=int(w["text"].rstrip("*"))<=60]
        for n in nums:
            gx,letras=min(grupos,key=lambda gg:abs(gg[0]-n["x0"]))
            if abs(gx-n["x0"])>45: continue
            ms=[w for w in marcas if abs(w["top"]-n["top"])<4 and gx<=w["x0"]<gx+175]
            if not ms: continue
            ls=sorted({min(letras,key=lambda L:abs(letras[L]-w["x0"])) for w in ms})
            nn=int(n["text"].rstrip("*"))
            if len(ms)==5: ls=list("ABCDE")
            g[(nn,None)]="anulada" if len(ls)==5 else (ls[0] if len(ls)==1 else "?"+"".join(ls))
    return g
def _toks(txt):
    txt=re.sub(r"(\d)\s*\*+",r"\1",txt); txt=re.sub(r"(?<=[A-Za-z])\*+","",txt)
    L=[[w for w in l.split() if w not in ("Questão","DISCIPLINA")] for l in txt.split("\n") if l.strip()]
    return [l for l in L if l]
def tabela_a(pdf):
    """2008-2012 (leitura A): linhas de números seguidas da linha de respostas. Devolve {(caderno,n,idioma):letra}."""
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    L=_toks(t); out={}; cad=None
    for k,l in enumerate(L):
        m=re.search(r"CADERNO\s+(I{1,2})\b",_sem(" ".join(l)).upper())
        if m: cad=m.group(1)
        if len(l)>=5 and all(re.fullmatch(r"\d{1,2}",x) for x in l):
            nums=[int(x) for x in l]
            for kk in range(k+1,min(k+3,len(L))):
                ans=[x for x in L[kk] if re.fullmatch(r"(ANULADA|Anulada|NULA|[A-E])",x)]
                if len(ans)==len(nums):
                    ctx=_sem(" ".join(" ".join(z) for z in L[kk:kk+4]))
                    idi="inglês" if "ingl" in ctx else ("espanhol" if "espan" in ctx else None)
                    for n,a in zip(nums,ans): out[(cad,n,idi)]="anulada" if len(a)>1 else a
                    break
    return out
def tabela_b(pdf):
    """Leitura B (pdfplumber, por posição das colunas): vale também para o layout quebrado de 2012/1."""
    import pdfplumber
    out={}; cad=None
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); txt=" ".join(w["text"] for w in ws)
        for m in re.finditer(r"CADERNO\s+(I{1,2})\b",txt): cad=m.group(1)
        # tokens de resposta
        A=[w for w in ws if re.fullmatch(r"(ANULAD|ANULADA|Anulada|NULA|[A-E])\*{0,2}",w["text"]) and w["x0"]>150]
        # tira o 'A' solto abaixo de um ANULAD
        anul=[w for w in A if w["text"].upper().startswith(("ANULAD","NULA"))]
        A=[w for w in A if not (w["text"]=="A" and any(abs(w["x0"]-z["x0"])<8 and 0<w["top"]-z["top"]<16 for z in anul))]
        # colunas: x das respostas (10 colunas)
        linhas=[]
        for w in sorted(A,key=lambda w:w["top"]):
            for ln in linhas:
                if abs(ln["top"]-w["top"])<=7: ln["w"].append(w); break
            else: linhas.append({"top":w["top"],"w":[w]})
        for ln in linhas:
            if len(ln["w"])!=10: continue
            ln["w"].sort(key=lambda w:w["x0"])
            top=ln["top"]
            # números acima (até 90pt) e abaixo do rótulo; início = menor número do bloco
            nums=[int(w["text"].rstrip("*")) for w in ws if re.fullmatch(r"\d{1,2}\*{0,2}",w["text"]) and top-95<w["top"]<top and w["x0"]>150]
            nums=[n for n in nums if n>=1]
            # se há linha anterior de respostas muito próxima, limita
            prev=[l["top"] for l in linhas if l["top"]<top]
            if prev: nums=[int(w["text"].rstrip("*")) for w in ws if re.fullmatch(r"\d{1,2}\*{0,2}",w["text"]) and max(prev)+20<w["top"]<top and w["x0"]>150]
            if not nums: continue
            ini=min(nums)
            lab=_sem(" ".join(w["text"] for w in ws if top-12<w["top"]<top+14 and w["x0"]<150))
            idi="inglês" if "ingl" in lab else ("espanhol" if "espan" in lab else None)
            for i,w in enumerate(ln["w"]):
                ch=(cad,ini+i,idi)
                while ch in out: ch=(cad,ini+i,(ch[2] or "")+"#")
                out[ch]="anulada" if len(w["text"].rstrip("*"))>1 else w["text"].rstrip("*")
    return out
def _ocorr(t):
    """{(cad,n,idioma):v} -> {(cad,n,k):(idioma,v)} onde k = ordem de aparição do número (idioma repetido)."""
    c=collections.Counter(); o={}
    for (cad,n,i),v in t.items(): o[(cad,n,c[(cad,n)])]=(i,v); c[(cad,n)]+=1
    return o
def le(pdf,caderno,leitura="a",ano=None):
    """Devolve {(n,idioma):letra} do caderno ('I' ou 'II'). Leitura A grava; B (pdfplumber) confere."""
    if ano and ano<=2007:
        g=grade(pdf)
        if any(str(v).startswith("?") for v in g.values()): raise SystemExit("grade com mais de um quadrado em questão: "+str({k:v for k,v in g.items() if str(v).startswith('?')}))
        return g
    a=tabela_a(pdf)
    if leitura=="a" and a: return {(n,i):v for (c,n,i),v in a.items() if c==caderno}
    b=tabela_b(pdf)
    if leitura=="b" and a:   # idioma pela ordem lida em A (rótulos de língua)
        oa=_ocorr(a); ob=_ocorr(b); b2={}
        for (c,n,k),(i,v) in ob.items(): b2[(c,n,oa.get((c,n,k),(i,0))[0])]=v
        b=b2
    return {(n,i):v for (c,n,i),v in b.items() if c==caderno}

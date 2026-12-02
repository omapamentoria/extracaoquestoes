# UNITINS mutirao: leitor proprio de coluna (texto + sublinhado <u> + expoente <sup>/indice <sub> + fontes), para as provas em que o extrator embaralhou colunas.
import pdfplumber,re,sys,gzip,json,collections
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unitins"]
from catalogo import CAT
from _colunas import gutter,R
VOC=collections.Counter(json.load(gzip.open(R+"/_banco/vocab.json.gz","rt",encoding="utf-8")))
DUVIDAS=[]
def junta(a,b):
    """a termina em '-' (quebra de linha), b comeca a linha seguinte"""
    wa=re.findall(r"[A-Za-zÀ-ÿ]+-$",a); wb=re.findall(r"^[A-Za-zÀ-ÿ]+",b)
    if not wa or not wb: return a+b
    s1,s2=wa[0][:-1].lower(),wb[0].lower()
    j,h=VOC.get(s1+s2,0),VOC.get(s1+"-"+s2,0)
    if s2 in("se","lo","la","los","las","lhe","lhes","me","te","nos","vos","o","a","os","as") and s1[-1:]!="":
        if h>=j or j==0: return a+b
    if j>h: return a[:-1]+b
    if h>j: return a+b
    DUVIDAS.append((s1,s2)); return a[:-1]+b
def _compoe(wl,unders):
    wl=sorted(wl,key=lambda w:w["x0"]); body=sorted(w["size"] for w in wl)[len(wl)//2]
    base=sorted(w["top"] for w in wl if w["size"]>=body*0.85); bt=base[len(base)//2] if base else wl[0]["top"]
    out="";prev=None;u=False
    for w in wl:
        un=any(a-0.5<=(w["x0"]+w["x1"])/2<=b+0.5 and w["top"]+0.6*w["size"]<=y<=w["bottom"]+3 for (a,b,y) in unders)
        t=w["text"]; small=w["size"]<body*0.8 and body>=7.5
        if small: t="<sup>%s</sup>"%t if w["top"]<bt-0.5 else "<sub>%s</sub>"%t
        glue=prev is not None and small and w["x0"]-prev["x1"]<2.5
        if u and not un: out+="</u>"; u=False
        sep="" if (prev is None or glue) else " "
        if un and not u: out+=sep+"<u>"; u=True; sep=""
        out+=sep+t; prev=w
    if u: out+="</u>"
    out=out.replace("</sup><sup>","").replace("</sub><sub>","")
    return dict(txt=out,raw=" ".join(w["text"] for w in wl),size=body,x0=wl[0]["x0"],x1=wl[-1]["x1"],top=min(w["top"] for w in wl))
def linhas(pid,paginas,excl=None):
    """lista de (pagina,lado,dict) em ordem de leitura. lado 0/1 = coluna esquerda/direita, 2 = linha de largura total. Faixas: linha de largura total separa blocos; em cada bloco, esquerda e depois direita."""
    L=[]
    with pdfplumber.open(f"{R}/{CAT[pid]['caminho']}") as pdf:
        for pn in paginas:
            pg=pdf.pages[pn-1]; g=gutter(pg)
            unders=[(r["x0"],r["x1"],r["bottom"]) for r in pg.rects if r["height"]<1.6 and r["width"]>3]+[(l["x0"],l["x1"],l["top"]) for l in pg.lines if abs(l["top"]-l["bottom"])<1.2]
            ws=pg.extract_words(x_tolerance=1.5,y_tolerance=3,extra_attrs=["size"])
            _mo=sorted(w["size"] for w in ws); _mo=collections.Counter(round(w["size"],1) for w in ws).most_common(1)[0][0] if ws else 10
            normais=[w for w in ws if w["size"]>=max(7.5,0.82*_mo)] or ws
            grupos=[]
            for w in sorted(normais,key=lambda w:(w["top"],w["x0"])):
                for l in grupos:
                    if abs(l["top"]-w["top"])<4 and abs(l["bot"]-w["bottom"])<4: l["ws"].append(w); break
                else: grupos.append(dict(top=w["top"],bot=w["bottom"],ws=[w]))
            for w in ws:
                if w in normais: continue
                c=min(grupos,key=lambda l:abs((l["top"]+l["bot"])/2-(w["top"]+w["bottom"])/2),default=None)
                if c is not None and abs((c["top"]+c["bot"])/2-(w["top"]+w["bottom"])/2)<9: c["ws"].append(w)
                else:
                    for l in grupos:
                        if l["top"]>=w["top"]-4 and abs(l["top"]-w["top"])<4 and abs(l["bot"]-w["bottom"])<4 and l not in [c]: pass
                    novo=[l for l in grupos if abs(l["top"]-w["top"])<3 and l.get("pq")]
                    if novo: novo[0]["ws"].append(w)
                    else: grupos.append(dict(top=w["top"],bot=w["bottom"],ws=[w],pq=True))
            lin=[]  # (kind, dict)
            for l in grupos:
                wl=sorted(l["ws"],key=lambda w:w["x0"])
                cruza=any(w["x0"]<g-1 and w["x1"]>g+1 for w in wl) or any(a["x1"]<=g<=b["x0"] and b["x0"]-a["x1"]<9 for a,b in zip(wl,wl[1:]))
                if cruza: lin.append((2,_compoe(wl,unders)))
                else:
                    e=[w for w in wl if w["x1"]<=g+1]; d=[w for w in wl if w["x0"]>=g-1]
                    if e: lin.append((0,_compoe(e,unders)))
                    if d: lin.append((1,_compoe(d,unders)))
            fulls=sorted([x for x in lin if x[0]==2],key=lambda x:x[1]["top"])
            cortes=[x[1]["top"] for x in fulls]
            def banda(t): return sum(1 for c in cortes if c<=t-0.01)
            seq=[]
            for k,d in lin:
                seq.append((banda(d["top"]) if k!=2 else banda(d["top"]),0 if k==2 else k if False else (0 if k==2 else k+1),d["top"],k,d))
            # banda i: antes de i-esima linha full; ordem: bloco(banda) , dentro: full da banda primeiro
            seq=[]
            for k,d in lin:
                b=banda(d["top"]) if k!=2 else cortes.index(d["top"])+1
                ordem=0 if k==2 else (1 if k==0 else 2)
                seq.append((b,ordem,d["top"],k,d))
            for b,o,t,k,d in sorted(seq,key=lambda x:(x[0],x[1],x[2])): L.append((pn,k,d))
    return L
RE_HDR=re.compile(r"^\W*(?:Q)?UEST[ÃA]O\s+(\d+)\s*$",re.I)
RE_ITEM=re.compile(r"^(?:[IVX]{1,4}\.|[A-E]\)|\([IVX]+\))\s*")
RE_ALT=re.compile(r"^\(?([A-E])[\).]\s*(.*)$")
def blocos(pid,paginas=None,skip=None):
    """{num: [(pn,lado,linha)]}"""
    import pdfplumber as _p
    with _p.open(f"{R}/{CAT[pid]['caminho']}") as pdf: n=len(pdf.pages)
    L=linhas(pid,paginas or range(1,n+1)); out={}; cur=None
    for pn,lado,d in L:
        if skip and skip(pn,lado,d): continue
        m=RE_HDR.match(d["raw"])
        if m: cur=int(m.group(1)); out.setdefault(cur,[]); continue
        if re.fullmatch(r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ ]{1,14}",d["raw"]) and len(d["raw"])<=14: continue   # faixa da disciplina cortada
        if re.match(r"^Vestibular Unitins",d["raw"]): continue
        if cur is not None: out[cur].append((pn,lado,d))
    return out
def monta(ls,corpo=None):
    """linhas de uma questao -> dict(statement,fontes,alternativas). Fonte = linhas de letra bem menor que o corpo."""
    if not ls: return None
    sizes=sorted(d["size"] for _,_,d in ls); corpo=corpo or sizes[len(sizes)//2]
    colmax={}
    for pn,lado,d in ls: colmax[(pn,lado)]=max(colmax.get((pn,lado),0),d["x1"])
    paras=[];fontes=[];alts=[];cur=None;prev=None;modo="st"
    def novo(txt,kind="p"):
        nonlocal cur
        cur=[txt,kind]; (alts if kind=="alt" else paras).append(cur)
    for pn,lado,d in ls:
        t=d["txt"]; ehfonte=d["size"]<corpo-0.9 and not re.search(r"<su[bp]>",t)
        m=RE_ALT.match(d["raw"]) if d["x0"]<colmax[(pn,lado)] else None
        mA=re.match(r"^([A-E])\)\s",d["raw"])
        short=prev is not None and (prev[2]["x1"]<colmax[(prev[0],prev[1])]-16) and prev[:2]==(pn,lado)
        if ehfonte:
            if prev is not None and prev[3]=="f": fontes[-1]=fontes[-1].rstrip()+" "+t
            else: fontes.append(t); paras.append(["{{fonte:%d}}"%len(fontes),"f"])
            prev=(pn,lado,d,"f"); continue
        if mA:
            modo="alt"; alts.append([t,"alt"]); cur=alts[-1]
        elif modo=="alt" and not (short and False):
            # continuacao da alternativa (ou paragrafo novo depois da E: so se a anterior foi curta e termina frase)
            if prev and prev[3]=="alt" and short and re.search(r"[.!?]$",re.sub("<[^>]+>","",cur[0])) and cur is alts[-1] and False: pass
            cur[0]=junta(cur[0],t) if cur[0].endswith("-") and t[:1].islower() else (cur[0]+t if cur[0].endswith("-") and t[:1]=="-" else cur[0]+" "+t)
        else:
            if RE_ITEM.match(d["raw"]) or prev is None or prev[3]=="f" or short or (prev[3]!="p") :
                paras.append([t,"p"]); cur=paras[-1]
            else:
                a=cur[0]
                if a.endswith("-") and t[:1]=="-": cur[0]=a[:-1]+t[0:] if False else a+t[1:] if False else a[:-1]+"-"+t[1:]
                elif a.endswith("-") and t[:1].islower(): cur[0]=junta(a,t)
                else: cur[0]=a+" "+t
        prev=(pn,lado,d,"alt" if modo=="alt" else "p")
    st="\n\n".join(p[0].strip() for p in paras)
    return dict(statement=st,fontes=fontes,alternativas=[(re.match(r"^([A-E])\)\s*(.*)$",a[0],re.S).group(1),re.match(r"^([A-E])\)\s*(.*)$",a[0],re.S).group(2).strip()) for a in alts if re.match(r"^([A-E])\)\s*(.*)$",a[0],re.S)])

RE_BASE=re.compile(r"^(?:Texto|Textos?)\s+(?:para|I\b)|^Leia\s+(?:o|os)\s+texto|^Para\s+responder\s+as\s+quest|^Texto\s+para|^Observe|^Leia\b")
def corta_base(ls):
    """separa o texto-base das proximas questoes que vem depois da alternativa E: (linhas da questao, linhas do texto-base seguinte)"""
    iE=None
    for k,(pn,lado,d) in enumerate(ls):
        if re.match(r"^E\)\s",d["raw"]): iE=k
    if iE is None: return ls,[]
    for k in range(iE+1,len(ls)):
        pn,lado,d=ls[k]; 
        if RE_BASE.match(d["raw"]): return ls[:k],ls[k:]
    return ls,[]

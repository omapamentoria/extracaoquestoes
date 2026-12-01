# Gabarito oficial da UFU (1ª fase): tabela com um par "questão letra" por tipo de prova (Tipo 1, 2, 3, 4), por linha.
# le(pdf,tipo=1) -> {(numero,bloco): letra}; bloco=1 normalmente; numeros repetidos (língua estrangeira: espanhol/inglês) ganham bloco 2.
# langs(pdf) -> ordem dos rótulos de língua na tabela (['espanhol','inglês']). Leitura B (le_b) independente: por posição de coluna (pdfplumber).
import re,subprocess,collections
LET=r"(?:[A-E]|N\*|\*N|\*|N|ANULAD[OA]|Anulad[oa])"
def _v(x): return "anulada" if "*" in x or x=="N" or x.lower().startswith("anulad") else x
def texto(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def ntipos(t):
    m=re.findall(r"(?i)\btipo\s*0?([1-4])\b",t[:3000]); return max(map(int,m)) if m else 1
def le(pdf,tipo=1,tab=None):
    """{(numero,bloco): letra}. A tabela recomeça no numero 1: gabarito de dois dias no mesmo PDF (2009-2013) tem duas tabelas (tab=1 dia 1, tab=2 dia 2).
    tab=None: a do dia (decidida por quem chama); aqui, 1 por padrão. Numeros repetidos dentro da tabela (língua estrangeira) ganham bloco 2."""
    t=texto(pdf); k=ntipos(t); tabs=[]; cur=None; ult=0; vis=None
    for L in t.split("\n"):
        pr=re.findall(r"(?<![\w.,/])(\d{1,3})\s+("+LET+r")(?![\w])",L)
        if not pr or len(pr)<k: continue
        for i0 in range(0,len(pr)-k+1,k):   # varios blocos de k pares na mesma linha (2017: 3 blocos Tipo1/Tipo2)
            grp=pr[i0:i0+k]
            if len({n for n,_ in grp})!=1: continue
            n=int(grp[0][0])
            if n==1 and ult>1: cur=None
            if cur is None: cur={}; tabs.append(cur); vis=collections.Counter()
            vis[n]+=1; cur[(n,vis[n])]=_v(grp[tipo-1][1]); ult=n
    return tabs if tab=="todas" else (tabs[(tab or 1)-1] if len(tabs)>=(tab or 1) else {})
def langs(pdf):
    t=texto(pdf); return [("inglês" if x.lower().startswith("ingl") else "espanhol") for x in re.findall(r"(?i)\b(espanhol|ingl[eê]s)\b",t)]

# Letras que existem no PDF do gabarito só como desenho (sem camada de texto), lidas à mão olhando a tabela da página (Tipo 1)
MANUAL={("P9448",20,1):"B",("P9448",59,1):"C",("P9455",59,1):"C",("P9380",17,1):"D",("P9380",24,1):"C",("P9380",52,1):"A",("P9380",59,1):"D"}   # 2017: linha da tabela partida em duas (Tipo 1 na primeira)
TIPO={}   # pid da prova -> tipo do caderno (padrão 1)
def ntabelas(pdf,tipo=1): return len(le(pdf,tipo,"todas"))
def le_g(gpid,pdf,tipo=1,dia=None):
    tab=int(dia) if dia and ntabelas(pdf,tipo)>=2 else 1
    g=le(pdf,tipo,tab)
    if gpid=="P9369" and (24,1) in g and (24,2) not in g:   # 2015 dia 2: a linha 24 do ESPANHOL saiu deslocada no texto do PDF ("A D A A" numa linha à parte): Tipo 1 = A
        g[(24,2)]=g[(24,1)]; g[(24,1)]="A"
    for (p,n,b),v in MANUAL.items():
        if p==gpid and (n,b) not in g: g[(n,b)]=v
    return g
def langs_unicas(pdf):
    out=[]
    for x in langs(pdf):
        if x not in out: out.append(x)
    return out
ES=("el","los","las","una","del","para","con","por","pero","más","su","sus","se","lo","es","como","muy","este","esta")
EN=("the","of","and","to","is","in","that","for","with","are","as","was","by","this","from","which","an","be","has")
def idioma_bloco(qs):
    import re
    t=" ".join((q.get("enunciado","")+" "+" ".join(a.get("texto","") for a in q.get("alternativas",[]))).lower() for q in qs)
    w=re.findall(r"[a-záéíóúñü]+",t); es=sum(w.count(x) for x in ES); en=sum(w.count(x) for x in EN)
    return "espanhol" if es>en else "inglês"
PRE={"P9415":("espanhol",47,47),"P9396":("espanhol",22,30)}   # pid: (idioma, de, ate) das questões de língua que o extrator não marcou
def aplica(qs,pid,gpid,gpdf,tipo=1,dia=None):
    """marca idioma e id (-ESP/-ING) nas questões de língua estrangeira (numeros repetidos) e devolve o mapa do oficial {(numero,idioma|None): letra}"""
    g=le_g(gpid,gpdf,tipo,dia); ls=langs_unicas(gpdf)
    for q in qs:   # língua que o extrator deixou sem idioma (conferido à mão no PDF)
        pre=PRE.get(pid)
        if pre and not q.get("idioma") and pre[1]<=q["numero"]<=pre[2]: q["idioma"]=pre[0]
    vis=collections.Counter(); blocos=collections.defaultdict(list)
    for q in qs:
        n=q["numero"]; vis[n]+=1; blocos[(n,vis[n])].append(q)
    dup={n for n,c in vis.items() if c>1}
    # blocos de línguas: ocorrência 1 e 2 dos números repetidos
    lang_do_bloco={}
    for b in (1,2):
        grupo=[q for n in dup for q in blocos[(n,b)]]
        if grupo: lang_do_bloco[b]=next((q["idioma"] for q in grupo if q.get("idioma")),None) or idioma_bloco(grupo)
    out={}; vis=collections.Counter()
    for q in qs:
        n=q["numero"]; vis[n]+=1; b=vis[n]
        if n in dup:
            L=lang_do_bloco[b]; gb=(ls.index(L)+1) if L in ls and len(ls)>=2 else b
            q["idioma"]=L; q["id"]=f"{pid}-Q{n:03d}-{'ING' if L=='inglês' else 'ESP'}"
            o=g.get((n,gb)); out[(n,L)]=o
            if o is not None: q["gabarito"]=None if o=="anulada" else o; q["anulada"]=(o=="anulada"); q["alertas"]=[w for w in q.get("alertas",[]) if w!="sem gabarito"]
        else:
            o=g.get((n,1)); out[(n,None)]=o
            if q.get("gabarito") is None and not q.get("anulada") and o not in (None,"anulada"): q["gabarito"]=o; q["alertas"]=[w for w in q.get("alertas",[]) if w!="sem gabarito"]   # extrator não leu a letra (ex.: letra só desenhada no PDF, conferida à mão em MANUAL)
            if o=="anulada": q["gabarito"]=None; q["anulada"]=True; q["alertas"]=[w for w in q.get("alertas",[]) if w!="sem gabarito"]
    return out,lang_do_bloco,ls

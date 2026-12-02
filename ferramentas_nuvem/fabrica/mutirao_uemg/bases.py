#!/usr/bin/env python3
# UEMG: monta textos-base a partir do texto do PDF (pdftotext -layout), por faixa de linhas dada em mutirao_uemg/bases/<PID>.json
# [{"k":"T1","de":"regex da 1a linha","ate":"regex da ultima linha","questoes":[1,2],"pagina":9, "paragrafos":"recuo|linha"}]
# Parágrafo novo = linha com recuo maior que o corpo; linha curta de poema mantém a quebra; hífen no fim da linha: junta sem hífen,
# salvo palavra que o proprio texto da prova escreve com hífen (levá-los) ou terminando em pronome (-lo, -la, -se, -lhe...).
import re,sys,json,subprocess,os,collections
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
PRON=re.compile(r"^(lo|la|los|las|se|lhe|lhes|me|te|nos|vos|o|a|os|as|lo-|ia|iam|ei|ás|á|ão)\b",re.I)
DUAS_COLUNAS={"P8484":None}   # PIDs cujas paginas tem duas colunas (ou duas paginas lado a lado): le metade esquerda e direita de cada pagina, nessa ordem
def layout(pid):
    if pid in DUAS_COLUNAS: return layout2(pid)
    return subprocess.run(["pdftotext","-layout",R+"/"+CAT[pid]["caminho"],"-"],capture_output=True,text=True).stdout.replace("\xad","").replace("\x18","9").split("\n")
def junta_hifen(a,b,corpus):
    m=re.search(r"([A-Za-zÀ-ÿ]+)-$",a)
    if re.search(r"(http|www\.|<[^>]*$)",a.split(" ")[-1]) or re.search(r"(https?://|www\.)\S*-$",a): return a+b   # URL quebrada na linha: cola sem espaco, mantem o hifen
    if not m: return a+" "+b
    w1=m.group(1); mb=re.match(r"^([A-Za-zÀ-ÿ]+)(.*)",b)
    if not mb: return a+" "+b
    w2=mb.group(1); ligado=w1+w2; comhif=w1+"-"+w2
    if comhif.lower() in corpus and ligado.lower() not in corpus: return a+b
    if re.fullmatch(r"(lo|la|los|las|se|lhe|lhes|me|te|nos|vos|o|a|os|as)",w2.lower()) or re.fullmatch(r"(ia|iam|ei|ás|á|ão|emos)",w2.lower()) and False: return a+b          # levá-los, dar-se
    if ligado.lower() in corpus: return a[:-1]+b
    return a[:-1]+b     # padrao: hifen de quebra de linha
RUIDO=re.compile(r"^\s*(Vestibular UEMG.*|VESTIBULAR UEMG\s*/\s*\d{4}.*|PROCESSO SELETIVO.*|UEMG\s*-\s*PROCESSO.*|UEMG|_{8,}\s*|[•·]\s*\d+\s*[•·].*|\f)\s*$")
def limpa_ruido(seg):
    out=[]
    for k,l in enumerate(seg):
        t=l.strip()
        if RUIDO.match(l) or re.search(r"Vestibular UEMG \|\d{4}\s*([•·]\s*\d+\s*[•·])?\s*$",l) or re.match(r"^[•·]\s*\d+\s*[•·]\s+Vestibular",t): continue
        if re.fullmatch(r"\d{1,3}",t) and k+1<len(seg) and re.match(r"^\s*VESTIBULAR UEMG",seg[k+1]): continue   # numero da pagina antes do rodape
        if re.fullmatch(r"\d{1,3}",t) and k>0 and re.match(r"^\s*(VESTIBULAR UEMG|_{8,})",seg[k-1]): continue
        out.append(l)
    return out
def bloco(L,i0,i1,corpus):
    seg=limpa_ruido([l for l in L[i0:i1+1]])
    seg=[l for l in seg if not re.match(r"^\s*(Vestibular UEMG.*|•\s*\d+\s*•.*|\f)\s*$",l) and not re.search(r"Vestibular UEMG \|\d{4}\s*(•\s*\d+\s*•)?\s*$",l) ]
    seg=[re.sub(r"\s+•\s*\d+\s*•\s*$","",l) for l in seg]
    ind=[len(l)-len(l.lstrip()) for l in seg if l.strip()]
    if not ind: return ""
    base=min(ind); med=sorted(len(l.strip()) for l in seg if l.strip())[len([1 for l in seg if l.strip()])//2]
    verso=med<60 and max(len(l.strip()) for l in seg if l.strip())<78; maxlen=max(len(l.strip()) for l in seg if l.strip())
    paras=[]; cur=[]
    for l in seg:
        if not l.strip():
            if cur and verso: paras.append("\n".join(cur)); cur=[]
            elif cur and len(cur[-1])<0.72*maxlen: paras.append(cur); cur=[]   # fim de paragrafo (ultima linha curta); linha cheia = so quebra de pagina
            continue
        ident=len(l)-len(l.lstrip())
        titulo=ident>base+14
        if cur and re.match(r"^([A-ZÀ-Ú][A-ZÀ-Ú' .-]{2,}, [A-Z]\.|Fonte:|Dispon[ií]vel em)",l.strip()): paras.append(cur); cur=[]
        if cur and (titulo or ident>=base+2 and not verso) :
            paras.append(cur); cur=[]
        cur.append(l.strip())
        if titulo: paras.append(cur); cur=[]
    if cur: paras.append(cur)
    out=[]
    for p in paras:
        if isinstance(p,str): out.append(p); continue
        if verso: out.append("\n".join(p))
        else:
            t=p[0]
            for x in p[1:]: t=junta_hifen(t,x,corpus)
            out.append(t)
    return re.sub(r"(?<=\S)[ \t]{2,}(?=\S)"," ","\n\n".join(out))
def monta(pid,specs):
    L=layout(pid); corpus=set(w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]+-[A-Za-zÀ-ÿ]+|[A-Za-zÀ-ÿ]+","\n".join(L)))
    res={}
    for s in specs:
        i0=next(i for i,l in enumerate(L) if re.search(s["de"],l.strip()) and (s.get("apos",0)<=i))
        if "antes" in s: i1=next(i for i in range(i0+1,len(L)) if re.search(s["antes"],L[i].strip()))-1   # ate a linha anterior ao proximo cabecalho
        else: i1=next(i for i in range(i0,len(L)) if re.search(s["ate"],L[i].strip()))
        t=bloco(L,i0,i1,corpus)
        res[s["k"]]={"texto":t,"fontes":[],"imagens":s.get("imagens",[]),"paginas":s.get("paginas",[]),"questoes":[f"{n}" for n in s["questoes"]]}
    return res
if __name__=="__main__":
    pid=sys.argv[1]; sp=json.load(open(f"{R}/ferramentas_nuvem/fabrica/mutirao_uemg/bases/{pid}.json"))
    for k,v in monta(pid,sp).items(): print("##",k,v["questoes"]); print(v["texto"][:400],"...",v["texto"][-200:]); print()

def layout2(pid):
    import re as _re
    f=R+"/"+CAT[pid]["caminho"]; inf=subprocess.run(["pdfinfo",f],capture_output=True,text=True).stdout
    n=int(_re.search(r"Pages:\s+(\d+)",inf).group(1)); w=float(_re.search(r"Page size:\s+([\d.]+)",inf).group(1)); out=[]
    for pg in range(1,n+1):
        for x in (0,w/2):
            t=subprocess.run(["pdftotext","-f",str(pg),"-l",str(pg),"-layout","-x",str(int(x)),"-y","0","-W",str(int(w/2)+1),"-H","2000",f,"-"],capture_output=True,text=True).stdout
            out+=t.replace("\xad","").replace("\x18","9").split("\n")
    return out

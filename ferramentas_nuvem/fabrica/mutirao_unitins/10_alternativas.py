#!/usr/bin/env python3
# UNITINS P9652/P9654/P9657: reagrupa as alternativas a)-e) lado a lado (varias por linha) lendo as caixas de cada questao com pdfplumber e grava A-E em questoes.json (formato objetiva). Idempotente. Roda DEPOIS de 01,02,03 e DEPOIS de qualquer re-extracao. Uso: 10_alternativas.py [--relatorio]
import json,re,sys,gzip,pdfplumber
R="/home/user/extracaoquestoes"
PROVAS=[("P9652",2019),("P9654",2019),("P9657",2020)]
RE_M0=re.compile(r"^\s*(?:</?su[bp]>)*([a-eA-E])(?:</?su[bp]>)*\)\s*(?:</?su[bp]>)*\s*(.*)$",re.S)
class _R:
    def __init__(s,m): s.m=m
    def group(s,i): return s.m.group(i) if i==1 else re.sub(r"^(?:</su[bp]>\s*)+","",s.m.group(2))
def marcador(t):
    m=RE_M0.match(t); return _R(m) if m else None
VOC=None
def vocab():
    global VOC
    if VOC is None: VOC=json.load(gzip.open(f"{R}/_banco/vocab.json.gz"))
    return VOC
base_mid=[0]
def texto_caixa(cs,main):
    cs=sorted(cs,key=lambda c:c["x0"]); out=[]; prev=None
    for c in cs:
        t=c["text"]; pos="n"
        if c["size"]<main*0.88: pos="u" if (c["top"]+c["bottom"])/2<base_mid[0]-0.5 else "d"
        if prev is not None and c["x0"]-prev["x1"]>1.2 and t!=" " and out and out[-1][0]!=" ": out.append((" ","n"))
        out.append((t,pos)); prev=c
    s="";cur="n"
    for t,p in out:
        if p!=cur:
            if cur!="n": s+="</sup>" if cur=="u" else "</sub>"
            if p!="n": s+="<sup>" if p=="u" else "<sub>"
            cur=p
        s+=t
    if cur!="n": s+="</sup>" if cur=="u" else "</sub>"
    s=re.sub(r"(\s+)(</su[bp]>)",r"\2\1",s)
    return re.sub(r"\s+"," ",s).replace("</sup><sup>","").replace("</sub><sub>","").strip()
def le_questao(q,pdf):
    usados=set(); cx=[]
    for pg,bs in q["caixas"].items():
        page=pdf.pages[int(pg)-1]
        for b in bs:
            cs=[c for c in page.chars if b[0]-1<=(c["x0"]+c["x1"])/2<=b[2]+1 and b[1]-3<=(c["top"]+c["bottom"])/2<=b[3]+2.5 and (pg,id(c)) not in usados]
            for c in cs: usados.add((pg,id(c)))
            if not cs: continue
            main=max((c["size"] for c in cs if c["text"].strip()),default=10); gr=[c for c in cs if c["size"]>=main*0.88] or cs
            base_mid[0]=sum((c["top"]+c["bottom"])/2 for c in gr)/len(gr)
            cs.sort(key=lambda c:c["x0"]); grupos=[[cs[0]]]   # caixa que junta duas colunas (lacuna > 30pt): vira duas
            for c in cs[1:]:
                if c["x0"]-grupos[-1][-1]["x1"]>30: grupos.append([c])
                else: grupos[-1].append(c)
            for g in grupos:
                t=texto_caixa(g,main)
                if t: cx.append(dict(pg=int(pg),x=min(c["x0"] for c in g) if len(grupos)>1 else b[0],y=b[1],t=t))
    duas={pg for pg in {c["pg"] for c in cx} if any(300<=c["x"]<=312 for c in cx if c["pg"]==pg)}   # pagina de 2 colunas: a da direita comeca em x~304
    for c in cx: c["col"]=1 if (c["pg"] in duas and c["x"]>=300) else 0
    cx.sort(key=lambda c:(c["pg"],c["col"],round(c["y"]/3),c["x"]))
    return cx
K=lambda c:(c["pg"],c["col"],round(c["y"]/3))
def junta(a,b,notas):
    if a.endswith("-") and re.match(r"[a-zà-ú]",b):
        w1=re.search(r"([A-Za-zÀ-ÿ]+)-$",a); w2=re.match(r"[a-zà-ú]+",b)
        if w1 and w2:
            j=(w1.group(1)+w2.group(0)).lower()
            if j in vocab(): notas.append(f"hífen de quebra de linha tirado: {w1.group(1)}-{w2.group(0)} -> {j}"); return a[:-1]+b
            notas.append(f"HIFEN INCERTO mantido: {w1.group(1)}-{w2.group(0)}")
    return a+" "+b
def monta(cx):
    marc=[c for c in cx if marcador(c["t"])]
    if len(marc)!=5: return None,[],f"{len(marc)} marcadores: {[marcador(m['t']).group(1) for m in marc]}",[]
    L=[marcador(m["t"]).group(1).lower() for m in marc]; nota=[]
    if sorted(L)==list("abcde"): marc=sorted(marc,key=lambda m:marcador(m["t"]).group(1).lower())
    else:
        if len({round(m["y"]/3) for m in marc})<5: return None,[],f"letras fora de ordem em layout lado a lado: {L}",[]
        nota.append(f"o PDF numera as alternativas {','.join(L)}; lidas por ordem de posição como A-E")
    parte={i:[marcador(m["t"]).group(2)] for i,m in enumerate(marc)}; ordem=sorted(marc,key=K)[0]
    antes=[];depois=[]; prev=None   # prev = (indice da alternativa, caixa) da ultima caixa-continuacao ligada
    for c in cx:
        if any(c is m for m in marc):
            prev=None; continue
        if K(c)<K(ordem): antes.append(c["t"]); continue
        if re.fullmatch(r"[A-ZÀ-Ú][A-ZÀ-Ú ]{5,}",c["t"]): depois.append(c["t"]); continue   # titulo de secao (MATEMATICA, HISTORIA...) que vem depois das alternativas
        cand=[(i,m) for i,m in enumerate(marc) if K(m)[:2]==K(c)[:2] and K(m)<=K(c) and m["x"]<=c["x"]+3]   # so marcador da mesma pagina/coluna
        if cand:
            topo=max(K(m) for i,m in cand); cand=[(i,m) for i,m in cand if K(m)==topo]
            i,m=max(cand,key=lambda im:im[1]["x"])
            ult=(prev[1] if prev and prev[0]==i else m)   # linha anterior desta alternativa: a continuacao (quebra de linha) esta colada nela, alinhada ao marcador
            if abs(c["x"]-m["x"])>14 or not (0<=c["y"]-ult["y"]<=16): depois.append(c["t"]); continue
            parte[i].append(c); prev=(i,c)
        else:   # continuacao na outra pagina/coluna: so as linhas coladas (passo <=16) logo depois da quebra, ligadas ao ultimo marcador anterior na ordem de leitura
            ant=[i for i,m in enumerate(marc) if K(m)<K(c)]
            if not ant: depois.append(c["t"]); continue
            i=max(ant,key=lambda i:K(marc[i]))
            if (prev is None and c["y"]<90 and K(marc[i])[:2]!=K(c)[:2]) or (prev and prev[0]==i and 0<c["y"]-prev[1]["y"]<=16): parte[i].append(c); prev=(i,c)
            else: depois.append(c["t"])
    curtas=sorted(len(parte[i][0]) for i in range(5))[2]   # mediana do tamanho da 1a linha
    if curtas<=25:   # alternativas curtas ("I e II, apenas."): linha colada vinda de texto-base ao lado nao e continuacao
        for i in range(5):
            if len(parte[i])>1 and len("".join(c["t"] for c in parte[i][1:]))>0 and len(parte[i][0])<=25 and sum(len(c["t"]) for c in parte[i][1:])>25:
                depois+= [c["t"] for c in parte[i][1:]]; nota.append(f"linhas coladas descartadas na alternativa {'ABCDE'[i]} (texto de outro bloco)"); parte[i]=parte[i][:1]
    alts=[]
    for i,Lt in enumerate("ABCDE"):
        t=parte[i][0]
        for c in parte[i][1:]:
            if isinstance(c,dict): t=junta(t,c["t"],nota) if t else c["t"]
        alts.append((Lt,t.strip()))
    return alts,antes,depois,nota
def tudo():
    res={}
    for pid,ano in PROVAS:
        f=f"{R}/_banco/questoes/UNITINS/{ano}/{pid}/questoes.json"; qs=json.load(open(f)); pdf=pdfplumber.open(f"{R}/_norm/{pid}.pdf")
        res[pid]=(f,qs,{q["id"]:monta(le_questao(q,pdf)) for q in qs})
    return res
LIMPA=("sem gabarito (resposta esperada)",)
RE_VELHO=re.compile(r"alternativas? encontradas?|alternativa vazia|alternativas com texto idêntico|alternativas fora")   # alertas do extrator que deixam de valer depois da releitura
if __name__=="__main__":
    res=tudo(); tot=0
    for pid,(f,qs,rr) in res.items():
        for q in qs:
            if q.get("idioma")=="espanhol" or q["id"].endswith("-ESP"): continue   # ESP vem da fatia P9657S (outro PDF): mantem a leitura do extrator
            alts,antes,depois,nota=rr[q["id"]]
            ruim=q["formato"]=="discursiva" or len(q["alternativas"])!=5
            if alts is None:
                if ruim: print("PENDENTE",q["id"],"-",antes if isinstance(antes,str) else depois); 
                continue
            if "--relatorio" in sys.argv:
                for n in nota: print(q["id"],n)
            if not ruim or any(not t for _,t in alts): 
                if ruim: print("PENDENTE",q["id"],"alternativa vazia",alts)
                continue
            q["alternativas"]=[{"letra":L,"texto":t} for L,t in alts]; q["formato"]="objetiva"; q["itens"]=[]; q["gabarito_discursivo"]=None
            q["alertas"]=[a for a in q.get("alertas",[]) if not a.startswith("gabarito discursivo") and a not in LIMPA and not RE_VELHO.search(a)]
            if not q["alertas"] and "alertas" in q: pass
            tot+=1
        json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1)
    print("questoes reescritas:",tot)

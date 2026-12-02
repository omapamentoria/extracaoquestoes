#!/usr/bin/env python3
# UNIOESTE 2010-2018: parser proprio (pymupdf) para as provas em que o extrator padrao trava.
# Le o PDF SEM a pagina de instrucoes (_norm/<PID>.pdf), separa questoes ("N. enunciado" + "A.".."E."), textos-base (texto solto entre
# a alternativa E e a proxima questao) e figuras (imagens raster e desenhos vetoriais recortados a 200 dpi). Grava
# _banco/transcricoes/<PID>.json ("_novas" e "_tb") para o injeta_transcritas.py. Texto copiado do PDF (nada inventado); figura de
# alternativa (desenho entre as alternativas) = questao marcada em "_fora_auto" (nao publicada) em _banco/transcricoes/<PID>.fora.json.
# Uso: parse_unioeste.py <PID> [numeros...]   (sem numeros = todas)
import sys,os,re,json,collections,warnings
warnings.filterwarnings("ignore")
import fitz
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
HEAD=re.compile(r"^(BIOLOGIA|FILOSOFIA|F[IÍ]SICA|GEOGRAFIA|HIST[OÓ]RIA|QU[IÍ]MICA|SOCIOLOGIA|MATEM[AÁ]TICA|L[IÍ]NGUA PORTUGUESA|L[IÍ]NGUA INGLESA|L[IÍ]NGUA ESPANHOLA|LITERATURA BRASILEIRA|PORTUGU[EÊ]S|L[IÍ]NGUA ESTRANGEIRA[^\n]*|LITERATURA)\s*$")
FOOT=re.compile(r"^(Vestibular ecol|Concurso Vestibular|UNIOESTE\s*$|\d+\s*/\s*\d+\s*$|P[áa]gina \d+|\d+\s*$)")
QS=re.compile(r"^(\d{1,2})\s*[.)]\s*(.*)$"); AL=re.compile(r"^([A-E])(?:\s*[.)]|\s{2,}|\t|$)\s*(.*)$")
def linhas(pdf):
    d=fitz.open(pdf); L=[]
    for pn,pg in enumerate(d):
        W=pg.rect.width; H=pg.rect.height
        for b in pg.get_text("dict")["blocks"]:
            if b["type"]!=0: continue
            for l in b["lines"]:
                t="".join(s["text"] for s in l["spans"]).strip()
                if not t: continue
                x0,y0,x1,y1=l["bbox"]
                if y1<38 or y0>H-45: continue   # cabecalho/rodape
                L.append(dict(p=pn,x0=x0,y0=y0,x1=x1,y1=y1,t=t,W=W))
    L.sort(key=lambda l:(l["p"],l["y0"]))
    # linhas na mesma altura (colunas lado a lado: listas de correlacao) viram UMA linha, da esquerda para a direita
    R_=[]
    for l in L:
        if R_ and R_[-1][0]["p"]==l["p"] and abs(l["y0"]-R_[-1][0]["y0"])<3: R_[-1].append(l)
        else: R_.append([l])
    L=[]
    for row in R_:
        row.sort(key=lambda l:l["x0"]); a0=dict(row[0]); a0["t"]="   ".join(l["t"] for l in row); a0["x1"]=max(l["x1"] for l in row); a0["y1"]=max(l["y1"] for l in row); L.append(a0)
    return d,L
def figuras(d,pn):
    """caixas de figura da pagina: imagens raster + desenhos vetoriais agrupados (sem filetes finos nem molduras)."""
    pg=d[pn]; H=pg.rect.height; cx=[]
    for im in pg.get_image_info():
        r=fitz.Rect(im["bbox"])
        if r.width>25 and r.height>25: cx.append(r)
    for dr in pg.get_drawings():
        r=fitz.Rect(dr["rect"])
        if r.height<3 or r.width<3: continue   # filetes (bordas de tabela/sublinhado)
        ok_=False
        for it in dr["items"]:
            if it[0] in ("c","qu"): ok_=True
            elif it[0]=="l":
                p1,p2=it[1],it[2]
                if abs(p1.x-p2.x)>1.5 and abs(p1.y-p2.y)>1.5: ok_=True   # reta inclinada
            elif it[0]=="re" and 3<=abs(it[1].width)<=60 and 3<=abs(it[1].height)<=60: ok_=True
        if not ok_: continue
        if r.width>pg.rect.width*0.9 or r.y1<45 or r.y0>H-50: continue
        cx.append(r)
    # agrupa por sobreposicao/proximidade
    G=[fitz.Rect(r) for r in cx]; mudou=True
    while mudou:   # funde retangulos proximos (transitivo)
        mudou=False
        for i in range(len(G)):
            for j in range(i+1,len(G)):
                a_,b_=G[i],G[j]
                if a_.y0<=b_.y1+14 and b_.y0<=a_.y1+14 and a_.x0<=b_.x1+30 and b_.x0<=a_.x1+30:
                    G[i]=fitz.Rect(min(a_.x0,b_.x0),min(a_.y0,b_.y0),max(a_.x1,b_.x1),max(a_.y1,b_.y1)); del G[j]; mudou=True; break
            if mudou: break
    return [g for g in G if g.width>35 and g.height>25]
LANG={"P9643":(1,7),"P9645":(8,14)}   # numeros da prova que sao da lingua estrangeira (so a versao inglês está no Drive)
def sufixo(pid,n): return "-ING" if pid in LANG and LANG[pid][0]<=n<=LANG[pid][1] else ""
HIF=lambda t:re.sub(r"(?<=[A-Za-zÀ-ÿ])- (?=[a-zà-ÿ])","-",t)   # hifen no fim da linha: a prova nao hifeniza, so quebra palavra composta (dente-de-/sabre)
def main(pid,sel=None):
    c=CAT[pid]; pdf=f"{R}/_norm/{pid}.pdf"; d,L=linhas(pdf)
    # margem esquerda do texto de cada pagina (moda dos x0 das linhas de "N."/"A.")
    marg={}
    for pn in range(len(d)):
        xs=[round(l["x0"]) for l in L if l["p"]==pn and QS.match(l["t"]) and l["x0"]<80]
        ya=[round(l["x0"])-6 for l in L if l["p"]==pn and AL.match(l["t"]) and l["x0"]<85]
        marg[pn]=collections.Counter(xs).most_common(1)[0][0] if xs else (collections.Counter(ya).most_common(1)[0][0] if ya else marg.get(pn-1,40))
    F={pn:figuras(d,pn) for pn in range(len(d))}
    Q=collections.OrderedDict(); TB=[]; cur=None; esperado=1; modo="pre"; base=[]; ultimo_y=None; ultimo_p=None
    def fecha_base(fim=None):
        nonlocal base
        ini=(0,0)
        if Q:
            ult=list(Q.values())[-1]
            if ult["alts"]: ln=ult["alts"][list(ult["alts"])[-1]][-1]; ini=(ln[0],ln[2])
        if base or (fim and any((g.y0>=ini[1]-1 if p_==ini[0] else True) for p_ in range(ini[0],fim[0]+1) for g in F[p_])): TB.append({"antes_de":esperado,"linhas":base,"ini":ini,"fim":fim}); base=[]
    def tem_alt(i):   # depois deste "N." aparece "A." (alternativa) antes de outra questao
        for k in range(i+1,min(i+160,len(L))):
            tt=L[k]["t"]; mm=AL.match(tt)
            if mm and mm.group(1)=="A" and L[k]["x0"]<=marg[L[k]["p"]]+14: return True
            if QS.match(tt) and int(QS.match(tt).group(1))==esperado+1 and L[k]["x0"]<=marg[L[k]["p"]]+6: return False
        return False
    for i,l in enumerate(L):
        t=l["t"]; m=marg[l["p"]]
        if HEAD.match(t) and l["x0"]>m+30 or (HEAD.match(t) and len(t)<32 and abs((l["x0"]+l["x1"])/2-l["W"]/2)<40):
            if modo=="alt": modo="pre"
            continue
        if FOOT.match(t): continue
        mq=QS.match(t)
        if mq and int(mq.group(1))==esperado and l["x0"]<=m+6 and tem_alt(i):
            fecha_base((l["p"],l["y0"])); cur={"n":esperado,"enun":[(l["p"],l["y0"],l["y1"],mq.group(2))],"alts":collections.OrderedDict(),"p0":l["p"],"y0":l["y0"],"fig_alt":False}
            Q[esperado]=cur; esperado+=1; modo="enun"; continue
        ma=AL.match(t)
        if cur and ma and ma.group(1) in "ABCDE" and l["x0"]<=m+14 and (len(cur["alts"])==ord(ma.group(1))-65) and modo in ("enun","alt"):
            cur["alts"][ma.group(1)]=[(l["p"],l["y0"],l["y1"],ma.group(2))]; cur["last"]=ma.group(1); modo="alt"; continue
        if modo=="alt":
            # continuacao da alternativa (recuada) ou texto-base solto (na margem), so depois da E
            if cur["last"]=="E" and l["x0"]<=m+14: modo="pre"; base.append(l); continue
            cur["alts"][cur["last"]].append((l["p"],l["y0"],l["y1"],t)); continue
        if modo=="enun": cur["enun"].append((l["p"],l["y0"],l["y1"],t)); continue
        base.append(l)   # modo "pre": texto-base antes da proxima questao
    def junta(ls):
        out=[]; prev=None
        for p,y0,y1,t in ls:
            if prev is not None and prev[0]==p and y0-prev[2]>5.5: out.append("\n\n"+t)
            elif prev is not None and re.match(r"^(I{1,3}|IV|V|VI{0,3})\s*[-–.]",t) : out.append("\n\n"+t)
            else: out.append((" " if out else "")+t)
            prev=(p,y0,y1)
        s="".join(out)
        s=re.sub(r"(?<=\w)- (?=[a-zà-ú])","-",s) if False else s
        return re.sub(r"[ \t]+"," ",s).strip()
    novas={}; fora={}; tb={}
    for n,q in Q.items():
        if sel and n not in sel: continue
        if set(q["alts"])!=set("ABCDE"): fora[str(n)]="alternativas nao separadas (A-E) no PDF: "+",".join(q["alts"]); continue
        if any(not " ".join(x[3] for x in v).strip() for v in q["alts"].values()): fora[str(n)]="ALT-DESENHO: alternativas desenhadas (sem texto no PDF) (pagina %d da prova sem a capa): transcrever lendo a imagem"%(q["p0"]+1); continue
        if False and any(not " ".join(x[3] for x in v).strip() for v in q["alts"].values()): fora[str(n)]="alternativas desenhadas (sem texto no PDF): nao copiadas automaticamente"; continue
        # figuras dentro do intervalo vertical da questao
        pn=q["p0"]; imgs=[]; enun=list(q["enun"]); texto_pos=[]
        ult=max(a[-1][2] for a in q["alts"].values())
        # figuras na(s) pagina(s) da questao: entre y0 da questao e a letra A (enunciado) => no enunciado; depois => figura em alternativa
        ya=q["alts"]["A"][0][1]; pa=q["alts"]["A"][0][0]
        for p in sorted({e[0] for e in enun}|{a[0][0] for a in q["alts"].values()}):
            for g in F[p]:
                ini=q["y0"] if p==q["p0"] else 0
                fim_enun=ya if p==pa else (9999 if p<pa else -1)
                fim_q=max([a[2] for a in sum(q["alts"].values(),[]) if a[0]==p]+[0])
                if g.y1<ini-2: continue
                if p==pa and g.y0>=ya-2 and g.y0<fim_q-4:
                    # desenho entre as alternativas (alternativa-figura)
                    if not any(abs(g.y0-a[1])<2 for a in []): q["fig_alt"]=True
                    continue
                if p==pa and g.y0>fim_q+2 : continue   # depois da questao
                if p!=pa and p>pa: continue
                if g.y0<ini-2: continue
                imgs.append((p,g))
        if q["fig_alt"]: fora[str(n)]="figura dentro das alternativas (desenho entre A e E): nao copiada automaticamente"; continue
        # monta enunciado com {{img:k}} na posicao
        partes=[];
        itens=[("t",e[0],e[1],e[2],e[3]) for e in enun]+[("i",p,g.y0,g.y1,g) for p,g in imgs]
        itens.sort(key=lambda x:(x[1],x[2]))
        # lacuna vertical grande sem figura detectada = figura so de tracos (nao detectada): nao publica automaticamente
        _it=[x for x in itens]; _lac=False
        for _a,_b in zip(_it,_it[1:]):
            if _a[1]==_b[1] and _b[2]-_a[3]>70: _lac=True
        if _lac: fora[str(n)]="LACUNA: espaco em branco grande no enunciado (figura so de tracos?) (pagina %d da prova sem a capa): conferir/recortar a figura"%(q["p0"]+1); continue
        k=0; arqs=[]; txt=[]; prevl=None
        for it in itens:
            if it[0]=="i":
                k+=1; p,g=it[1],it[4]; nome=f"Q{n:03d}_img{k}.png"; D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/img"; os.makedirs(D,exist_ok=True)
                pix=d[p].get_pixmap(matrix=fitz.Matrix(200/72,200/72),clip=fitz.Rect(g.x0-3,g.y0-3,g.x1+3,g.y1+3)); pix.save(f"{D}/{nome}")
                arqs.append({"id":k,"arquivo":"img/"+nome}); txt.append(("fig",it[1],it[2],it[3],"{{img:%d}}"%k))
            else: txt.append(("t",it[1],it[2],it[3],it[4]))
        out=[]; prev=None
        for kind,p,y0,y1,s in txt:
            if kind=="fig": out.append("\n\n"+s+"\n\n"); prev=None; continue
            if prev is not None and (prev[0]!=p or y0-prev[1]>5.5): out.append("\n\n"+s)
            elif prev is not None and re.match(r"^(I{1,3}|IV|V|VI{0,3})\s*[-–.]\s",s): out.append("\n\n"+s)
            else: out.append((" " if out and not out[-1].endswith("\n\n") else "")+s)
            prev=(p,y1)
        enun_s=HIF(re.sub(r"\n{3,}","\n\n",re.sub(r"[ \t]+"," ","".join(out))).strip())
        alts={k_:HIF(junta(v)) for k_,v in q["alts"].items()}
        r={"modelo":None,"enunciado":enun_s,"alternativas":alts,"fontes":[],"apos_alternativas":"","imagens":arqs,"nota":"texto copiado do PDF pelo parse_unioeste.py (parser proprio) - conferir"}
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd\ue000-\uf8ff]",enun_s+"".join(alts.values())):
            fora[str(n)]="SIMBOLO: formula/simbolo em glifo sem traducao no PDF (pagina %d da prova sem a capa): transcrever lendo a imagem"%(q["p0"]+1); continue
        if pid in LANG and LANG[pid][0]<=n<=LANG[pid][1]: r["idioma"]="inglês"
        novas[str(n)]=r
    # textos-base: bloco solto antes da questao k => liga a questoes citadas ("questoes 8, 9 e 10") ou a seguinte
    for b in TB:
        figs=[]
        if b.get("fim"):
            for p_ in range(b["ini"][0],b["fim"][0]+1):
                for g in F[p_]:
                    if (p_>b["ini"][0] or g.y0>=b["ini"][1]-1) and (p_<b["fim"][0] or g.y1<=b["fim"][1]+2): figs.append((p_,g))
        itens=[("t",l["p"],l["y0"],l["y1"],l["t"]) for l in b["linhas"]]+[("i",p_,g.y0,g.y1,g) for p_,g in figs]
        itens.sort(key=lambda x:(x[1],x[2])); out=[]; prev=None; k=0; arq=[]
        for it in itens:
            if it[0]=="i":
                k+=1; D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/img"; os.makedirs(D,exist_ok=True); g=it[4]
                pix=d[it[1]].get_pixmap(matrix=fitz.Matrix(200/72,200/72),clip=fitz.Rect(g.x0-3,g.y0-3,g.x1+3,g.y1+3)); pix.save(f"{D}/T{b['antes_de']:03d}_img{k}.png")
                arq.append({"id":k,"arquivo":f"img/T{b['antes_de']:03d}_img{k}.png"}); out.append("\n\n{{img:%d}}\n\n"%k); prev=None; continue
            if prev is not None and (prev[0]!=it[1] or it[2]-prev[1]>5.5): out.append("\n\n"+it[4])
            else: out.append((" " if out and not out[-1].endswith("\n\n") else "")+it[4])
            prev=(it[1],it[3])
        txt=HIF(re.sub(r"\n{3,}","\n\n",re.sub(r"[ \t]+"," ","".join(out))).strip())
        if len(re.sub(r"\{\{[^}]+\}\}","",txt))<80 and not arq: continue
        mm=re.search(r"quest(?:ões|ão)\s+(\d+)(?:\s*(?:,|e|a|ao?)\s*(\d+))?(?:\s*(?:,|e|a)\s*(\d+))?",txt)
        nums=list(range(1,8)) if (pid=="P9645" and b["antes_de"]==1) else [b["antes_de"]] if not mm else sorted({int(x) for x in mm.groups() if x})
        if mm and len(nums)>=2 and re.search(r"\ba\s+%d"%nums[-1],mm.group(0)): nums=list(range(nums[0],nums[-1]+1))
        elif mm and re.search(r"(\d+)\s*(?:a|à|ao)\s*(\d+)",mm.group(0)):
            a_,b_=map(int,re.search(r"(\d+)\s*(?:a|à|ao)\s*(\d+)",mm.group(0)).groups()); nums=list(range(a_,b_+1))
        tb[str(b["antes_de"])]={"texto":txt,"imagens":arq,"questoes":[str(x)+sufixo(pid,x) for x in nums if x in Q]}
    tp=f"{R}/_banco/transcricoes/{pid}.json"; J=json.load(open(tp)) if os.path.exists(tp) else {}
    J.pop("_idioma",None); J["_novas"]={**J.get("_novas",{}),**novas} if sel else novas; J["_tb_auto"]=tb; J["_fora_auto"]=fora
    json.dump(J,open(tp,"w"),ensure_ascii=False,indent=1)
    print(pid,"questoes",len(Q),"escritas",len(novas),"fora",fora,"textos-base",{k:v["questoes"] for k,v in tb.items()})
if __name__=="__main__":
    main(sys.argv[1],{int(x) for x in sys.argv[2:]} or None)

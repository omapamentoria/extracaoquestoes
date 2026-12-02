#!/usr/bin/env python3
# UERR: textos-base no lugar certo ANTES do roda_lote (idempotente; rodar sem --reextrai depois).
#  2021 (P8675): o extrator ligou os textos em ESPANHOL (T3-T5) as questoes 10-19 e deixou os textos em INGLES (T1, T2) de lado.
#     Q11-13 -> T1 ("Is it true..."), Q14-18 -> T2 ("Regular exercise..."), Q10 e Q19 sem texto. As questoes em espanhol (10-18) do caderno
#     NAO entram: o gabarito oficial de 2021 so traz uma coluna (letras do ingles).
#  2024 (P8683): extrator nao achou nenhum texto-base. Poema (Q1-8), texto/infografico 1A3-I (Q10-12 ING), 1A3-II (Q13-18 ING),
#     1A4-I (Q10-13 ESP), 1A4-II (Q14-17 ESP), infografico "Para el ano 2050" (Q18 ESP). Texto copiado do PDF (pdftotext por recorte); infograficos recortados da pagina.
import json,re,subprocess,os,sys
R="/home/user/extracaoquestoes"; Q=R+"/_banco/questoes/UERR"
def J(p): return json.load(open(p))
def S(p,o): json.dump(o,open(p,"w"),ensure_ascii=False,indent=1)
# ---------------- 2021
d=f"{Q}/2021/P8675"
if not os.path.exists(d+"/_prep_ok"):
    import pdfplumber
    PL21=pdfplumber.open("/tmp/uerr_pdf/P8675.pdf")
    def linhas(pg,x0,y0,x1,y1): return PL21.pages[pg-1].crop((x0,y0,x1,y1)).extract_text_lines()
    def junta(ls,poema=False,gap=14):
        """paragrafos (ou estrofes) por salto vertical; hifen de fim de linha (silaba) sai; verso = linha"""
        out=[];prev=None
        for l in ls:
            tx=l["text"].strip()
            if not out or l["top"]-prev>gap: out.append([tx])
            else: out[-1].append(tx)
            prev=l["top"]
        r=[]
        for p in out:
            if poema: r.append("  \n".join(p))
            else:
                t=p[0]
                for x in p[1:]: t=t[:-1]+x if t.endswith("-") and x[:1].islower() else t+" "+x
                r.append(t)
        return r
    nl={t["id"]:t for t in (J(d+"/textos_nao_ligados.json") if os.path.exists(d+"/textos_nao_ligados.json") else [])}
    t1=nl.get("P8675-T1") or [t for t in J(d+"/textos_base.json") if t["id"]=="P8675-T1"][0]
    t2=nl.get("P8675-T2") or [t for t in J(d+"/textos_base.json") if t["id"]=="P8675-T2"][0]
    for t in (t1,t2): t["fontes"]=[]; t["imagens"]=[]
    poema=junta(linhas(3,30,80,300,360),poema=True,gap=18)
    B1={"id":"P8675-B1","texto":"Leia o poema “Epígrafe”, de Manuel Bandeira, para responder às questões de **01** a **03**.\n\n**Epígrafe**\n\n"+"\n\n".join(poema)+"\n\n{{fonte:1}}","fontes":["(*Estrela da vida inteira*, 2009.)"],"imagens":[],"paginas":[3]}
    cap=junta(linhas(3,300,236,595,437)); 
    B2={"id":"P8675-B2","texto":"Leia o capítulo IX do romance *Memórias póstumas de Brás Cubas*, de Machado de Assis, para responder às questões de **04** a **06**.\n\n**Transição**\n\n"+"\n\n".join(cap)+"\n\n{{fonte:1}}","fontes":["(*Memórias póstumas de Brás Cubas*, 2018.)"],"imagens":[],"paginas":[3]}
    dir_=junta(linhas(4,0,225,300,437))
    B3={"id":"P8675-B3","texto":"Considere o texto de Tercio Sampaio Ferraz Junior para responder às questões de **07** a **09**.\n\n"+"\n\n".join(dir_)+"\n\n{{fonte:1}}","fontes":["(*Introdução ao estudo do direito*, 2003.)"],"imagens":[],"paginas":[4]}
    S(d+"/textos_base.json",[B1,B2,B3,t1,t2])
    qs=J(d+"/questoes.json")
    for x in qs:
        n=x["numero"]; L=["P8675-B1"] if n<=3 else ["P8675-B2"] if n<=6 else ["P8675-B3"] if n<=9 else ["P8675-T1"] if 11<=n<=13 else ["P8675-T2"] if 14<=n<=18 else []
        x["textos_base_ids"]=L; x["texto_base_id"]=(L or [None])[0]
        if n<=9:
            x["enunciado"]=re.sub(r"\n*\{\{fonte:\d+\}\}\n*","\n\n",x["enunciado"]).strip("\n "); x["fontes"]=[]; x["apos_alternativas"]=""
    S(d+"/questoes.json",qs); open(d+"/_prep_ok","w").write("1")
# ---------------- 2024
d=f"{Q}/2024/P8683"; pdf="/tmp/uerr_pdf/P8683.pdf"
if os.path.exists(pdf) and not os.path.exists(d+"/_prep_ok"):
    def crop(pg,x,y,w,h): return subprocess.run(["pdftotext","-f",str(pg),"-l",str(pg),"-x",str(x),"-y",str(y),"-W",str(w),"-H",str(h),pdf,"-"],capture_output=True,text=True).stdout
    def paras(t,poem=False,drop=()):
        out=[]
        for b in re.split(r"\n\s*\n",t.strip()):
            L=[l.strip() for l in b.split("\n") if l.strip() and not any(l.strip().startswith(z) for z in drop) and len(l.strip())>1]
            if L: out.append(("  \n".join(L)) if poem else " ".join(L))
        return out
    def img(pg,x,y,w,h,nome):
        os.makedirs(d+"/img",exist_ok=True)
        subprocess.run(["pdftoppm","-r","150","-png","-singlefile","-f",str(pg),"-l",str(pg),"-x",str(int(x*150/72)),"-y",str(int(y*150/72)),"-W",str(int(w*150/72)),"-H",str(int(h*150/72)),pdf,d+"/img/"+nome],check=True)
        return {"id":1,"arquivo":f"img/{nome}.png","pagina":pg,"bbox":[x,y,x+w,y+h]}
    import pdfplumber
    PL=pdfplumber.open(pdf)
    def lparas(pg,x0,y0,x1,y1,titulo=True):
        """paragrafos de uma coluna: quebra por salto vertical (>20 pt), recuo de 1a linha ou 'P:'/'R:'; titulo = linhas em negrito iniciais"""
        L=[l for l in PL.pages[pg-1].crop((x0,y0,x1,y1)).extract_text_lines()]
        out=[];prev=None;tit=[];base=min(l["x0"] for l in L)
        for l in L:
            tx=l["text"].strip(); bold="CC2" in l["chars"][0]["fontname"]
            if titulo and not out and bold and (not tit or l["top"]-prev<22) and not re.match(r"[PR]:",tx): tit.append(tx); prev=l["top"]; continue
            if tit and not out and not hasattr(lparas,"t"): out.append("**"+" ".join(tit)+"**"); lparas.t=1
            novo=not out or l["top"]-prev>20 or l["x0"]>base+10 or re.match(r"[PR]:",tx)
            if novo: out.append(tx)
            else: out[-1]=out[-1]+" "+tx
            prev=l["top"]
        if tit and not out: out.append("**"+" ".join(tit)+"**")
        if hasattr(lparas,"t"): del lparas.t
        return out
    B=[]
    poema=paras(crop(2,25,60,268,596),poem=True,drop=("-- PROVA",))
    B.append({"id":"P8683-T1","texto":"\n\n".join(["**"+poema[0]+"**","**"+poema[1]+"**"]+poema[2:]) if poema[0].startswith("O navio") else "\n\n".join(poema),"fontes":[],"imagens":[],"paginas":[2]})
    B.append({"id":"P8683-T2","texto":"**Text 1A3-I**\n\n{{img:1}}\n\n{{fonte:1}}","fontes":["Internet: <mediakasvatus.fi/> (adapted)."],"imagens":[img(3,304,66,264,374,"T2_p3")],"paginas":[3]})
    p=lparas(4,25,185,297,640,titulo=False); fo=[x for x in p if x.startswith("Internet:")]; p=[x for x in p if not x.startswith("Internet:")]
    B.append({"id":"P8683-T3","texto":"\n\n".join(["**Text 1A3-II**"]+p+["{{fonte:1}}"]),"fontes":fo,"imagens":[],"paginas":[4]})
    p=lparas(5,25,60,297,765); fo=lparas(5,25,766,297,805,titulo=False)
    B.append({"id":"P8683-T4","texto":"\n\n".join(["**Texto 1A4-I**"]+p+["{{fonte:1}}"]),"fontes":[" ".join(fo)],"imagens":[],"paginas":[5]})
    pl=lparas(6,25,60,297,800); pr=lparas(6,300,45,575,800,titulo=False); fo=[x for x in pr if x.startswith("Internet:")]; pr=[x for x in pr if not x.startswith("Internet:")]
    B.append({"id":"P8683-T5","texto":"\n\n".join(["**Texto 1A4-II**"]+pl+pr+["{{fonte:1}}"]),"fontes":fo,"imagens":[],"paginas":[6]})
    B.append({"id":"P8683-T6","texto":"{{img:1}}\n\n{{fonte:1}}","fontes":["Internet: <croplifela.org /es> (con adaptaciones)."],"imagens":[img(7,306,44,260,318,"T6_p7")],"paginas":[7]})
    S(d+"/textos_base.json",B)
    qs=J(d+"/questoes.json")
    for x in qs:
        n=x["numero"]; i=x.get("idioma"); L=[]
        if i is None and n<=8: L=["P8683-T1"]
        if i=="inglês": L=["P8683-T2"] if n<=12 else ["P8683-T3"]
        if i=="espanhol": L=["P8683-T4"] if n<=13 else ["P8683-T5"] if n<=17 else ["P8683-T6"]
        x["textos_base_ids"]=L; x["texto_base_id"]=(L or [None])[0]
        if x.get("idioma"):
            x["apos_alternativas"]=""; x["enunciado"]=re.sub(r"^\{\{fonte:\d+\}\}\s*","",x["enunciado"]); x["fontes"]=[]
    S(d+"/questoes.json",qs); open(d+"/_prep_ok","w").write("1")

#!/usr/bin/env python3
# UNITINS 2021/2 a 2023/2 (P9659 P9661 P9663 P9665 P9667): refaz as questoes 46-50. O extrator, ao ver numeros repetidos, ligava textos-base
# em espanhol as questoes em ingles. Aqui: fatia INGLES (<PID>I = PDF sem as paginas em espanhol; pagina compartilhada cortada) e fatia ESPANHOL
# (<PID>S, de 01_fatias.py); resultado = 1-45 da extracao original + 46-50 -ING (fatia I) + 46-50 -ESP (fatia S). Idempotente (usa questoes.orig.json).
# Rodar DEPOIS de 01_fatias.py (+ extrair as fatias S) e ANTES do roda_lote. P9657 NAO entra (feito por 12_textos_base.py).
import sys,os,re,json,glob,copy,shutil,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
LAST={"P9659":32,"P9661":32,"P9663":27,"P9665":27,"P9667":28}
ESP={"P9659":[30,31,32],"P9661":[30,31,32],"P9663":[26,27],"P9665":[26,27],"P9667":[27,28]}
CROP_TOPO={"P9667":(26,"Espanhol")}   # pagina compartilhada: fica a parte de cima (ingles)
def pasta(pid): return glob.glob(f"{R}/_banco/questoes/UNITINS/*/{pid}")[0]
def fatia_i(pid):
    import pypdf,pdfplumber
    pdf=R+"/"+CAT[pid]["caminho"]; r=pypdf.PdfReader(pdf); n=len(r.pages); out=f"{R}/_fabrica_tmp/unitins/{pid}I.pdf"; w=pypdf.PdfWriter()
    keep=[i for i in range(1,LAST[pid]+1) if i not in ESP[pid]]
    for i in keep: w.add_page(r.pages[i-1])
    if pid in CROP_TOPO:
        pn,rot=CROP_TOPO[pid]; pl=pdfplumber.open(pdf).pages[pn-1]; y=[x for x in pl.extract_words() if x["text"]==rot][0]["top"]-2; H=float(pl.height); W=float(pl.width)
        pg=w.pages[keep.index(pn)]; ly=H-y
        from pypdf import Transformation
        pg.add_transformation(Transformation().translate(0,-ly)); pg.mediabox.lower_left=(0,0); pg.mediabox.upper_right=(W,y); pg.cropbox=pg.mediabox
    w.write(out)
    f=R+"/_banco/catalogo_drive2/9unitins_slices.json"; d={x["id"]:x for x in json.load(open(f))}
    d[pid+"I"]={**CAT[pid],"id":pid+"I","caminho":os.path.relpath(out,R),"papel":"prova","paginas":None,"gabarito_ids":""}
    json.dump(list(d.values()),open(f,"w"),ensure_ascii=False,indent=1)
def junta(pid):
    d=pasta(pid); I=pasta(pid+"I"); S=pasta(pid+"S")
    if not os.path.exists(d+"/questoes.orig.json"): shutil.copy(d+"/questoes.json",d+"/questoes.orig.json"); shutil.copy(d+"/textos_base.json",d+"/textos_base.orig.json")
    Q0=json.load(open(d+"/questoes.orig.json")); T0=json.load(open(d+"/textos_base.orig.json"))
    Q=[q for q in Q0 if q["numero"]<46]; ids={q["id"] for q in Q}
    T=[]
    for t in T0:
        t=copy.deepcopy(t); t["questoes"]=[i for i in t["questoes"] if i in ids]
        if t["questoes"]: T.append(t)
    for sub in ("img","revisao"): os.makedirs(f"{d}/{sub}",exist_ok=True)
    for src,tag,idi in ((I,"ING","inglês"),(S,"ESP","espanhol")):
        QS=json.load(open(src+"/questoes.json")); TS={t["id"]:t for t in json.load(open(src+"/textos_base.json"))}
        def cp(arq,novo):
            if arq and os.path.exists(f"{src}/{arq}"): shutil.copy(f"{src}/{arq}",f"{d}/{os.path.dirname(arq)}/{novo}")
        novasT={}
        for q in QS:
            if q["numero"]<46: continue
            q=copy.deepcopy(q); n=q["numero"]; nid=f"{pid}-Q{n:03d}-{tag}"
            q.update(id=nid,prova_id=pid,idioma=idi,arquivo_origem=Q0[0]["arquivo_origem"],gabarito=None,anulada=False,alertas=list(q.get("alertas") or []))
            for im in q.get("imagens",[]):
                nn=f"Q{n:03d}{tag}_"+os.path.basename(im["arquivo"]).split("_",1)[1]; cp(im["arquivo"],nn); im["arquivo"]="img/"+nn
            q["recortes"]=[(cp(r,f"Q{n:03d}{tag}_"+os.path.basename(r).split("_",1)[1]) or "revisao/"+f"Q{n:03d}{tag}_"+os.path.basename(r).split("_",1)[1]) for r in q.get("recortes",[])]
            tids=[]
            for tid in q.get("textos_base_ids") or []:
                nt=f"{pid}-T{tag}{tid.split('-T')[-1]}"
                if nt not in novasT:
                    t=copy.deepcopy(TS[tid]); t["id"]=nt; t["questoes"]=[]
                    for im in t.get("imagens",[]):
                        nn=f"T{tag}{tid.split('-T')[-1]}_"+os.path.basename(im["arquivo"]).split("_",1)[1]; cp(im["arquivo"],nn); im["arquivo"]="img/"+nn
                    t["recortes"]=[(cp(r,f"T{tag}{tid.split('-T')[-1]}_"+os.path.basename(r).split("_",1)[1]) or "revisao/"+f"T{tag}{tid.split('-T')[-1]}_"+os.path.basename(r).split("_",1)[1]) for r in t.get("recortes",[])]
                    novasT[nt]=t
                novasT[nt]["questoes"].append(nid); tids.append(nt)
            q["textos_base_ids"]=tids; q["texto_base_id"]=tids[0] if tids else None; Q.append(q)
        T+=list(novasT.values())
    Q.sort(key=lambda q:(q["numero"],q.get("idioma") or ""))
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,len(Q),"questões;",sum(1 for q in Q if q.get("idioma")),"com idioma")
if __name__=="__main__":
    for pid in (sys.argv[1:] or ESP):
        if not glob.glob(f"{R}/_banco/questoes/UNITINS/*/{pid}I"):
            fatia_i(pid); subprocess.run(["python3",R+"/_banco/codigo/06_extrair.py",pid+"I"],capture_output=True,cwd=R)
        junta(pid)

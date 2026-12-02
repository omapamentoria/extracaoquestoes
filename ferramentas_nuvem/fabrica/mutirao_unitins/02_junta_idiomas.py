#!/usr/bin/env python3
# UNITINS: as questões 46–50 da prova são as INGLESAS (o extrator guarda a 1a); as ESPANHOLAS vêm da fatia <PID>S (ver 01_fatias.py). Idempotente.
import sys,os,re,json,glob,copy,shutil
R="/home/user/extracaoquestoes"
def pasta(pid): return glob.glob(f"{R}/_banco/questoes/UNITINS/*/{pid}")[0]
def rn(s,a,b): return s.replace(a,b) if isinstance(s,str) else s
def run(pid,lo=46,hi=50):
    EN=pid+"S"; d=pasta(pid); e=pasta(EN)
    if not os.path.exists(d+"/questoes.orig.json"): shutil.copy(d+"/questoes.json",d+"/questoes.orig.json"); shutil.copy(d+"/textos_base.json",d+"/textos_base.orig.json")
    Q=json.load(open(d+"/questoes.orig.json")); T=json.load(open(d+"/textos_base.orig.json"))
    QE=json.load(open(e+"/questoes.json")); TE={t["id"]:t for t in json.load(open(e+"/textos_base.json"))}
    for sub in ("img","revisao"): os.makedirs(f"{d}/{sub}",exist_ok=True)
    def copia(arq,novo_nome):
        if arq and os.path.exists(f"{e}/{arq}"): shutil.copy(f"{e}/{arq}",f"{d}/{os.path.dirname(arq)}/{novo_nome}")
    # espanhol: renomeia
    idmap={}
    for q in Q:
        if lo<=q["numero"]<=hi:
            old=q["id"]; q["id"]=f"{pid}-Q{q['numero']:03d}-ING"; q["idioma"]="inglês"; idmap[old]=q["id"]
    for t in T: t["questoes"]=[idmap.get(i,i) for i in t["questoes"]]
    novasT={}
    for q in QE:
        if not lo<=q["numero"]<=hi: continue
        q=copy.deepcopy(q); n=q["numero"]; nid=f"{pid}-Q{n:03d}-ESP"; q.update(id=nid,prova_id=pid,idioma="espanhol",arquivo_origem=Q[0]["arquivo_origem"],gabarito=None,anulada=False,alertas=list(q.get("alertas") or []))
        for im in q.get("imagens",[]):
            nn=f"Q{n:03d}ESP_"+os.path.basename(im["arquivo"]).split("_",1)[1]; copia(im["arquivo"],nn); im["arquivo"]="img/"+nn
        q["recortes"]=[ (copia(r,f"Q{n:03d}ESP_"+os.path.basename(r).split("_",1)[1]) or "revisao/"+f"Q{n:03d}ESP_"+os.path.basename(r).split("_",1)[1]) for r in q.get("recortes",[]) ]
        ids=[]
        for tid in q.get("textos_base_ids") or []:
            nt=f"{pid}-TESP{tid.split('-T')[-1]}"
            if nt not in novasT:
                t=copy.deepcopy(TE[tid]); t["id"]=nt; t["questoes"]=[]
                for im in t.get("imagens",[]):
                    nn=f"TESP{tid.split('-T')[-1]}_"+os.path.basename(im["arquivo"]).split("_",1)[1]; copia(im["arquivo"],nn); im["arquivo"]="img/"+nn
                t["recortes"]=[ (copia(r,f"TESP{tid.split('-T')[-1]}_"+os.path.basename(r).split("_",1)[1]) or "revisao/"+f"TESP{tid.split('-T')[-1]}_"+os.path.basename(r).split("_",1)[1]) for r in t.get("recortes",[])]
                novasT[nt]=t
            novasT[nt]["questoes"].append(nid); ids.append(nt)
        q["textos_base_ids"]=ids; q["texto_base_id"]=ids[0] if ids else None
        Q.append(q)
    T+=list(novasT.values())
    Q.sort(key=lambda q:(q["numero"],q.get("idioma") or ""))
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,len(Q),"questões;",sum(1 for q in Q if q.get("idioma")),"com idioma;",len(novasT),"textos-base ingleses")
if __name__=="__main__":
    for p in sys.argv[1:]: run(p)

#!/usr/bin/env python3
# PUC-Campinas Medicina (fabrica v2): corta os PDFs que misturam objetiva e discursiva/redacao, so com as paginas das
# provas objetivas, e grava o catalogo da rodada em _banco/catalogo_drive2/2029_puc_camp_ajustes.json.
# Uso: 00_prepara.py   (idempotente; precisa dos PDFs baixados em "DRIVE NOVO/...")
import json,os,subprocess,sys
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem")
CAT={d["id"]:d for d in json.load(open(R+"/_banco/catalogo_drive2/drive2_puc_camp.json"))}   # catalogo ORIGINAL (o de ajustes aponta para os cortes)
def corta(src,dst,paginas):
    os.makedirs(os.path.dirname(dst),exist_ok=True); tmp=dst+".tmp"; os.makedirs(tmp,exist_ok=True)
    for p in paginas: subprocess.run(["pdfseparate","-f",str(p),"-l",str(p),src,f"{tmp}/p{p:04d}.pdf"],check=True)
    subprocess.run(["pdfunite"]+[f"{tmp}/p{p:04d}.pdf" for p in paginas]+[dst],check=True)
    for f in os.listdir(tmp): os.remove(f"{tmp}/{f}")
    os.rmdir(tmp)
def npag(f): 
    o=subprocess.run(["pdfinfo",f],capture_output=True,text=True).stdout
    return int([l for l in o.split("\n") if l.startswith("Pages:")][0].split()[1])
# (pid, novo pid, dia, edicao, caderno(coluna do gabarito), paginas a manter ou None, gabarito, tipo)
PROVAS=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/provas.json"))
saida=[]
for p in PROVAS:
    b=dict(CAT[p["pid"]]); novo=p.get("novo") or p["pid"]
    pasta=os.path.dirname(b["caminho"])
    if p.get("paginas"):
        dst=f"{pasta}/{novo}_{p['sufixo']}.pdf"
        if not os.path.exists(R+"/"+dst): corta(R+"/"+b["caminho"],R+"/"+dst,p["paginas"])
        b["caminho"]=dst; b["arquivo"]=os.path.basename(dst); b["paginas"]=len(p["paginas"])
    b.update(id=novo,vestibular="PUC-Campinas",edicao=p["edicao"],dia=str(p["dia"]),caderno=p.get("caderno",""),
             gabarito_ids=p["gabarito"],papel="prova",status="a extrair",duplicata_de="",
             observacao=p.get("obs",""))
    if novo!=p["pid"]: b["drive_id"]=""; b["md5"]=""
    saida.append(b)
json.dump(saida,open(R+"/_banco/catalogo_drive2/2029_puc_camp_ajustes.json","w"),ensure_ascii=False,indent=1)
print(len(saida),"provas no catálogo da rodada")

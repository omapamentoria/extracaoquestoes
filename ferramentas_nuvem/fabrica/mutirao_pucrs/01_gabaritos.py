#!/usr/bin/env python3
# Gera mutirao_pucrs/gabaritos/<PID>.json (2011-2015) a partir do gabarito oficial (duas leituras iguais). roda_lote.py usa esse arquivo.
import json,os,re,subprocess,sys
R="/home/user/extracaoquestoes"; D=R+"/ferramentas_nuvem/fabrica/mutirao_pucrs"; sys.path.insert(0,D)
import gab_pucrs_1116 as G
CAT={d["id"]:d for d in json.load(open(R+"/_banco/catalogo_drive2/drive2_puc_rs.json"))}
AJ=json.load(open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json")); os.makedirs(D+"/gabaritos",exist_ok=True)
def baixa(c):
    f=R+"/"+c["caminho"]
    if not os.path.exists(f) or os.path.getsize(f)<1000:
        os.makedirs(os.path.dirname(f),exist_ok=True)
        subprocess.run(["curl","-sL","--retry","3",f"https://drive.usercontent.google.com/download?id={c['drive_id']}&export=download&confirm=t","-o",f])
    return f
cache={}
BLOCO={(1,'FIS'):(1,10),(1,'BIO'):(11,20),(1,'POR'):(21,30),(2,'QUI'):(1,10),(2,'GEO'):(11,20),(2,'HIS'):(21,30),(2,'LIT'):(31,40),(2,'MAT'):(41,50),(2,'ESP'):(51,60),(2,'ING'):(51,60)}
import gab_pucrs_2124 as G2,gab_pucrs_dia as GD
AJ=[a for a in AJ if a.get("papel")=="prova"]
for a in AJ:
    g=a["gabarito_ids"]
    if a["gabarito_ids"].startswith("PRS-G"):   # gabarito externo de um dia (2016 inverno, 2017 verao)
        f=R+"/"+[x for x in json.load(open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json")) if x["id"]==a["gabarito_ids"]][0]["caminho"]
        A=GD.le_A(f); B=GD.le_B(f)
        if A!=B: print("DIVERGE externo",a["gabarito_ids"]); continue
        dia=int(a["dia"]); idi="espanhol" if "_ESP" in a["arquivo"] else "inglês" if "_ING" in a["arquivo"] else None
        mat=re.search(r"_(\d)D_([A-Z]+)\.pdf",a["arquivo"]).group(2); lo,hi=BLOCO[(dia,mat)]
        gab={str(n):v for (i,n),v in A.items() if i==idi and lo<=n<=hi}
        if len(gab)!=10: print("FALTA gabarito externo",a["id"],len(gab))
        json.dump({"gab":gab,"idioma":idi,"fonte":"impressão da página oficial vestibular.pucrs.br (cópia do Educabras)","leituras":"pdftotext-layout == pdfplumber"},open(f"{D}/gabaritos/{a['id']}.json","w"),ensure_ascii=False,indent=1); continue
    if a["ano"]=="2018":
        V=json.load(open(D+"/gabarito_2018_visual.json"))["tabelas"][a["id"]]
        json.dump({"gab":V,"fonte":"gabarito 2018 em imagem","leituras":"duas leituras visuais da imagem, iguais"},open(f"{D}/gabaritos/{a['id']}.json","w"),ensure_ascii=False,indent=1); continue
    if a["ano"]=="2020":
        import gab_pucrs_2020 as G0
        f=baixa(CAT[g]); A=G0.le_A(f); B=G0.le_B(f)
        if A!=B or len(A)!=60: print("DIVERGE/INCOMPLETO 2020",len(A),len(B)); continue
        json.dump({"gab":A,"fonte":CAT[g]["arquivo"],"leituras":"pdftotext-layout == pdfplumber"},open(f"{D}/gabaritos/{a['id']}.json","w"),ensure_ascii=False,indent=1); continue
    if int(a["ano"])>=2021:
        f=baixa(CAT[g]); A=G2.le_A(f); B=G2.le_B(f)
        if A!=B or len(A)!=80: print("DIVERGE/INCOMPLETO",g,len(A),len(B)); continue
        json.dump({"gab":A,"fonte":CAT[g]["arquivo"],"leituras":"pdftotext-layout == pdfplumber"},open(f"{D}/gabaritos/{a['id']}.json","w"),ensure_ascii=False,indent=1); continue
    if g not in cache:
        f=baixa(CAT[g]); A=G.le_A(f); B=G.le_B(f)
        if A!=B: print("DIVERGE",g,[k for k in set(A)|set(B) if A.get(k)!=B.get(k)][:10]); cache[g]=None
        else: cache[g]=A
    if cache[g] is None: continue
    dia=int(a["dia"]); idi="espanhol" if "_ESP" in a["arquivo"] else "inglês" if "_ING" in a["arquivo"] else None
    mat=re.search(r"_(\d)D_([A-Z]+)\.pdf",a["arquivo"]).group(2); lo,hi=BLOCO[(dia,mat)]
    gab={str(n):v for (d,i,n),v in cache[g].items() if d==dia and (i==idi) and lo<=n<=hi}
    if len(gab)!=10: print("FALTA gabarito",a["id"],a["arquivo"],len(gab))
    json.dump({"gab":gab,"idioma":idi,"fonte":CAT[g]["arquivo"],"leituras":"pdftotext-layout == pdfplumber"},open(f"{D}/gabaritos/{a['id']}.json","w"),ensure_ascii=False,indent=1)
print("ok",len(AJ))

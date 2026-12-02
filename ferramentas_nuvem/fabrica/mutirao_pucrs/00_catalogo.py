#!/usr/bin/env python3
# Catalogo ajustado da PUC-RS (2011-2016 verao/inverno): edicao, dia e gabarito de cada PDF por materia.
# V1 = VERAO, V2 = INVERNO (titulo do proprio gabarito oficial). 2014/2015 V1: um unico gabarito (arquivo _1D) vale para os 2 dias.
import json,re
R="/home/user/extracaoquestoes"
base=json.load(open(R+"/_banco/catalogo_drive2/drive2_puc_rs.json")); out=[]
GAB1D={"2014":"P6862","2015":"P6884"}
for d in base:
    if d["papel"]!="prova": continue
    m=re.search(r"PUC-RS_(\d{4})(?:_V(\d))?_(\d)D_",d["arquivo"])
    if not m or not 2011<=int(m.group(1))<=2015: continue
    ano,v,dia=m.group(1),m.group(2),m.group(3)
    x=dict(d); x["edicao"]={"1":"verão","2":"inverno"}[v]; x["dia"]=dia
    if not x["gabarito_ids"]: x["gabarito_ids"]=GAB1D[ano]
    out.append(x)
json.dump(out,open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json","w"),ensure_ascii=False,indent=1)
print(len(out),"provas ajustadas")

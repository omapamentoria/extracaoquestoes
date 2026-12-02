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
    if not m or not 2011<=int(m.group(1))<=2016: continue
    ano,v,dia=m.group(1),m.group(2),m.group(3)
    if ano=="2016" and v=="2": continue   # 2016 V2 (inverno) entra mais abaixo, com o gabarito externo
    x=dict(d); x["edicao"]="regular" if ano=="2016" else {"1":"verão","2":"inverno"}[v]; x["dia"]=dia
    if not x["gabarito_ids"]: x["gabarito_ids"]=GAB1D[ano]
    out.append(x)
# 2016 V2 = INVERNO 2016 e 2017 (sem V) = VERAO 2017: o Drive nao tem o gabarito; usa-se a impressao da pagina oficial vestibular.pucrs.br
# (PDF copiado no Educabras; rodape traz a URL e a data de 13/06/2016 e 05/12/2016) em gabaritos_externos/
EXT={("2016","inverno"):("PRS-G2016I","inverno2016"),("2017","verão"):("PRS-G2017V","verao2017")}
gext=[]
for (ano,ed),(gid,fn) in EXT.items():
    for dia in ("1","2"):
        gext.append({"id":f"{gid}{dia}","status":"apoio (usado com a prova)","grupo":"PUC-RS","vestibular":"PUC-RS","topo":"Privadas","ano":ano,"dia":dia,"papel":"gabarito","origem":"EXTERNO",
                     "arquivo":f"{fn}_dia{dia}.pdf","caminho":f"ferramentas_nuvem/fabrica/mutirao_pucrs/gabaritos_externos/{fn}_dia{dia}.pdf","paginas":1})
for d in base:
    m=re.search(r"PUC-RS_(\d{4})(?:_V(\d))?_(\d)D_",d["arquivo"]) if d["papel"]=="prova" else None
    if not m: continue
    ano,v,dia=m.groups()
    if (ano,v)==("2016","2"): ed="inverno"
    elif (ano,v)==("2017",None): ed="verão"
    else: continue
    gid=EXT[(ano,ed)][0]+dia
    x=dict(d); x["edicao"]=ed; x["dia"]=dia; x["gabarito_ids"]=gid; out.append(x)
out+=gext
# 2021-2024: prova unica (Medicina) de 80 questoes (Espanhol 1-10 / Ingles 1-10 / 11-70); gabarito do vestibular de VERAO
for d in base:
    if d["papel"]=="prova" and d["id"] in ("P6958","P6960","P6962","P6965"):
        x=dict(d); x["edicao"]="verão"; x["dia"]="1"; out.append(x)
# 2018 (verao): HIS-GEO e POR = dia 1; ESP, ING, MAT-FIS, QUI-BIO = dia 2 (gabarito em imagem); 2020 (verao): prova unica de 60 questoes (ESP/ING 1-10 + 11-50)
for d in base:
    if d["papel"]=="prova" and d["id"] in ("P6943","P6944","P6945","P6946","P6947","P6948","P6956"):
        x=dict(d); x["edicao"]="verão"; x["dia"]="1" if d["id"] in ("P6943","P6944","P6956") else "2"; out.append(x)
json.dump(out,open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json","w"),ensure_ascii=False,indent=1)
print(len(out),"provas ajustadas")

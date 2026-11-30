#!/usr/bin/env python3
# Monta _banco/catalogo_drive2/2027_ssa_upe.json: as provas SSA da UPE (Drive novo + Drive antigo "O Mapa Mentoria")
# com vestibular "SSA" (mesma grafia do banco antigo), edicao "SSA 1/2/3" e dia 1/2. Tabela em _banco/fabrica/ssa_upe/tabela.json
import json,re
R="/home/user/extracaoquestoes"
N={x["id"]:x for x in json.load(open(R+"/_banco/catalogo_drive2/drive2_upe.json"))}
O={x["id"]:x for x in json.load(open(R+"/_banco/catalogo_debug.json"))}
M={x["pid"]:x["id"] for x in json.load(open(R+"/ferramentas_nuvem/mapa_drive.json"))}
# (ano, ssa, dia, prova, gabarito, origem)
E=[]
def add(ano,ssa,dia,p,g,orig): E.append(dict(ano=ano,ssa=ssa,dia=dia,pid=p,gab=g,origem=orig))
# Drive novo
for a,s,d,p,g in [(2021,1,1,"P9671","P9670"),(2021,1,2,"P9675","P9674"),(2021,2,1,"P9677","P9676"),(2021,2,2,"P9679","P9678"),(2021,3,2,"P9681","P9680"),
 (2022,2,1,"P9682","P9683"),(2022,2,2,"P9685","P9684"),(2022,3,1,"P9687","P9686"),(2022,3,2,"P9690","P9689"),
 (2023,1,1,"P9692","P9691"),(2023,1,2,"P9694","P9693"),(2023,2,1,"P9696","P9695"),(2023,3,1,"P9698","P9697"),(2023,3,2,"P9700","P9699"),
 (2024,3,1,"P9706","P9705"),(2024,3,2,"P9708","P9707")]: add(a,s,d,p,g,"novo")
# Drive antigo (O Mapa Mentoria / SSA MATERIAL): so o que o Drive novo nao tem
for p in sorted(O):
    x=O[p]
    if x.get("papel")!="prova" or x.get("vestibular")!="SSA" or not re.match(r"P(40[0-1]\d|40[7-9]\d|41\d\d|42[0-3]\d)$",p): continue
    if "SUPER COMBO" not in x["caminho"] and "Provas antigas-SSA" not in x["caminho"]: continue
    if "apostila" in x["arquivo"].lower(): continue
    if x.get("duplicata_de"): continue
    s=int(re.search(r"SSA (\d)",x["fase_etapa"]).group(1)); ano=int(x["ano"]); dia=int(x["dia"] or 0)
    if (ano,s,dia) in {(e["ano"],e["ssa"],e["dia"]) for e in E}: continue
    g=(x.get("gabarito_ids") or "").split()
    if p=="P4205": dia,g=1,["P4202"]   # caderno_de_provas_ssa3.pdf = SSA 3 2015, 1o dia (o gabarito P4203 e do 2o dia)
    add(ano,s,dia,p,g[0] if g else "","antigo")
ALL={}
for e in E:
    p=e["pid"]; src=(N if e["origem"]=="novo" else O)
    for pid,papel in ((p,"prova"),(e["gab"],"gabarito")):
        if not pid: continue
        x=dict(src[pid]); 
        mid=M.get(pid) or x.get("drive_id")
        x.update(grupo="SSA",vestibular="SSA",edicao=f"SSA {e['ssa']}",dia=str(e["dia"] or ""),ano=str(e["ano"]),fase_etapa=f"SSA {e['ssa']}",status=x.get("status") if papel=="gabarito" else "a extrair",drive_id=mid,caminho=f"_fabrica_tmp/ssa_pdfs/{pid}.pdf",papel=papel,duplicata_de="",origem="DRIVE2")
        if papel=="prova": x["gabarito_ids"]=e["gab"]
        x.pop("ja_no_drive_antigo",None)
        ALL[pid]=x
json.dump(list(ALL.values()),open(R+"/_banco/catalogo_drive2/2027_ssa_upe.json","w"),ensure_ascii=False,indent=1)
json.dump(E,open(R+"/_banco/fabrica/ssa_upe/edicoes.json","w"),ensure_ascii=False,indent=1)
for e in E: print(e["ano"],"SSA",e["ssa"],"dia",e["dia"],e["pid"],e["gab"],e["origem"],ALL[e["pid"]].get("questoes_estimadas"),ALL[e["pid"]]["arquivo"][:60], "" if ALL[e["pid"]].get("drive_id") else "SEM DRIVE_ID")
print(len(E))

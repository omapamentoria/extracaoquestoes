#!/usr/bin/env python3
# UNISUL (parte 107): arruma os textos-base ANTES do roda_lote.py (sem --reextrai). Idempotente.
#  - 2022 (P7479): "zombe-teira" e "rir-se" quebrado (hifen de fim de linha / paragrafo partido)
#  - 2026 (P7488): a cronica de Drummond (Q2-Q5) veio colada depois das alternativas da Q1: vira texto-base T0 das Q2-Q5;
#    hifens de fim de linha lidos na pagina (rece-bo, sapotizei-ros, Del-ma, amendo-eiras; "beija- -flores", "tenho- -os",
#    "tico- -ticos", "nao- -sei" = hifen de verdade repetido na quebra); "ti-ti" fica (hifen no meio da linha)
#  - 2027 (P7493): "Leia o poema "Mar", de Sophia..." (T1 nao ligado) volta para o inicio do texto-base das Q3-Q6
import json
R="/home/user/extracaoquestoes/_banco/questoes/Unisul/"
def L(p): return json.load(open(p)); 
def S(p,d): json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
# 2022
d=R+"2022/P7479/"; tb=L(d+"textos_base.json")
for t in tb:
    if t["id"]=="P7479-T1":
        t["texto"]=t["texto"].replace("zombe-teira","zombeteira").replace("para\n\nrir-se","para rir-se")
for t in tb:
    t["texto"]=t["texto"].replace("mini- -breaks","mini-breaks")   # T4 (inglês, Q31-35): hífen repetido na quebra de linha
S(d+"textos_base.json",tb)
# 2026
d=R+"2026/P7488/"; tb=L(d+"textos_base.json"); qs=L(d+"questoes.json")
q1=qs[0]; ap=q1.get("apos_alternativas") or ""
if ap.startswith("Leia a crônica"):
    for a,b in [("rece-\n\nbo","recebo"),("beija- -flores","beija-flores"),("sapotizei-ros","sapotizeiros"),("tenho- -os","tenho-os"),
                ("não- -sei","não-sei"),("Del-ma","Delma"),("amendo-eiras","amendoeiras"),("tico- -ticos","tico-ticos"),
                ("*Jornal do* *Brasil*","*Jornal do Brasil*")]:
        assert a in ap,a; ap=ap.replace(a,b)
    tb.insert(0,{"id":"P7488-T0","texto":ap,"fontes":[],"imagens":[],"alertas":[],"paginas":[3,4],"faixa_questoes":[2,5],
                 "questoes":[f"P7488-Q00{n}" for n in (2,3,4,5)],"recortes":[]})
    q1["apos_alternativas"]=""
    for q in qs:
        if q["numero"] in (2,3,4,5): q["texto_base_id"]="P7488-T0"; q["textos_base_ids"]=["P7488-T0"]
    S(d+"textos_base.json",tb); S(d+"questoes.json",qs)
# 2027
d=R+"2027/P7493/"; tb=L(d+"textos_base.json"); nl=L(d+"textos_nao_ligados.json")
for t in tb:
    if t["id"]=="P7493-T2" and t["texto"].startswith("para responder"):
        t["texto"]="Leia o poema “Mar”, de Sophia de Mello Breyner Andresen, "+t["texto"]
S(d+"textos_base.json",tb); S(d+"textos_nao_ligados.json",[])
print("ok")

#!/usr/bin/env python3
# P7024 (PUC-SP verao 2024): as fontes extraidas trazem lixo "(cid:N)" depois do credito real (era texto do enunciado, ja transcrito
# a mao). Corta cada fonte no primeiro "(cid:" e grava "fontes" limpo em correcoes/puc_sp.json (so nas questoes que ja tem correcao).
import json,glob,re
R="/home/user/extracaoquestoes/"
c=json.load(open(R+"ferramentas_nuvem/fabrica/correcoes/puc_sp.json")); n=0
for g in glob.glob(R+"_fabrica_tmp/puc_sp/int_*.json"):
    d=json.load(open(g))
    for r in d["novas"]+[x["registro"] for x in d["casadas"]]:
        o=r["origem_texto"]
        if o in c and any("(cid:" in f for f in r.get("fontes",[])):
            c[o]["fontes"]=[re.split(r"\(cid:",f)[0].rstrip() for f in r["fontes"]]; n+=1
json.dump(c,open(R+"ferramentas_nuvem/fabrica/correcoes/puc_sp.json","w"),ensure_ascii=False,indent=1); print("fontes limpas",n)

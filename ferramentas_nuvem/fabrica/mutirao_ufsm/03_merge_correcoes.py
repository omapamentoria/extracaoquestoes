#!/usr/bin/env python3
# Junta correcoes/ufsm_*.json (agentes e mão) em correcoes/ufsm.json (o que o roda_lote.py lê). Chaves iguais: listas se somam, motivos se juntam.
import json,glob,os
D="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes"
out={}
for f in sorted(glob.glob(D+"/ufsm_*.json")):
    if f.endswith("_classif.json"): continue
    for k,v in json.load(open(f)).items():
        if k.startswith("_") and isinstance(v,dict):
            out.setdefault(k,{}).update(v)
        elif k not in out: out[k]=v
        else:
            o=out[k]
            for kk,vv in v.items():
                if kk=="motivo": o[kk]=o.get(kk,"")+"; "+vv
                elif isinstance(vv,list) and isinstance(o.get(kk),list): o[kk]=o[kk]+vv
                elif isinstance(vv,dict) and isinstance(o.get(kk),dict): o[kk].update(vv)
                else: o[kk]=vv
json.dump(out,open(D+"/ufsm.json","w"),ensure_ascii=False,indent=1); print(len(out),"entradas em ufsm.json")

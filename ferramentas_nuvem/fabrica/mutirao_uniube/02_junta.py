#!/usr/bin/env python3
# Junta parciais/*.json (auto + um por prova) em correcoes/uniube.json (recomeça do zero a cada rodada: statement_sub não é idempotente).
import json,glob,os
D=os.path.dirname(os.path.abspath(__file__)); out={"_gabarito_decisao":{}}; duv={}
for f in sorted(glob.glob(D+"/parciais/*.json")):
    for k,v in json.load(open(f)).items():
        if k=="_duvidas": duv.update(v); continue
        if k.startswith("_"): continue
        o=out.setdefault(k,{})
        for kk,vv in v.items():
            if kk in ("statement_sub","texto_sub") and kk in o: o[kk]=o[kk]+vv
            elif kk=="motivo" and kk in o: o[kk]=o[kk]+" | "+vv
            else: o[kk]=vv
json.dump(out,open(D+"/../correcoes/uniube.json","w"),ensure_ascii=False,indent=1)
json.dump(duv,open(D+"/duvidas.json","w"),ensure_ascii=False,indent=1)
print(len(out)-1,"questões com correção;",len(duv),"dúvidas")

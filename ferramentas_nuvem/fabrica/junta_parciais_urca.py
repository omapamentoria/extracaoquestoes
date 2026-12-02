# Junta correcoes/urca_base.json (hifens e acentos: mutirao_urca/01,02,03) com correcoes_parciais_urca/<PID>.json (ajudantes) em correcoes/urca.json
import json,glob,os,sys
R="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica"; P=R+"/correcoes_parciais_urca"
out=json.load(open(R+"/correcoes/urca_base.json"))
def mescla(a,b):
    for k,v in b.items():
        if k=="motivo": a[k]=(a.get(k,"")+"; " if a.get(k) else "")+v
        elif k=="texto_sub" and k in a: a[k]=v+a[k] if False else a[k]+[x for x in v if x not in a[k]]   # as trocas dos ajudantes entram depois das de acento/hifen
        else: a[k]=v
for f in sorted(glob.glob(P+"/P*.json")):
    for k,v in json.load(open(f)).items():
        if k.startswith("_") and isinstance(v,dict): out.setdefault(k,{}).update(v)
        else: mescla(out.setdefault(k,{}),v)
json.dump(out,open(R+"/correcoes/urca.json","w"),ensure_ascii=False,indent=1)
print(len(out),"entradas")

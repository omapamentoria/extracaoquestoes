# Junta correcoes_parciais_fcm_mg/<PID>.json em correcoes/fcm_mg.json e <PID>_classif.txt em correcoes/fcm_mg_classif.txt
import json,glob,os,sys
R="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica"; P=R+"/correcoes_parciais_fcm_mg"
EXCLUI=set(sys.argv[1:])   # PIDs que ficam de fora
out={}; cl=["# Classificação FCM-MG conferida à mão, questão por questão (enunciado e alternativas lidos)."]
for f in sorted(glob.glob(P+"/P*.json")):
    pid=os.path.basename(f)[:-5]
    if pid in EXCLUI: continue
    for k,v in json.load(open(f)).items():
        if k.startswith("_") and isinstance(v,dict): out.setdefault(k,{}).update(v)
        else: out[k]=v
    c=f"{P}/{pid}_classif.txt"
    if os.path.exists(c): cl+=[l.strip() for l in open(c) if l.strip() and not l.startswith("#")]
if os.path.exists(R+"/correcoes/fcm_mg_gab.json"): out.update(json.load(open(R+"/correcoes/fcm_mg_gab.json")))
json.dump(out,open(R+"/correcoes/fcm_mg.json","w"),ensure_ascii=False,indent=1)
open(R+"/correcoes/fcm_mg_classif.txt","w").write("\n".join(cl)+"\n")
print(len(out),"entradas;",len(cl)-1,"classificações")

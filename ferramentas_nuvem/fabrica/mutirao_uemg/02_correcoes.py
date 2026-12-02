#!/usr/bin/env python3
# Junta mutirao_uemg/corr_<PID>.py (cada um define CORR = {origem: {...}} e opcionalmente FORA, GAB_OFICIAL, CASA) em correcoes/uemg.json
import glob,json,os,importlib.util
D=os.path.dirname(os.path.abspath(__file__)); R="/home/user/extracaoquestoes"; out={"_fora":{},"_gab_oficial":{},"_gabarito_decisao":{},"_casa":{}}
for f in sorted(glob.glob(D+"/corr_*.py")):
    sp=importlib.util.spec_from_file_location("c",f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for k,v in getattr(m,"CORR",{}).items(): out[k]=v
    out["_fora"].update(getattr(m,"FORA",{})); out["_gab_oficial"].update(getattr(m,"GAB_OFICIAL",{})); out["_casa"].update(getattr(m,"CASA",{}))
json.dump(out,open(R+"/ferramentas_nuvem/fabrica/correcoes/uemg.json","w"),ensure_ascii=False,indent=1)
print("correcoes/uemg.json:",len(out)-4,"correções")

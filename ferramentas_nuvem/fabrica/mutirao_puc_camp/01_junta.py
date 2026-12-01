#!/usr/bin/env python3
# Junta as correcoes do mutirao em correcoes/puc_camp.json: parciais/ (1a rodada, so provas que NAO tiveram a numeracao
# deslocada pela capa) + parciais2/ (2a rodada, vale para todas). Sempre refaz o arquivo do zero (statement_sub nao e idempotente).
import json,glob,os,shutil
R="/home/user/extracaoquestoes"; D=R+"/ferramentas_nuvem/fabrica/mutirao_puc_camp"
AFET={'P6589','P6597','P6602','P6657','P6686','P6695','P6698','P6701','P6704'}
out={}; fora={}; imgs=[]
def junta(f,filtra):
    d=json.load(open(f))
    for k,v in d.items():
        if k=="_fora":
            for o,m in v.items():
                if filtra and o.split('-')[0] in AFET: continue
                fora[o]=m
            continue
        if k.startswith("_"): continue
        if filtra and k.split('-')[0] in AFET: continue
        assert 'motivo' in v,(f,k)
        out[k]=v; fora.pop(k,None)
for f in sorted(glob.glob(D+"/parciais/*.json")): junta(f,True)
for f in sorted(glob.glob(D+"/parciais2/*.json")): junta(f,False)
for k in list(fora):
    if k in out: del fora[k]
for k in ("P6570-Q021","P6686-Q009"): out.pop(k,None)   # transcritas em _banco/transcricoes/<PID>.json (questao que o extrator nao achou)
out["_fora"]=fora
json.dump(out,open(R+"/ferramentas_nuvem/fabrica/correcoes/puc_camp.json","w"),ensure_ascii=False,indent=1)
print("correções:",len(out)-1,"_fora:",len(fora),sorted(fora))

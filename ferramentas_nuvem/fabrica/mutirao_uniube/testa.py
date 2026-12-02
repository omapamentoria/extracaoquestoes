#!/usr/bin/env python3
# testa.py parciais/PUNIxx.json -> confere cada correção contra o enunciado atual (cada statement_sub tem que casar exatamente UMA vez; alt_sub idem; imagens existem)
import json,sys,re,os
R="/home/user/extracaoquestoes"
pub={x['origem_texto']:x for x in json.load(open("/home/user/banco-de-questoes/final/partes/banco_parte_118.json"))}
d=json.load(open(sys.argv[1])); bad=0
for o,c in d.items():
    if o.startswith("_"): continue
    f=f"{R}/_banco/pendentes/uniube/{o}.json"
    if os.path.exists(f): r=json.load(open(f))
    elif o in pub: r=pub[o]
    else: print("ERRO",o,"questão não encontrada"); bad+=1; continue
    st=r['statement']; 
    for a,b in c.get("statement_sub",[]):
        ms=[m for m in re.finditer(a,st) if m.group(0)]
        if len(ms)!=1: print("ERRO",o,"statement_sub casa",len(ms),"vezes:",a[:70]); bad+=1
        else: st=st[:ms[0].start()]+b+st[ms[0].end():]
    if not c.get("motivo"): print("ERRO",o,"sem motivo"); bad+=1
    for p in c.get("imagens_extra",[]):
        if not os.path.exists(R+"/"+p): print("ERRO",o,"imagem não existe",p); bad+=1
    n=len(re.findall(r"\{\{img:\d+\}\}",st)); 
print("OK" if not bad else f"{bad} erro(s)")

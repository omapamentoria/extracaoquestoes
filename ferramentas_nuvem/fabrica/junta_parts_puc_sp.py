#!/usr/bin/env python3
# Junta correcoes/puc_sp_parts/*.json em correcoes/puc_sp.json (as partes mandam sobre o que ja existe; _gab_oficial e _fora sao somados)
import json,glob,re
R="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/"
base=json.load(open(R+"puc_sp.json")); n=0
for f in sorted(glob.glob(R+"puc_sp_parts/*.json")):
    for k,v in json.load(open(f)).items():
        if k=="_fora":
            base.setdefault("_fora",{}).update(v); continue
        if k.startswith("_"):
            base.setdefault(k,{}).update(v); continue
        # <mark> nao e aceito: troca por negrito
        s=json.dumps(v,ensure_ascii=False)
        s=re.sub(r"</?mark>","**",s) if "<mark>" in s else s
        base[k]=json.loads(s); n+=1
json.dump(base,open(R+"puc_sp.json","w"),ensure_ascii=False,indent=1); print("entradas",n)

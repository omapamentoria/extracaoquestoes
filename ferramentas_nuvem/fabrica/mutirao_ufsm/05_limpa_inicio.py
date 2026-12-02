#!/usr/bin/env python3
# O extrator deixa no começo do enunciado o lixo da página anterior: caixa "Anotações" (imagem), número de página, "→ Área ←", ".". Gera correcoes/ufsm_ini.json
# com "descarta_inicio": N (parágrafos iniciais que saem, com a imagem). Roda UMA vez sobre o publicado; não sobrescreve entradas já existentes.
import json,glob,re,os
B="/home/user/banco-de-questoes"; F="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/ufsm_ini.json"
out=json.load(open(F)) if os.path.exists(F) else {}
JUNK=[r"\*\*Anotações\*\*",r"\d{1,2}",r"\.",r"→ \*\*[^*]+\*\* ←",r"\*\*\d{2}\*\*"]
for f in glob.glob(B+"/final/partes/*.json"):
    for q in json.load(open(f)):
        o=q.get("origem_texto") or ""
        if not o.startswith("P9") or o in out: continue
        ps=q["statement"].split("\n\n"); k=0; ant=False
        while k<len(ps):
            p=ps[k].strip()
            if any(re.fullmatch(j,p) for j in JUNK): ant=(p=="**Anotações**"); k+=1
            elif ant and p=="{{img:1}}": ant=False; k+=1
            else: break
        if k: out[o]={"motivo":"lixo da página anterior no começo do enunciado (caixa Anotações, número de página, título de área) retirado","descarta_inicio":k}
json.dump(out,open(F,"w"),ensure_ascii=False,indent=1); print(len(out),"questões com lixo no começo")

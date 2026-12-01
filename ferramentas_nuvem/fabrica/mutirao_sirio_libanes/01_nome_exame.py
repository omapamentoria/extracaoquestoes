#!/usr/bin/env python3
# Depois do roda_lote.py: troca "SÍRIO LIBANÊS" por "SÍRIO-LIBANÊS" (padrão da plataforma) na parte 61. Uso: 01_nome_exame.py <clone do Banco-de-questoes>
import json,sys
f=sys.argv[1]+"/final/partes/banco_parte_61.json"; Q=json.load(open(f)); n=0
for q in Q:
    for k,v in q.items():
        if isinstance(v,str) and "SÍRIO LIBANÊS" in v: q[k]=v.replace("SÍRIO LIBANÊS","SÍRIO-LIBANÊS"); n+=1
json.dump(Q,open(f,"w"),ensure_ascii=False,indent=1); print(n,"campos trocados")

#!/usr/bin/env python3
# UNIOESTE: provas cujo "dia" nao esta escrito no PDF (2010 grupo 2, 2017 manha, 2018 tarde) ficam SEM prova_completa* (decisao do coordenador, 02/12):
# as questoes ficam soltas. Rodar depois do roda_lote.py: tira_prova_completa.py <Banco-de-questoes>
import json,sys
B=sys.argv[1]; f=B+"/final/partes/banco_parte_93.json"; q=json.load(open(f)); n=0
for x in q:
    if (x.get("origem_texto") or "").split("-")[0] in ("P9629","P9645","P9649"):
        for k in ("prova_completa","prova_completa_cor","prova_completa_ordem"):
            if k in x: del x[k]; n+=1
json.dump(q,open(f,"w"),ensure_ascii=False,indent=1); print("campos removidos",n)

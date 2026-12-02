#!/usr/bin/env python3
# UNITINS 2019/1 tarde (P9654): so existe o caderno em INGLES (16-20); marca idioma "inglês" para casar com a coluna IN do gabarito.
import json,glob
for f in glob.glob("/home/user/extracaoquestoes/_banco/questoes/UNITINS/2019/P9654/questoes.json"):
    q=json.load(open(f))
    for x in q:
        if 16<=x["numero"]<=20 and not x.get("idioma"): x["idioma"]="inglês"
    json.dump(q,open(f,"w"),ensure_ascii=False,indent=1); print("P9654: idioma marcado em",sum(1 for x in q if x.get("idioma")))

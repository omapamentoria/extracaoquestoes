#!/usr/bin/env python3
# junta corr_2021_2023.json + corr_2022.json em correcoes/uems.json
import json
o={}
for f in ("mutirao_uems/corr_2021_2023.json","mutirao_uems/corr_2022.json"):
    for k,v in json.load(open(f)).items():
        if k in o and k.startswith("_"): o[k].update(v)
        else: o[k]=v
json.dump(o,open("correcoes/uems.json","w"),ensure_ascii=False,indent=1); print(len(o))

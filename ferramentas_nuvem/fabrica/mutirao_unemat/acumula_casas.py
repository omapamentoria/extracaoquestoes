# lê _banco/pendentes/unemat/*.json com motivo "casamento" (semelhança >= 0.78 com uma questão do banco antigo) e guarda em casas.json
import json,glob,re,os
R="/home/user/extracaoquestoes"; F=R+"/ferramentas_nuvem/fabrica/mutirao_unemat/casas.json"
C=json.load(open(F)) if os.path.exists(F) else {}
for f in glob.glob(R+"/_banco/pendentes/unemat/*.json"):
    d=json.load(open(f))
    for m in d["motivos"]:
        r=re.match(r"semelhança ([\d.]+) com a questão (\d+) do banco",m["texto"])
        if r and float(r.group(1))>=0.78: C[f.split("/")[-1][:-5]]=[int(r.group(2)),float(r.group(1))]
json.dump(C,open(F,"w"),indent=1); print(len(C),"casamentos")

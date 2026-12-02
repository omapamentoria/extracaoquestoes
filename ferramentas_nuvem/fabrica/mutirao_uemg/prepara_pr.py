#!/usr/bin/env python3
# Prepara o clone do Banco para o PR da UEMG: junta tudo na parte 95, devolve a parte 28 ao que era, tira as provas que NAO ficaram completas
# (e as imagens delas), confere ids unicos no banco inteiro e escreve final/notas_gabarito_uemg.json. Uso: prepara_pr.py [clone]
import json,glob,os,subprocess,sys,collections,re
B=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes"
PRELIM={"P8504":"gabarito PRELIMINAR oficial da UEMG 2017 (Fundação CEFETMINAS), tratado como oficial por decisão do Matheus",
        "P8506":"gabarito PRELIMINAR oficial da UEMG 2018, tratado como oficial por decisão do Matheus",
        "P8508":"gabarito OFICIAL – PRELIMINAR da UEMG 2019, tratado como oficial por decisão do Matheus",
        "P8514":"gabarito PRELIMINAR da UEMG 2024, tratado como oficial por decisão do Matheus"}
p95=B+"/final/partes/banco_parte_95.json"; p28=B+"/final/partes/banco_parte_28.json"
reg=json.load(open(p95)); old28={q["id"] for q in json.loads(subprocess.run(["git","-C",B,"show","HEAD:final/partes/banco_parte_28.json"],capture_output=True,text=True).stdout)}
for f in glob.glob(B+"/final/partes/*.json"):
    if f in (p95,): continue
    d=json.load(open(f)); novos=[q for q in d if q["id"] not in {x["id"] for x in json.loads(subprocess.run(["git","-C",B,"show","HEAD:final/partes/"+os.path.basename(f)],capture_output=True,text=True).stdout)} ] if f==p28 else []
    reg+=novos
if True: subprocess.run(["git","-C",B,"checkout","final/partes/banco_parte_28.json"])
por=collections.defaultdict(list)
for q in reg: por[q["origem_texto"].split("-")[0]].append(q)
ok={p for p,l in por.items() if all(q.get("prova_completa") for q in l)}; fora=sorted(set(por)-ok)
final=[q for p in sorted(ok) for q in por[p]]
ids=[q["id"] for q in final]; assert len(ids)==len(set(ids)),"ids repetidos na parte 95"
outros=set()
for f in glob.glob(B+"/final/partes/*.json"):
    if f!=p95: outros|={q["id"] for q in json.load(open(f))}
assert not (set(ids)&outros),"ids ja existem em outras partes"
for p in fora:
    for q in por[p]:
        for im in glob.glob(f"{B}/imagens/{q['id']}_*.webp"): os.remove(im)
json.dump(final,open(p95,"w"),ensure_ascii=False,indent=1)
notas={}
for q in final:
    p=q["origem_texto"].split("-")[0]; t=[]
    if q["gabarito"]=="anulada": t.append("Questão anulada no gabarito oficial da UEMG.")
    if p in PRELIM: t.append("Gabarito: "+PRELIM[p]+".")
    if t: notas[str(q["id"])]=" ".join(t)
json.dump(notas,open(B+"/final/notas_gabarito_uemg.json","w"),ensure_ascii=False,indent=1)
print("provas completas:",len(ok),sorted(ok)); print("fora:",fora); print("questoes:",len(final),"notas:",len(notas))

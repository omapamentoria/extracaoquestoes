#!/usr/bin/env python3
# Pos-processo: prova_completa* so fica nas provas (ano, edicao, dia) em que TODAS as materias (inclusive espanhol e ingles) estao completas;
# nas versoes de lingua (PDF _ESP/_ING, 2011-2016) poe o campo idioma.
# Uso: 02_prova_completa.py <banco> <correcoes.json> PID...
import json,glob,sys,collections
R="/home/user/extracaoquestoes"; B=sys.argv[1]; fora=json.load(open(sys.argv[2])).get("_fora",{}); PIDS=sys.argv[3:]
AJ=[a for a in json.load(open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json")) if a["id"] in PIDS]
grp={a["id"]:(a["ano"],a["edicao"],a["dia"]) for a in AJ}
esperado={a["id"]:len(json.load(open(f"{R}/_banco/questoes/PUC-RS/{a['ano']}/{a['id']}/questoes.json"))) for a in AJ}
f=B+"/final/partes/banco_parte_117.json"; qs=json.load(open(f))
pub=collections.Counter((q.get("origem_texto") or "").split("-")[0] for q in qs)
comp=collections.defaultdict(lambda:True)
for a in AJ:
    n_fora=sum(1 for o in fora if o.startswith(a["id"]+"-"))
    if n_fora or pub[a["id"]]!=esperado[a["id"]]: comp[grp[a["id"]]]=False
tirados=0; idi=0
for q in qs:
    pid=(q.get("origem_texto") or "").split("-")[0]
    if pid not in grp: continue
    a=next(x for x in AJ if x["id"]==pid)
    if not q.get("idioma"):
        l="espanhol" if "_ESP" in a["arquivo"] else "inglês" if "_ING" in a["arquivo"] else None
        if l: q["idioma"]=l; idi+=1
    if not comp[grp[pid]]:
        for k in ("prova_completa","prova_completa_cor","prova_completa_ordem"):
            if k in q: del q[k]; tirados+=1
json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1)
print("campos retirados:",tirados,"| idioma preenchido:",idi)
for k,v in sorted(comp.items()): print(k,"COMPLETA" if v else "incompleta (fora do simulado)")

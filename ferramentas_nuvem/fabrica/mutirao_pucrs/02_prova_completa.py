#!/usr/bin/env python3
# Pos-processo: prova_completa* so fica nas provas (ano, edicao, dia) em que TODAS as materias (inclusive espanhol e ingles) estao completas.
# Uso: 02_prova_completa.py <banco> ; imprime o quadro das provas.
import json,glob,sys,collections
R="/home/user/extracaoquestoes"; B=sys.argv[1]
AJ=json.load(open(R+"/_banco/catalogo_drive2/2117_pucrs_ajustes.json")); grp={a["id"]:(a["ano"],a["edicao"],a["dia"]) for a in AJ}
esperado={a["id"]:len(json.load(open(f"{R}/_banco/questoes/PUC-RS/{a['ano']}/{a['id']}/questoes.json"))) for a in AJ}
dados={f:json.load(open(f)) for f in glob.glob(B+"/final/partes/banco_parte_117.json")}
pub=collections.Counter(); comp=collections.defaultdict(lambda:True)
for qs in dados.values():
    for q in qs:
        pid=(q.get("origem_texto") or "").split("-")[0]
        if pid in grp: pub[pid]+=1
fora=json.load(open(R+"/ferramentas_nuvem/fabrica/correcoes/pucrs.json")).get("_fora",{})
for a in AJ:
    n_fora=sum(1 for o in fora if o.startswith(a["id"]+"-"))
    if pub[a["id"]]!=esperado[a["id"]]-n_fora or n_fora: comp[grp[a["id"]]]=False
    comp[grp[a["id"]]]&=True
tirados=0
for f,qs in dados.items():
    for q in qs:
        pid=(q.get("origem_texto") or "").split("-")[0]
        if pid in grp and not comp[grp[pid]]:
            for k in ("prova_completa","prova_completa_cor","prova_completa_ordem"):
                if k in q: del q[k]; tirados+=1
    json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1)
print("campos retirados:",tirados)
for k,v in sorted(comp.items()): print(k,"COMPLETA" if v else "incompleta (fora do simulado)")

#!/usr/bin/env python3
# FPS: classificacao conferida a mao (o vizinho mais parecido erra nas questoes novas). Rodar DEPOIS do roda_tudo.sh.
# Uso: 06_classif.py <pasta do banco>   ; tabela: (prova_completa, ordem) -> subassunto
import json,sys,glob
R="/home/user/extracaoquestoes"
M=json.load(open(R+"/docs/plataforma/mapa_banco_2026-09-30.json"))
SUB={s["codigo"]:s for s in M["subassuntos"] if s["ativo"]}; ASS={a["codigo"]:a for a in M["assuntos"]}; MAT={m["codigo"]:m for m in M["materias"]}
P="FPS MEDICINA 2018 1º semestre - dia 1"
TAB={(P,19):"A033-04",(P,20):"A033-05",(P,31):"A041-03",(P,32):"A047-01"}
for f in glob.glob(sys.argv[1]+"/final/partes/banco_parte_*.json"):
    L=json.load(open(f)); n=0
    for q in L:
        s=TAB.get((q.get("prova_completa"),q.get("prova_completa_ordem")))
        if not s: continue
        a=ASS[SUB[s]["assunto_codigo"]]; m=MAT[a["materia_codigo"]]
        q.update({"area_codigo":m["area_codigo"],"materia_codigo":m["codigo"],"assunto_codigo":a["codigo"],"subassunto_codigo":s}); n+=1
    if n: json.dump(L,open(f,"w"),ensure_ascii=False,separators=(",",":") if open(f).read().count("\n")<=1 else None); print(f,n)

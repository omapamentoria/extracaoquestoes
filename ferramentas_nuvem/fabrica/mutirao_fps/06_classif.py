#!/usr/bin/env python3
# FPS: classificacao conferida a mao (o vizinho mais parecido erra nas questoes novas). Rodar DEPOIS do roda_tudo.sh.
# Uso: 06_classif.py <pasta do banco>   ; tabela: (prova_completa, ordem) -> subassunto
import json,sys,glob
R="/home/user/extracaoquestoes"
M=json.load(open(R+"/docs/plataforma/mapa_banco_2026-09-30.json"))
SUB={s["codigo"]:s for s in M["subassuntos"] if s["ativo"]}; ASS={a["codigo"]:a for a in M["assuntos"]}; MAT={m["codigo"]:m for m in M["materias"]}
P="FPS MEDICINA 2018 1º semestre - dia 1"
TAB={(P,19):"A033-04",(P,20):"A033-05",(P,31):"A041-03",(P,32):"A047-01"}
P2="FPS MEDICINA 2024 1º semestre - dia 1"
C2="A002-03 A007-03 A012-02 A011-01 A004-05 A002-01 A003-05 A003-03 A012-03 A002-02 A088-01 A087-01 A088-03 A096-03 A085-01 A085-01 A091-02 A095-02 A085-01 A085-01 A088-02 A095-02 A094-02 A092-01 A100-01 A100-01 A012-03 A100-01 A100-01 A100-01 A100-01 A100-01 A051-01 A052-04 A055-02 A073-01 A058-02 A054-04 A084-01 A064-01 A067-02 A062-01 A061-04 A067-03 A067-02 A061-04 A074-01 A070-04 A076-01 A070-04 A080-01 A083-02 A078-01 A075-01".split()
for i,c in enumerate(C2,1): TAB[(P2,i)]=c
P3="FPS MEDICINA 2019 1º semestre - dia 2"
C3="A085-01 A088-04 A092-01 A088-02 A085-01 A087-02 A087-02 A088-04 A088-02 A087-02 A090-03 A086-01 A096-04 A096-04 A095-02 A093-01 A011-03 A004-04 A002-05 A004-03 A002-02 A002-01 A007-04 A010-03 A014-01 A015-02 A018-03 A017-02 A018-05 A018-03 A022-01 A021-04 A020-02 A020-03".split()
for i,c in enumerate(C3,1): TAB[(P3,i)]=c
for f in glob.glob(sys.argv[1]+"/final/partes/banco_parte_*.json"):
    L=json.load(open(f)); n=0
    for q in L:
        s=TAB.get((q.get("prova_completa"),q.get("prova_completa_ordem")))
        if not s: continue
        a=ASS[SUB[s]["assunto_codigo"]]; m=MAT[a["materia_codigo"]]
        q.update({"area_codigo":m["area_codigo"],"materia_codigo":m["codigo"],"assunto_codigo":a["codigo"],"subassunto_codigo":s}); n+=1
    if n: json.dump(L,open(f,"w"),ensure_ascii=False,separators=(",",":") if open(f).read().count("\n")<=1 else None); print(f,n)

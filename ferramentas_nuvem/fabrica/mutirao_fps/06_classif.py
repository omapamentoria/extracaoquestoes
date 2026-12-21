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
P4="FPS MEDICINA 2020 1º semestre - dia 1"
C4="A100-01 A100-02 A100-02 A100-01 A100-02 A100-01 A100-01 A100-01 A100-03 A100-01 A033-05 A030-04 A031-02 A032-03 A032-06 A033-03 A029-03 A027-01 A028-02 A032-05 A044-01 A042-02 A040-02 A047-02 A040-01 A039-03 A045-06 A036-04 A045-01 A045-09 A043-01 A041-02 A041-01 A038-01 A037-01 A037-02 A052-03 A054-01 A054-04 A067-02 A057-04 A058-02 A064-01 A058-03 A067-01 A065-02 A061-02 A061-06 A061-05 A068-03 A061-01 A061-04".split()
for i,c in enumerate(C4,1): TAB[(P4,i)]=c
P5="FPS MEDICINA 2020 1º semestre - dia 2"
C5="A085-01 A085-01 A088-04 A090-03 A085-01 A085-01 A085-01 A088-02 A088-02 A085-01 A085-01 A086-01 A095-02 A094-03 A096-03 A096-04 A002-02 A011-02 A004-05 A006-09 A002-03 A012-02 A002-02 A011-03 A014-01 A015-04 A015-01 A018-05 A017-01 A019-04 A021-02 A022-01 A021-05 A020-03".split()
for i,c in enumerate(C5,1): TAB[(P5,i)]=c
TAB[("FPS MEDICINA 2023 1º semestre - dia 2",40)]="A032-03"
TAB[("FPS MEDICINA 2022 2º semestre - dia 2",36)]="A033-04"
P6="FPS MEDICINA 2017 1º semestre - dia 2"
C6="A085-01 A088-02 A085-01 A085-01 A088-01 A085-01 A088-04 A085-01 A085-01 A088-01 A092-01 A090-01 A095-01 A095-01 A096-03 A096-04 A004-05 A004-05 A003-02 A003-02 A011-03 A012-03 A002-02 A007-03 A014-01 A015-04 A015-01 A015-03 A019-02 A018-03 A020-03 A022-01 A021-02 A021-04".split()
for i,c in enumerate(C6,1): TAB[(P6,i)]=c
P7="FPS MEDICINA 2018 1º semestre - dia 2"
C7="A085-01 A085-01 A085-02 A085-01 A088-02 A085-01 A085-01 A088-04 A085-01 A085-01 A090-03 A086-03 A096-03 A095-01 A096-04 A095-02 A002-03 A011-01 A004-05 A003-05 A004-04 A002-02 A010-03 A002-03 A014-01 A014-04 A021-03 A018-03 A018-06 A019-01 A017-02 A020-03 A021-03 A021-05".split()
for i,c in enumerate(C7,1): TAB[(P7,i)]=c
P8="FPS MEDICINA 2019 2º semestre - dia 1"
for n,c in {16:"A032-04",26:"A038-02",31:"A041-04",44:"A080-02"}.items(): TAB[(P8,n)]=c
P9="FPS MEDICINA 2024 1º semestre - dia 2"
for n,c in {15:"A045-04",17:"A015-01",19:"A015-03",23:"A021-02",29:"A029-01",33:"A032-03",38:"A033-05"}.items(): TAB[(P9,n)]=c
P10="FPS MEDICINA 2022 2º semestre - dia 1"
for n,c in {25:"A100-03",26:"A100-03",27:"A100-03",43:"A054-04"}.items(): TAB[(P10,n)]=c
P11="FPS MEDICINA 2019 1º semestre - dia 1"
TAB[(P11,44)]="A058-05"
P12="FPS MEDICINA 2024 2º semestre - dia 2"
TAB[(P12,11)]="A041-03"
P13="FPS MEDICINA 2025 1º semestre - dia 1"
TAB[(P13,10)]="A004-06"
P14="FPS MEDICINA 2025 1º semestre - dia 2"
TAB.update({(P14,9):"A041-05",(P14,34):"A015-03",(P14,35):"A019-02"})
P15="FPS ODONTOLOGIA 2020 1º semestre - dia 1"; P16="FPS ODONTOLOGIA 2020 1º semestre - dia 2"
TAB[(P15,31)]="A045-09"
TAB.update({(P16,25):"A014-01",(P16,27):"A015-01",(P16,28):"A018-05",(P16,30):"A019-04",(P16,32):"A022-01",(P16,33):"A021-05",(P16,34):"A020-03"})
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"classif_outros.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"classif_novas.py")).read())
for f in glob.glob(sys.argv[1]+"/final/partes/banco_parte_*.json"):
    L=json.load(open(f)); n=0
    for q in L:
        s=TAB.get((q.get("prova_completa"),q.get("prova_completa_ordem")))
        if not s: continue
        a=ASS[SUB[s]["assunto_codigo"]]; m=MAT[a["materia_codigo"]]
        q.update({"area_codigo":m["area_codigo"],"materia_codigo":m["codigo"],"assunto_codigo":a["codigo"],"subassunto_codigo":s}); n+=1
    if n: json.dump(L,open(f,"w"),ensure_ascii=False,separators=(",",":") if open(f).read().count("\n")<=1 else None); print(f,n)

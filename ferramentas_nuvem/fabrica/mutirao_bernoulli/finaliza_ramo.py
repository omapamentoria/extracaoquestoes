#!/usr/bin/env python3
# finaliza_ramo.py <ano>: grava final/notas_gabarito_bernoulli.json (anuladas oficiais do lote) e comita; imprime o resumo do ramo
import json,subprocess,sys,re,collections,os
B="/home/user/banco-de-questoes"; a=sys.argv[1]; br=f"claude/fabrica-simulado-bernoulli-{a}"; BASE="origin/claude/busy-tesla-cibdm3"
R="/home/user/extracaoquestoes"
sh=lambda *x:subprocess.run(["git","-C",B,*x],capture_output=True,text=True)
sh("checkout","-q","-f",br)
rel=json.load(open(f"{R}/_banco/fabrica/bernoulli_{a}/relatorio.json"))
files=sh("diff","--name-only",BASE,br).stdout.split()
notas={}; comp=collections.Counter(); novas=0; alt=0
for f in files:
    if f.startswith("final/partes/"):
        new=json.load(open(f"{B}/{f}")); old=sh("show",f"{BASE}:{f}")
        oldd={q["id"]:q for q in json.loads(old.stdout)} if old.returncode==0 else {}
        for q in new:
            pid=(q.get("origem_texto") or "").split("-")[0]
            if pid not in rel["provas"]: continue
            if q["id"] not in oldd: novas+=1
            elif oldd[q["id"]]!=q: alt+=1
            if q.get("gabarito")=="anulada":
                notas[str(q["id"])]=f"Questão anulada pela própria Bernoulli: a folha de gabarito oficial do simulado marca ANULADA (ou deixa a linha sem marca) e a resolução oficial explica o motivo. Origem {q['origem_texto']}."
            if q.get("prova_completa"): comp[q["prova_completa"]]+=1
if notas:
    json.dump(notas,open(f"{B}/final/notas_gabarito_bernoulli.json","w"),ensure_ascii=False,indent=1)
    sh("add","--sparse","final")
    subprocess.run(["git","-C",B,"-c","user.name=Claude","-c","user.email=noreply@anthropic.com","commit","-q","-m","Notas de gabarito: questoes anuladas pela Bernoulli ("+a+")\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01LaGmkUZ8VyArHK2ePinko4"])
ref=json.load(open(f"{B}/final/comentarios_a_refazer_2026-12_bernoulli.json")) if os.path.exists(f"{B}/final/comentarios_a_refazer_2026-12_bernoulli.json") else []
print(json.dumps({"ano":a,"novas":novas,"alteradas":alt,"anuladas":len(notas),"gab_corrigidos":len(ref),"provas_completas":dict(comp),"ids_corrigidos":[x["id"] for x in ref]},ensure_ascii=False))

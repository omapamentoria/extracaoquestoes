#!/usr/bin/env python3
# PUC-SP: questoes que o extrator nao achou e que o mutirao transcreveu (correcoes/puc_sp.json, statement_sub com "\A").
# Monta _banco/transcricoes/<PID>.json ("_novas") e deixa a entrada em puc_sp.json so com o "motivo" (a questao ja nasce com o texto).
# Rodar DEPOIS de junta_parts_puc_sp.py e ANTES do roda_lote.py.
import json,re,os,glob,collections
R="/home/user/extracaoquestoes/"; CF=R+"ferramentas_nuvem/fabrica/correcoes/puc_sp.json"
c=json.load(open(CF)); por=collections.defaultdict(dict); n=0
for o in list(c):
    if o.startswith("_"): continue
    pid,num=o.split("-Q"); num=int(num)
    qf=[f for f in glob.glob(R+f"_banco/questoes/PUC-SP/*/{pid}/questoes.json")][0]
    qs=json.load(open(qf))
    if any(q["numero"]==num for q in qs): continue
    e=c[o]; sub=e["statement_sub"][0][1] if e.get("statement_sub") else ""
    for a,b in e.get("statement_sub",[])[1:]: sub+=b if a==r"\Z" else ""
    pasta=os.path.dirname(qf); extra=e.get("imagens_extra",[])
    sub=re.sub(r"\{\{fonte:\d+\}\}","",sub); sub=re.sub(r"\{\{imgx:(\d+)\}\}",r"{{img:\1}}",sub)
    alts={k:re.sub(r"\{\{imgx:(\d+)\}\}",r"{{img:\1}}",re.sub(r"\{\{fonte:\d+\}\}","",v)) for k,v in e.get("alternativas",{}).items()}
    viz=[q["numero"] for q in qs if abs(q["numero"]-num)<=2] or [qs[0]["numero"]]
    por[pid][str(num)]={"modelo":min(viz,key=lambda v:abs(v-num)),"enunciado":sub.strip(),"alternativas":alts,"fontes":e.get("fontes",[]),
        "apos_alternativas":e.get("apos_alternativas",""),"imagens":[{"id":k+1,"arquivo":os.path.relpath(R+p,pasta)} for k,p in enumerate(extra)],
        "nota":"transcrita lendo a página do PDF (mutirão): "+e.get("motivo","")}
    c[o]={"motivo":"questão que o extrator não achou: transcrita à mão (_banco/transcricoes)"}; n+=1
for pid,d in por.items():
    os.makedirs(R+"_banco/transcricoes",exist_ok=True); tp=R+f"_banco/transcricoes/{pid}.json"
    J=json.load(open(tp)) if os.path.exists(tp) else {}; J.setdefault("_novas",{}).update(d); json.dump(J,open(tp,"w"),ensure_ascii=False,indent=1)
json.dump(c,open(CF,"w"),ensure_ascii=False,indent=1); print("injetadas",n,{k:list(v) for k,v in por.items()})

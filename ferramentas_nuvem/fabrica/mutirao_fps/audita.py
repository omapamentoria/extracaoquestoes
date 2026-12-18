#!/usr/bin/env python3
# audita a extracao das provas FPS: contaminacao da capa, alternativas, tamanho, alertas por tipo
import json,sys,re,collections
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
R="/home/user/extracaoquestoes"
COVER=re.compile(r"Só abra este caderno|Preencha os dados pessoais|Esta prova contém|Ao receber a folha|Assinale a resposta de cada|Para marcar a folha|Não risque|Os fiscais não|Se a Comissão")
for pid,c in CAT.items():
    if c.get("grupo")!="FPS" or c["papel"]!="prova": continue
    try: Q=json.load(open(f"{R}/_banco/questoes/FPS/{c['ano']}/{pid}/questoes.json"))
    except Exception: print(pid,"SEM"); continue
    cov=[q["numero"] for q in Q if COVER.search(q["enunciado"] or "")]
    na=[q["numero"] for q in Q if len(q["alternativas"])!=5 or any(not a["texto"].strip() for a in q["alternativas"])]
    big=[q["numero"] for q in Q if len(q.get("paginas",[]))>3]
    t=collections.Counter(re.sub(r"[^a-zçãõé ]","",a.lower())[:28] for q in Q for a in q.get("alertas",[]))
    print(pid,c["prova_completa_nome"][4:],len(Q),"capa",cov,"alts≠5",na,"paginas>3",big,"| alertas:",sum(t.values()))

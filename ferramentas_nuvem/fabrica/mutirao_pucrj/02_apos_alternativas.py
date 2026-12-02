#!/usr/bin/env python3
# Pendentes "texto depois das alternativas" / "figura depois da E descartada": o que sobra é só a marca d'água RASCUNHO (letras
# soltas), o título da seção seguinte ou as questões DISCURSIVAS de Matemática (fora do banco). Limpa o apos_alternativas.
import json,glob,re,os
R="/home/user/extracaoquestoes"; CF=R+"/ferramentas_nuvem/fabrica/correcoes/pucrj.json"
C=json.load(open(CF)) if os.path.exists(CF) else {}
n=0; sobra=[]
for f in sorted(glob.glob(R+"/_banco/pendentes/pucrj/*.json")):
    d=json.load(open(f)); tipos={m["tipo"] for m in d["motivos"]}
    if not ({"texto depois das alternativas","figura"}&tipos) or (tipos-{"texto depois das alternativas","figura","hífen"}): continue
    if any(m["tipo"]=="figura" and "depois da alternativa E" not in m["texto"] for m in d["motivos"]): continue
    a=d.get("apos_alternativas") or ""
    if not a: continue
    t=a.split("**Questão 1 (Valor")[0]
    t=re.sub(r"\*\*[A-Z]\*\*","",t); t=re.sub(r"\*\*(CIÊNCIAS|HUMANAS|DA NATUREZA|PROVA DISCURSIVA|DE MATEMÁTICA|DE BIOLOGIA|DE|MATEMÁTICA|CIÊNCIAS HUMANAS|CIÊNCIAS DA NATUREZA)\*\*","",t)
    if t.strip(): sobra.append((d["origem"],t.strip()[:80])); continue
    if "hífen" in tipos: continue
    C.setdefault(d["origem"],{}).update({"motivo":"texto depois das alternativas era só a marca d'água RASCUNHO, o título da seção seguinte ou as questões discursivas de Matemática (fora do banco); removido","apos_alternativas":""}); n+=1
json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1); print("corrigidas",n,"sobra",sobra)

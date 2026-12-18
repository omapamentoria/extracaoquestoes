#!/usr/bin/env python3
# Varre as questoes JA publicadas (parte 133 + 22 + 74) das provas deste lote e grava auto.json com correcoes de rotina:
#  faixas decorativas (imagem larga e baixa) fora; "**#####**" fora; expoente "<sup>−</sup><sup>N</sup>" junto; "Note e adote" colado na alternativa -> apos_alternativas.
#  Rode UMA vez por mudanca de lote (o 01_correcoes.py le o auto.json); manual vence.
import json,re,sys,os
from PIL import Image
B="/home/user/banco-de-questoes/"; PIDS=sys.argv[1].split(","); SAI=os.path.dirname(os.path.abspath(__file__))+"/auto.json"
by={}
for f in ("final/partes/banco_parte_133.json","final/partes/banco_parte_22.json","final/partes/banco_parte_74.json"):
    d=json.load(open(B+f)); d=d if isinstance(d,list) else d.get("questoes",d)
    for q in d:
        if (q.get("origem_texto") or "").split("-")[0] in PIDS: by[q["origem_texto"]]=q
A=json.load(open(SAI)) if os.path.exists(SAI) else {}   # acumula: o que ja foi corrigido some da varredura, mas a correcao continua valendo
for o,q in sorted(by.items()):
    c={}
    bars=[k for k,im in enumerate(q.get("imagens") or [],1) if (lambda s:s[0]>8*s[1] and s[1]<150 and q["origem_texto"].startswith("P7724"))(Image.open(B+"imagens/"+im).size)]
    if bars: c["remove_imagens"]=bars
    txt=q["statement"]+(q.get("apos_alternativas") or "")+" ".join(a["texto"] for a in q["alternativas"])
    subs=[]
    if "#####" in txt: subs.append([r"\n*\*\*#{3,}\*\*",""])
    for m in sorted(set(re.findall(r"(?:\*\*)?<sup>[−-]</sup>(?:\*\*)?<sup>\d+</sup>",txt))):
        n=re.search(r"<sup>(\d+)</sup>$",m).group(1); subs.append([re.escape(m),f"<sup>−{n}</sup>"])
    if subs: c["texto_sub"]=subs
    alts=[(a["letra"],a["texto"]) for a in q["alternativas"]]
    com=[(L,t) for L,t in alts if "Note e adote" in t]
    if com and len(com)==1:
        L,t=com[0]; i=t.index("Note e adote"); nova=[[l,(t[:i].strip() if l==L else tt)] for l,tt in alts]
        c["alternativas_lista"]=nova; c["apos_alternativas"]=((q.get("apos_alternativas") or "").strip()+"\n\n" if (q.get("apos_alternativas") or "").strip() else "")+"Note e adote:\n\n"+t[i+len("Note e adote"):].lstrip(": ").strip()
    elif com: c["_manual"]="Note e adote intercalado nas alternativas: corrigir à mão"
    if c and o in A:
        for k_,v_ in c.items():
            if k_ not in A[o] or k_=="motivo": A[o][k_]=v_
            elif k_=="texto_sub": A[o][k_]+= [p for p in v_ if p not in A[o][k_]]
        continue
    if c: c["motivo"]="rotina: "+"; ".join(k for k in ("faixa decorativa" if bars else "","#####" if "#####" in txt else "","expoente" if any('sup' in s[0] for s in subs) else "","Note e adote colado" if com else "") if k); A[o]=c
json.dump(A,open(SAI,"w"),ensure_ascii=False,indent=1); print(len(A),"questões com correção de rotina;",sum(1 for v in A.values() if "_manual" in v),"manuais")
for o,v in A.items():
    if "_manual" in v: print("MANUAL",o)

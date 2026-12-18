#!/usr/bin/env python3
# Junta os gabaritos corrigidos de todos os lotes + evidencia da resolucao oficial -> _banco/fabrica/bernoulli/corrigidos.json
import json,glob,re,sys,subprocess,os
R="/home/user/extracaoquestoes"; BANCO="/home/user/banco-de-questoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import folhas as F, resolucao as RS
base={}
fs=subprocess.run(["git","-C",BANCO,"ls-tree","-r","--name-only","origin/claude/busy-tesla-cibdm3","final/partes/"],capture_output=True,text=True).stdout.split()
for f in fs:
    for q in json.loads(subprocess.run(["git","-C",BANCO,"show","origin/claude/busy-tesla-cibdm3:"+f],capture_output=True,text=True).stdout):
        if q.get("instituicao")=="Bernoulli": base[q["id"]]=q
out=[]
for a in range(2019,2027):
    rel=json.load(open(f"{R}/_banco/fabrica/bernoulli_{a}/relatorio.json"))
    for pid,v in rel["provas"].items():
        for idb,gb,go in v.get("gab_corrigido",[]):
            q=base.get(idb)
            if not q: continue
            m=re.match(r"(P\d+)-Q(\d+)(?:-(ING|ESP))?",q["origem_texto"]); n=int(m.group(2)); idi={"ING":"inglês","ESP":"espanhol"}.get(m.group(3))
            ev=[]
            for r in F.folhas_de(pid):
                b=RS.blocos(R+"/"+CAT[r["pid"]]["caminho"]).get((n,idi if n<=5 else None))
                if b:
                    t=re.sub(r"\s+"," ",b["texto"]); i=t.find("Resolução")
                    ev.append({"gab_pid":r["pid"],"cab":b["cab"],"corpo":sorted(b["corpo"]),"trecho":t[i:i+500] if i>=0 else t[-500:]})
            auto=any(e["cab"]==go and go in e["corpo"] for e in ev)
            out.append({"ano":a,"prova":pid,"id":idb,"n":n,"idioma":idi,"banco":gb,"oficial":go,"area":q.get("area_prova"),"auto_ok":auto,"ev":ev,
                        "statement":q["statement"],"alternativas":q["alternativas"],"tinha_comentario":bool(q.get("analise_correta_texto")),"tem_img":bool(q.get("imagens"))})
json.dump(out,open(R+"/_banco/fabrica/bernoulli/corrigidos.json","w"),ensure_ascii=False)
import collections
print(len(out),collections.Counter(x["auto_ok"] for x in out),collections.Counter((x["ano"],x["auto_ok"]) for x in out))

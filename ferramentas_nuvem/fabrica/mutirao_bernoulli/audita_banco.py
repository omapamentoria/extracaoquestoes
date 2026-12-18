#!/usr/bin/env python3
# Compara o gabarito de cada questao Bernoulli ja publicada no banco com a folha oficial da PASTA do simulado.
import sys,json,glob,re,collections
R="/home/user/extracaoquestoes"; BANCO="/home/user/banco-de-questoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import folhas as F
res=[]; sem=collections.Counter()
import subprocess,os
_fs=subprocess.run(["git","-C",BANCO,"ls-tree","-r","--name-only","origin/claude/busy-tesla-cibdm3","final/partes/"],capture_output=True,text=True).stdout.split()
for f in sorted(_fs):   # sempre o banco publicado (HEAD do ramo base), nunca o que esta sendo editado
    for q in json.loads(subprocess.run(["git","-C",BANCO,"show","origin/claude/busy-tesla-cibdm3:"+f],capture_output=True,text=True).stdout):
        if q.get("tipo_prova")!="simulado" or q.get("instituicao")!="Bernoulli": continue
        m=re.match(r"(P\d+)-Q(\d+)",q.get("origem_texto") or "")
        if not m: sem["sem origem"]+=1; continue
        pid,n=m.group(1),int(m.group(2))
        if pid not in CAT: sem["pid fora do catalogo"]+=1; continue
        ach=F.acha(pid,n,q.get("idioma"))
        letras={a[2] for a in ach}; rs=sorted({a[1] for a in F.acha_res(pid,n,q.get("idioma"))})
        res.append(dict(id=q["id"],pid=pid,n=n,ano=q.get("ano"),idioma=q.get("idioma"),banco=q.get("gabarito"),oficial=sorted(letras),res=rs,fontes=sorted({a[0] for a in ach}),
            comentado=bool(q.get("analise_correta_texto")),parte=f.split("_")[-1][:-5]))
json.dump(res,open(R+"/_banco/fabrica/bernoulli/audita_banco.json","w"),ensure_ascii=False)
c=collections.Counter(); por_ano=collections.defaultdict(collections.Counter)
for r in res:
    if not r["oficial"]: k="sem folha"
    elif len(r["oficial"])>1: k="folhas divergem"
    else:
        L=r["oficial"][0]
        if r["banco"]==L: k="igual"+(" (res ok)" if L in r["res"] else " (so folha)" if not r["res"] else " (RES DIVERGE)")
        elif r["res"] and L in r["res"]: k="BANCO ERRADO - folha e resolucao concordam"
        elif r["res"]: k="DUVIDA - folha x resolucao divergem"+(" (banco=res)" if r["banco"] in r["res"] else "")
        else: k="BANCO DIFERENTE - so folha"
    r["cat"]=k; c[k]+=1; por_ano[r["ano"]][k]+=1
json.dump(res,open(R+"/_banco/fabrica/bernoulli/audita_banco.json","w"),ensure_ascii=False)
print(len(res),sem)
for k,v in c.most_common(): print(f"{v:6d} {k}")
for a in sorted(por_ano): print(a,sum(por_ano[a].values()),{k:v for k,v in por_ano[a].items() if not k.startswith("igual")})

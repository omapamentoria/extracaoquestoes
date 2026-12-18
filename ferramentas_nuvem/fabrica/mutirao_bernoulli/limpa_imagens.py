#!/usr/bin/env python3
# Tira do ramo as imagens novas que nenhuma questao do ramo usa (sobras de rodadas anteriores). Uso: limpa_imagens.py <ramo>
import subprocess,sys,json,glob,os
B="/home/user/banco-de-questoes"; ramo=sys.argv[1]; BASE="origin/claude/busy-tesla-cibdm3"
sh=lambda *a:subprocess.run(["git","-C",B,*a],capture_output=True,text=True).stdout
sh("checkout","-q","-f",ramo)
novas=[f for f in sh("diff","--name-only","--diff-filter=A",BASE,ramo).split() if f.startswith("imagens/")]
usadas=set()
for f in glob.glob(B+"/final/partes/banco_parte_*.json"):
    for q in json.load(open(f)):
        for im in q.get("imagens") or []: usadas.add(im)
orf=[f for f in novas if os.path.basename(f) not in usadas]
print(ramo,"imagens novas",len(novas),"orfas",len(orf))
for f in orf: os.remove(B+"/"+f)
if orf:
    sh("add","--sparse","-A","imagens")
    subprocess.run(["git","-C",B,"-c","user.name=Claude","-c","user.email=noreply@anthropic.com","commit","-q","--amend","--no-edit"])

#!/usr/bin/env python3
# Mostra pendentes do lote fps: monta 1 imagem com os recortes (empilhados, rotulados) e imprime motivo + texto extraido.
# Uso: ver.py <saida.png> <origem> [<origem> ...]   (origem = P13623-Q016 etc., sem o "P")
import sys,json,re
from PIL import Image,ImageDraw
R="/home/user/extracaoquestoes"; D=R+"/_banco/pendentes/fps/"
out=sys.argv[1]; imgs=[]
for o in sys.argv[2:]:
    o=o if o.startswith("P") else "P"+o
    d=json.load(open(D+o+".json"))
    print("="*8,o,"gab",d["gabarito"],"|",[(m["tipo"],m["texto"][:90]) for m in d["motivos"]][:3])
    print("ENUN:",d["statement"][:700].replace("\n"," ¶ "))
    for a in d["alternativas"]: print("  ",a["letra"],")",a["texto"][:160].replace("\n"," ¶ "))
    if d.get("apos_alternativas"): print("  APOS:",d["apos_alternativas"][:200].replace("\n"," "))
    print("  imagens:",d["imagens"])
    if d.get("recorte"):
        im=Image.open(D+d["recorte"]).convert("RGB")
        if im.width>760: im=im.resize((760,int(im.height*760/im.width)))
        lab=Image.new("RGB",(im.width,16),"yellow"); ImageDraw.Draw(lab).text((4,2),o,fill="black"); imgs.append(lab); imgs.append(im)
if imgs:
    W=max(i.width for i in imgs); H=sum(i.height for i in imgs)+6*len(imgs)
    M=Image.new("RGB",(W,H),"white"); y=0
    for i in imgs: M.paste(i,(0,y)); y+=i.height+6
    M.save(out)

#!/usr/bin/env python3
# pos.py <PID> <pagina>: posicao dos rotulos (A)..(E)/A)..., imagens e extremos de desenhos na pagina (pontos PDF)
import sys,re,pdfplumber
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
pid,pg=sys.argv[1],int(sys.argv[2]); import os
R="/home/user/extracaoquestoes/"; pdf=R+CAT[pid]["caminho"]
if os.path.exists(R+f"_norm/{pid}.pdf"): pdf=R+f"_norm/{pid}.pdf"
p=pdfplumber.open(pdf).pages[pg-1]; print("pagina",round(p.width),round(p.height))
for w in p.extract_words():
    if re.fullmatch(r"\(?[A-E]\)",w["text"]): print("alt",w["text"],round(w["x0"]),round(w["top"]),round(w["x1"]),round(w["bottom"]))
    if re.fullmatch(r"\d{2}",w["text"]) and w["top"]<60 or (re.fullmatch(r"\d{2}",w["text"]) and w["x0"]<45): print("num",w["text"],round(w["x0"]),round(w["top"]))
for i,im in enumerate(p.images): print("img",i,[round(im[k]) for k in("x0","top","x1","bottom")])
print("rects",len(p.rects),"curves",len(p.curves),"lines",len(p.lines))

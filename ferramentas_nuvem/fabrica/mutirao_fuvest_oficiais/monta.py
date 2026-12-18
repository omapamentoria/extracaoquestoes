#!/usr/bin/env python3
# monta.py saida.png img1 img2 ... : junta imagens lado a lado (reduzidas a altura 300) para ver varias de uma vez
import sys
from PIL import Image
ims=[Image.open(p).convert("RGB") for p in sys.argv[2:]]
h=300; ims=[i.resize((max(1,int(i.width*h/i.height)),h)) if i.height>h else i for i in ims]
W=sum(i.width for i in ims)+10*len(ims); H=max(i.height for i in ims)
c=Image.new("RGB",(W,H),"white"); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+10
c.save(sys.argv[1])

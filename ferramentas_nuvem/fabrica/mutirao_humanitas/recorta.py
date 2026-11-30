#!/usr/bin/env python3
# Recorta uma regiao de uma pagina do PDF (fracoes 0-1 da pagina) em 150 dpi.  Uso: recorta.py PID pagina x0 y0 x1 y1 saida.png
# Sem fracoes (so PID pagina): grava a pagina inteira em 70 dpi em /tmp/h/PID_pagina.png para olhar.
import sys,subprocess,os
from PIL import Image
pid,pg=sys.argv[1],int(sys.argv[2]); pdf=f"/tmp/h/{pid}.pdf"
if len(sys.argv)<4:
    subprocess.run(["pdftoppm","-r","70","-f",str(pg),"-l",str(pg),"-png","-singlefile",pdf,f"/tmp/h/{pid}_{pg}"]); print(f"/tmp/h/{pid}_{pg}.png"); sys.exit()
x0,y0,x1,y1=map(float,sys.argv[3:7]); out=sys.argv[7]
subprocess.run(["pdftoppm","-r","150","-f",str(pg),"-l",str(pg),"-png","-singlefile",pdf,"/tmp/h/_tmp"])
im=Image.open("/tmp/h/_tmp.png"); w,h=im.size; im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))).save(out); print(out,im.size)

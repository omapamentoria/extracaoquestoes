#!/usr/bin/env python3
# Ajudante do mutirão SSA: ver uma página do PDF e recortar figuras.
#   recorta.py ver  <PID> <pagina> [dpi=100]            -> grava /tmp/pag_<PID>_<pagina>.png (abra com Read; coordenadas em pixels dessa imagem)
#   recorta.py corta <PID> <pagina> x0 y0 x1 y1 <nome> [dpi=100] -> grava _banco/questoes/SSA/<ano>/<PID>/img/<nome>.png (mesmo dpi do "ver", saída a 200 dpi) e imprime o caminho relativo ao repositório
import sys,os,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
def pdf(pid):
    for a in (f"{R}/_ocr/{pid}.pdf",f"{R}/_norm/{pid}.pdf"):
        if os.path.exists(a): return a
    return R+"/"+CAT[pid]["caminho"]
a=sys.argv[1:]
if a[0]=="ver":
    pid,pg=a[1],a[2]; dpi=a[3] if len(a)>3 else "100"; base=f"/tmp/pag_{pid}_{pg}"
    subprocess.run(["pdftoppm","-r",dpi,"-f",pg,"-l",pg,"-png","-singlefile",pdf(pid),base],check=True); print(base+".png")
else:
    pid,pg,x0,y0,x1,y1,nome=a[1:8]; dpi=int(a[8]) if len(a)>8 else 100; k=200/dpi
    c=CAT[pid]; D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"; os.makedirs(D+"/img",exist_ok=True); out=f"{D}/img/{nome}"
    subprocess.run(["pdftoppm","-r","200","-f",pg,"-l",pg,"-x",str(int(int(x0)*k)),"-y",str(int(int(y0)*k)),"-W",str(int((int(x1)-int(x0))*k)),"-H",str(int((int(y1)-int(y0))*k)),"-png","-singlefile",pdf(pid),out],check=True)
    print(os.path.relpath(out+".png",R))

#!/usr/bin/env python3
# recorta.py <PID> <pagina> [x0 y0 x1 y1 saida.png] -> sem coordenadas lista imagens/linhas da pagina; com coordenadas (pontos PDF) recorta a 200 dpi
import sys,os,subprocess,pdfplumber
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
R="/home/user/extracaoquestoes/"
pid,pg=sys.argv[1],int(sys.argv[2])
pdf=R+CAT[pid]["caminho"]
if os.path.exists(R+f"_norm/{pid}.pdf"): pdf=R+f"_norm/{pid}.pdf"
if len(sys.argv)<7:
    p=pdfplumber.open(pdf).pages[pg-1]; print("pagina",p.width,p.height)
    for i,im in enumerate(p.images): print("img",i,[round(im[k]) for k in("x0","top","x1","bottom")])
    for r in p.rects[:0]: pass
    for l in p.extract_text_lines(): print("lin",round(l["x0"]),round(l["top"]),round(l["x1"]),round(l["bottom"]),l["text"][:60])
else:
    from PIL import Image
    x0,y0,x1,y1=map(float,sys.argv[3:7]); out=sys.argv[7]; d=200/72
    tmp=f"/tmp/claude-0/s/757469886465/scratchpad/_pg_{pid}_{pg}"
    subprocess.run(["pdftoppm","-r","200","-f",str(pg),"-l",str(pg),"-png","-singlefile",pdf,tmp],check=True)
    Image.open(tmp+".png").convert("RGB").crop((int(x0*d),int(y0*d),int(x1*d),int(y1*d))).save(out); print("ok",out)

#!/usr/bin/env python3
# PUC-RJ 2024 grupo 1 só existe no PDF "com gabarito" (alternativa certa com destaque amarelo em imagem). Gera _norm/<PID>.pdf sem as
# imagens de destaque (as que são quase só amarelas), para o extrator ler como a prova sem marcas. O gabarito vem da leitura do destaque
# (gab_pucrj.py) no PDF original.
import sys,warnings,os; warnings.filterwarnings("ignore")
import fitz,numpy as np
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from catalogo import CAT
R="/home/user/extracaoquestoes"
def amarelo(pix):
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3].astype(int)
    return ((a[:,:,0]>225)&(a[:,:,1]>225)&(a[:,:,0]-a[:,:,2]>40)).mean()
def limpa(pid):
    d=fitz.open(R+"/"+CAT[pid]["caminho"]); n=0
    for pg in d:
        for im in pg.get_image_info(xrefs=True):
            x=im["xref"]
            if not x: continue
            try: pix=fitz.Pixmap(d,x)
            except Exception: continue
            try:
                if pix.colorspace is None or pix.colorspace.n!=3 or pix.alpha: pix=fitz.Pixmap(fitz.csRGB,pix)
            except Exception: continue
            if amarelo(pix)>0.4: pg.delete_image(x); n+=1
    os.makedirs(R+"/_norm",exist_ok=True); d.save(R+f"/_norm/{pid}.pdf"); print(pid,"imagens de destaque removidas:",n)
if __name__=="__main__":
    for p in sys.argv[1:]: limpa(p)

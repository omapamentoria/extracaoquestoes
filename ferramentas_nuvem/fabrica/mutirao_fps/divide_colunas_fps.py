#!/usr/bin/env python3
# FPS: paginas em DUAS colunas (so algumas paginas de cada caderno) viram duas paginas (esquerda, direita) em _norm/<PID>.pdf;
# paginas de uma coluna ficam como estao. Decide por pagina: nenhuma palavra do corpo cruza o meio da pagina (faixa central) e as duas metades tem texto.
# Uso: divide_colunas_fps.py <PID>   (imprime as paginas divididas)
import sys,os,copy
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject,NameObject
import pdfplumber
from catalogo import CAT,R
def duas_colunas(pg):
    W,H=float(pg.width),float(pg.height); m=W/2
    ws=[w for w in pg.extract_words() if 60<w["top"]<H-50]     # sem cabecalho/rodape
    if len(ws)<60: return False
    L=[w for w in ws if w["x1"]<=m+2]; Rr=[w for w in ws if w["x0"]>=m-2]
    cruz=[w for w in ws if w["x0"]<m-6 and w["x1"]>m+6]
    # linhas longas (>45% da largura) que cruzam o meio: banner de area ou titulo; tolera ate 6% das palavras
    return len(L)>=0.25*len(ws) and len(Rr)>=0.25*len(ws) and len(cruz)<=0.06*len(ws)
def corta(pg,x0,x1,y0,y1):
    pg.add_transformation(Transformation().translate(-x0,-y0))
    box=RectangleObject([0,0,x1-x0,y1-y0])
    for k in ("/MediaBox","/CropBox","/BleedBox","/TrimBox","/ArtBox"): pg[NameObject(k)]=box
    return pg
NAO_DIVIDE={"P13643":set(range(1,40)),"P13645":set(range(1,40)),"P13665":set(range(1,30)),"P13667":set(range(1,30)),"P13663":{3,4,12,14},"P13661":{5,7,10,11,12,18,19,20}}   # paginas de UMA coluna que a regra automatica dividiu por engano (conferido a olho)
FORCA_DIVIDE={"P13661":{14}}
def main(pid):
    f=R+"/"+CAT[pid]["caminho"]; pl=pdfplumber.open(f); dv=[i+1 for i,p in enumerate(pl.pages) if i>0 and (duas_colunas(p) or (i+1) in FORCA_DIVIDE.get(pid,())) and (i+1) not in NAO_DIVIDE.get(pid,())]
    if not dv:
        if os.path.exists(R+"/_norm/%s.pdf"%pid): os.remove(R+"/_norm/%s.pdf"%pid)
        print(pid,"nenhuma pagina de 2 colunas"); return
    w=PdfWriter()
    for i in range(len(pl.pages)):
        r=PdfReader(f); pg=r.pages[i]; x0,y0,x1,y1=[float(v) for v in pg.mediabox]
        if (i+1) not in dv: w.add_page(pg); continue
        m=(x0+x1)/2
        for a,b in ((x0,m),(m,x1)): w.add_page(corta(PdfReader(f).pages[i],a,b,y0,y1))
    os.makedirs(R+"/_norm",exist_ok=True); w.write(R+"/_norm/%s.pdf"%pid); print(pid,"paginas divididas:",dv)
if __name__=="__main__":
    for p in sys.argv[1:]: main(p)

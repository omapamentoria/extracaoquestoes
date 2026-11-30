#!/usr/bin/env python3
# Divide cada pagina de 2 colunas em duas paginas (esquerda, direita) -> _norm/<PID>.pdf, lido pelo 06_extrair.py no lugar do
# original. Usado no SIS 2027 da UEA, em que o cabecalho "Questao NN" da coluna da direita fica na mesma altura do texto da
# coluna da esquerda e o extrator nao o enxergava. A 1a pagina (capa) e mantida inteira.
# Uso: divide_colunas.py <PID>
import sys,os,copy
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","enem"))
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject,NameObject
from catalogo import CAT,R
pid=sys.argv[1]; r=PdfReader(R+"/"+CAT[pid]["caminho"]); w=PdfWriter()
def corta(pg,x0,x1,y0,y1):
    pg.add_transformation(Transformation().translate(-x0,-y0))
    box=RectangleObject([0,0,x1-x0,y1-y0])
    for k in ("/MediaBox","/CropBox","/BleedBox","/TrimBox","/ArtBox"): pg[NameObject(k)]=box
    return pg
for i,pg in enumerate(r.pages):
    x0,y0,x1,y1=[float(v) for v in pg.mediabox]
    if i==0: w.add_page(corta(pg,x0,x1,y0,y1)); continue
    m=(x0+x1)/2
    for (a,b) in ((x0,m),(m,x1)):
        w.add_page(corta(copy.deepcopy(pg) if False else PdfReader(R+"/"+CAT[pid]["caminho"]).pages[i],a,b,y0,y1))
os.makedirs(R+"/_norm",exist_ok=True); w.write(R+"/_norm/%s.pdf"%pid); print("ok",pid,len(w.pages),"paginas")

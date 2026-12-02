#!/usr/bin/env python3
# USCS 2021.2: o PDF P7334 junta Prova I (págs. 1-16, discursiva, fora), Prova II (págs. 17-32, objetiva, 2 colunas) e o
# gabarito (pág. 33). Cria _norm/P7334.pdf (só a Prova II, colunas separadas) e o PDF do gabarito (entrada P7334G no catálogo).
import sys,os,json
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject,NameObject
R="/home/user/extracaoquestoes"
CATF=R+"/_banco/catalogo_drive2/drive2_uscs.json"
cat=json.load(open(CATF)); c=[x for x in cat if x["id"]=="P7334"][0]; src=R+"/"+c["caminho"]
def corta(pg,x0,x1,y0,y1):
    pg.add_transformation(Transformation().translate(-x0,-y0)); box=RectangleObject([0,0,x1-x0,y1-y0])
    for k in ("/MediaBox","/CropBox","/BleedBox","/TrimBox","/ArtBox"): pg[NameObject(k)]=box
    return pg
w=PdfWriter()
for i in range(16,32):   # págs. 17-32
    pg=PdfReader(src).pages[i]; x0,y0,x1,y1=[float(v) for v in pg.mediabox]; m=(x0+x1)/2
    if i==16: w.add_page(corta(pg,x0,x1,y0,y1)); continue   # capa inteira
    for a,b in ((x0,m),(m,x1)): w.add_page(corta(PdfReader(src).pages[i],a,b,y0,y1))
os.makedirs(R+"/_norm",exist_ok=True); w.write(R+"/_norm/P7334.pdf"); print("prova",len(w.pages),"págs")
g=PdfWriter(); g.add_page(PdfReader(src).pages[32])
gp=os.path.dirname(src)+"/USCS 2021-2 gabarito (pag 33 do arquivo das provas 1 e 2).pdf"; g.write(gp)
if not any(x["id"]=="P7334G" for x in cat):
    n=dict(c); n.update(id="P7334G",papel="gabarito",cor_triagem=None,paginas=1,arquivo=os.path.basename(gp),caminho=os.path.relpath(gp,R),gabarito_ids="",drive_id="",questoes_faixa="1-40",triagem_motivos=[],md5="")
    n.pop("duplicata_de",None); cat.append(n)
for x in cat:
    if x["id"]=="P7334": x["gabarito_ids"]="P7334G"
json.dump(cat,open(CATF,"w"),ensure_ascii=False,indent=1); print("ok")

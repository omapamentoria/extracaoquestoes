#!/usr/bin/env python3
# UFPEL/PAVE: pagina de 2 colunas vira duas paginas (esq, dir); pagina de coluna unica (ou so figura) fica inteira; a capa (pag. 1, instrucoes) sai.
# Decide por pagina: numa pagina de 2 colunas quase nenhuma linha tem palavra que atravessa o meio. Uso: divide_auto.py <PID>
import sys,os,collections
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject,NameObject
import pdfplumber
from catalogo import CAT,R
pid=sys.argv[1]; pdf=R+"/"+CAT[pid]["caminho"]; r=PdfReader(pdf); w=PdfWriter(); info=[]
def corta(pg,x0,x1,y0,y1):
    pg.add_transformation(Transformation().translate(-x0,-y0)); box=RectangleObject([0,0,x1-x0,y1-y0])
    for k in ("/MediaBox","/CropBox","/BleedBox","/TrimBox","/ArtBox"): pg[NameObject(k)]=box
    return pg
def duas_colunas(pg):
    ws=[x for x in pg.extract_words() if 30<x["top"]<pg.height-40]; m=pg.width/2; L=collections.defaultdict(list)
    for x in ws: L[round(x["top"]/3)].append(x)
    ls=[v for v in L.values() if len(v)>=3]
    if len(ls)<8: return False
    cr=sum(any(x["x0"]<m-2 and x["x1"]>m+2 for x in v) for v in ls)/len(ls)
    return cr<0.25
import re
with pdfplumber.open(pdf) as pp:
    lingua=None   # 1a pagina do bloco de lingua estrangeira (titulo/instrucao em largura total): dali em diante a pagina fica inteira (o extrator trata as regioes)
    for i,pg in enumerate(pp.pages):
        if i==0: continue
        if lingua is None and re.search(r"(?is)(responder?|responda)\W.{0,60}quest.{0,40}\bde\s+(espanhol|franc[eê]s|ingl[eê]s)",(pg.extract_text() or "")): lingua=i
        d=duas_colunas(pg) and lingua is None; info.append("2" if d else "1")
        base=r.pages[i]; x0,y0,x1,y1=[float(v) for v in base.mediabox]; m=(x0+x1)/2
        if d:
            for (a,b) in ((x0,m),(m,x1)): w.add_page(corta(PdfReader(pdf).pages[i],a,b,y0,y1))
        else: w.add_page(corta(PdfReader(pdf).pages[i],x0,x1,y0,y1))
os.makedirs(R+"/_norm",exist_ok=True); w.write(R+"/_norm/%s.pdf"%pid); print("ok",pid,len(w.pages),"paginas","".join(info))

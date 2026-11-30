#!/usr/bin/env python3
# Famema 2022 (P7771): o caderno junta Prova I (discursiva), II (objetiva, 2 colunas) e III (redacao). Pega so as paginas 12-21
# (Prova II) e divide cada uma em duas (esquerda, direita) -> _norm/P7771.pdf, lido pelo 06_extrair.py no lugar do original.
# O texto da outra coluna e apagado de cada metade (senao os cabecalhos "22" e "23", na mesma altura, viram uma linha so).
# Soma 100 pt (margem em branco no topo). A pag. 16 do PDF (questao 24, tabela na largura toda) fica inteira.
import sys,warnings; warnings.filterwarnings("ignore")
import fitz
F=sys.argv[1] if len(sys.argv)>1 else "/tmp/claude-0/scr/P7771.pdf"; OUT="/home/user/extracaoquestoes/_norm/P7771.pdf"
src=fitz.open(F); out=fitz.open(); cortes=[]
for i in range(11,21):
    pg=src[i]; W,H=pg.rect.width,pg.rect.height
    lados=[None] if i==15 else [(0,W/2),(W/2,W)]
    for lado in lados:
        o=fitz.open(); o.insert_pdf(src,from_page=i,to_page=i); p=o[0]
        if lado:
            a,b=lado
            for r in ((0,0,a,H),(b,0,W,H)):
                if r[2]>r[0]: p.add_redact_annot(fitz.Rect(*r))
            p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)
        out.insert_pdf(o); cortes.append(lado)
out.save(OUT+".tmp.pdf")
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject,NameObject
w=PdfWriter(); r=PdfReader(OUT+".tmp.pdf")
for pg,lado in zip(r.pages,cortes):
    a,b=lado if lado else (0,W)      # +100 pt em cima: o extrator ignora o que fica nos 13% do topo (cabecalho de pagina) e o numero 22..25 fica ali
    if True:
        pg.add_transformation(Transformation().translate(-a,0)); box=RectangleObject([0,0,b-a,H+100])
        for k in ("/MediaBox","/CropBox","/BleedBox","/TrimBox","/ArtBox"): pg[NameObject(k)]=box
    w.add_page(pg)
w.write(OUT); print("ok",len(w.pages))

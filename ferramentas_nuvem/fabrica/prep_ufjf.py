# UFJF/PISM: as letras das alternativas sao BOLINHAS-IMAGEM (A..E) sem texto. Troca cada bolinha (imagem pequena na margem
# esquerda) pela letra "(A)".."(E)" em texto real e grava _norm/<PID>.pdf, que o extrator le no lugar do original.
# Letras vem da ordem de leitura (5 alternativas por questao, A..E). Uso: prep_ufjf.py PID...
import sys,os,fitz,json
R="/home/user/extracaoquestoes"
sys.path.insert(0,R+"/ferramentas_nuvem/enem")
from catalogo import CAT
for pid in sys.argv[1:]:
    src=R+"/"+CAT[pid]["caminho"]; d=fitz.open(src); k=0; res=[]
    for pg in d:
        bs=[]
        for im in pg.get_image_info():
            x0,y0,x1,y1=im["bbox"]
            if x1-x0<=24 and y1-y0<=24 and x0<70 and y0>50: bs.append(fitz.Rect(im["bbox"]))
        bs.sort(key=lambda r:(round(r.y0),r.x0))
        for r in bs:
            L="ABCDE"[k%5]; k+=1; res.append((pg.number,L))
            pg.add_redact_annot(r,fill=(1,1,1))
        if bs:
            pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE)
            for r,(n,L) in zip(bs,res[-len(bs):]): pg.insert_text((r.x0,r.y1-3),f"({L})",fontsize=10,fontname="helv")
    out=R+"/_norm/"+pid+".pdf"; os.makedirs(R+"/_norm",exist_ok=True); d.save(out,garbage=3,deflate=True)
    print(pid,"bolinhas:",k,"resto",k%5)

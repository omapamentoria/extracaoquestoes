#!/usr/bin/env python3
# imagens do PDF (objetos de imagem das paginas) que NAO foram extraidas em nenhuma questao/texto-base da prova (e nao sao a logo do cabecalho)
import json,sys,glob
import pdfplumber
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
R="/home/user/extracaoquestoes"
def ext(pid):
    d=f"{R}/_banco/questoes/FPS/{CAT[pid]['ano']}/{pid}/"; out=[]
    for f in ("questoes.json","textos_base.json","_orig/questoes.json","_orig/textos_base.json"):
        try:
            for x in json.load(open(d+f)):
                for i in x.get("imagens",[]):
                    if i.get("bbox"): out.append((i["pagina"],i["bbox"]))
        except Exception: pass
    return out
def perdidas(pid):
    c=CAT[pid]; E=ext(pid); P=pdfplumber.open(R+"/"+c["caminho"]); res=[]
    for n,p in enumerate(P.pages,1):
        for im in p.images:
            b=[im["x0"],im["top"],im["x1"],im["bottom"]]; w=b[2]-b[0]; h=b[3]-b[1]
            if w<25 or h<25: continue
            if b[1]<80 and b[0]>420 and w<120 and h<120: continue   # logo
            if w>float(p.width)*0.9 and h<60: continue              # faixa
            if any(pg==n and abs(e[0]-b[0])<25 and abs(e[1]-b[1])<25 and abs(e[2]-b[2])<25 for pg,e in E): continue
            res.append((n,[round(v) for v in b]))
    return res
if __name__=="__main__":
    for pid in sys.argv[1:] or [k for k,c in CAT.items() if c.get("grupo")=="FPS" and c["papel"]=="prova"]:
        r=perdidas(pid); print(pid,CAT[pid]["prova_completa_nome"][4:],len(r),r[:12])

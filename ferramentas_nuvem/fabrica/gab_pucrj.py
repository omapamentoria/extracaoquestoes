#!/usr/bin/env python3
# PUC-RJ 2023/2024: o PDF "com gabarito" do próprio vestibular tem a alternativa certa DESTACADA EM AMARELO (vetor ou raster;
# por isso a leitura é pelo PIXEL amarelo da página renderizada, na etiqueta "(X)" da alternativa). Lê, por questão, a letra
# destacada. Devolve {numero: [letras]}. Independente do extrator. O número da questão (fonte 11, margem da coluna) é ligado ao
# destaque pela coluna: cabeçalho mais próximo ACIMA na mesma coluna; sem cabeçalho acima, o último da coluna/página anterior.
# 2021/2022 (bolinha "o"/"x") usam mutirao_pucrj/00_normaliza.py + gabaritos/<PID>.json.
import re,sys,pdfplumber,warnings
warnings.filterwarnings('ignore')
import fitz,numpy as np
ETQ=re.compile(r"\(+([A-E])\1?\)+")
def le(caminho):
    cab=[]; gs=[]; pdf=pdfplumber.open(caminho); doc=fitz.open(caminho)
    primeira=next((i for i,pg in enumerate(pdf.pages) if any(re.fullmatch(r"\(+A+\)+",w["text"]) for w in pg.extract_words())),0)
    for pi,pg in enumerate(pdf.pages):
        if pi<primeira: continue
        W=pg.width; ws=pg.extract_words(extra_attrs=["size"])
        col=lambda x: 0 if x<W*0.5-5 else 1
        for w in ws:
            if re.fullmatch(r"\d{1,2}",w["text"]) and 10.4<=w["size"]<=12.6 and (w["x0"]<45 or 300<=w["x0"]<335): cab.append((pi,col(w["x0"]),w["top"],int(w["text"])))
        pm=doc[pi].get_pixmap(dpi=100); im=np.frombuffer(pm.samples,dtype=np.uint8).reshape(pm.height,pm.width,pm.n)[:,:,:3].astype(int)
        amar=(im[:,:,0]>225)&(im[:,:,1]>225)&(im[:,:,0]-im[:,:,2]>40); k=100/72
        for w in ws:
            m=ETQ.fullmatch(w["text"])
            if not m: continue
            x0,x1,y0,y1=int(w["x0"]*k),int(w["x1"]*k)+1,int(w["top"]*k),int(w["bottom"]*k)+1
            reg=amar[y0:y1,x0:x1]
            if reg.size and reg.mean()>0.30: gs.append((pi,col(w["x0"]),w["top"],m.group(1)))
    seq={}; ev=sorted([(a,b,c_,'n',d) for a,b,c_,d in cab]+[(a,b,c_,'g',d) for a,b,c_,d in gs],key=lambda e:(e[0],e[1],e[2])); atual=None; prox=1
    for e in ev:
        if e[3]=='n':
            if e[4]==prox: atual=e[4]; prox+=1
        elif atual is not None: seq.setdefault(atual,[]).append(e[4])
    out={}
    for pi,c,top,letra in gs:
        h=[x for x in cab if x[0]==pi and x[1]==c and x[2]<top]
        if not h: h=[x for x in cab if x[0]==pi and x[1]<c]            # continua da coluna da esquerda
        if not h: h=[x for x in cab if x[0]==pi-1]                      # continua da página anterior
        if not h: continue
        n=max(h,key=lambda x:(x[1],x[2]) if h and x_same(h,x) else (x[1],x[2]))[3] if False else sorted(h,key=lambda x:(x[1],x[2]))[-1][3]
        out.setdefault(n,[]).append(letra)
    return out,seq
def x_same(h,x): return True
def final_antigo(caminho,esperadas):
    # aceita só o que as duas leituras (por coluna e sequencial) dão igual, com UMA letra; o resto volta como duvidoso
    a,b=le(caminho); ok={}; duv={}
    for n in esperadas:
        ga,gb=a.get(n),b.get(n)
        if ga and gb and len(set(ga))==1 and len(set(gb))==1 and ga[0]==gb[0]: ok[n]=ga[0]
        else: duv[n]=(ga,gb)
    return ok,duv
if __name__=="__main__":
    ok,duv=final(sys.argv[1],range(1,int(sys.argv[2])+1)); print(len(ok),ok); print("duvidosas:",duv)

def final(caminho,esperadas):
    """{n: letra} aceitando a leitura por coluna quando tem UMA letra e a leitura sequencial não a contradiz (a sequencial pode
    falhar em página de 2 colunas com ordem em zigue-zague); duvidosas voltam em duv (para olhar o recorte)."""
    a,b=le(caminho); ok={}; duv={}
    for n in esperadas:
        ga,gb=a.get(n),b.get(n)
        if ga and len(set(ga))==1 and (not gb or ga[0] in gb): ok[n]=ga[0]
        else: duv[n]=(ga,gb)
    return ok,duv

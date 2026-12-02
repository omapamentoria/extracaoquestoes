#!/usr/bin/env python3
# PUC-PR: prepara _norm/<PID>.pdf (para o extrator) e _norm_gab/<PID>.pdf (para gab_pucpr, com o destaque do gabarito).
#  - tira a capa de instrucoes (os itens "1." a "10." viram "questoes") e paginas finais de formulas/rascunho
#  - letra da alternativa ausente como texto: (a) imagem pequena (2018-2020, 2022 Med. inverno) ou (b) glifo "X" em negrito
#    (provas 2021-2022 "Vestibular 4.0": a alternativa CERTA vem sem X, so com o destaque ciano). Cada marcador vira
#    "A)".."E)" (sequencia A-E, na ordem de leitura; o destaque ciano conta como marcador da alternativa sem X)
#  - no _norm o destaque ciano/amarelo vira branco (o extrator o leria como "trecho desenhado")
# Uso: prepara_pucpr.py PID...
import sys,re,os
import pymupdf as fitz
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../enem"); from catalogo import CAT,R
def capa(t): return bool(re.search(r"(?i)INFORMA..ES E INSTRU..ES|Para o preenchimento do CARTÃO|CARTÃO-RESPOSTA, observe",t))
def fim(t): return bool(re.search(r"(?im)^\s*(TABELA PERI.DICA|F.RMULAS|RASCUNHO|FOLHA DE RASCUNHO)\b",t)) and len(re.findall(r"(?m)^\s*\d{1,2}\.\s",t))==0
def destaques(p):
    out=[]
    for dr in p.get_drawings():
        c=dr.get("fill")
        if c and tuple(round(v,2) for v in c) in ((0,1,1),(1,1,0)) and dr["rect"].height<40 and dr["rect"].width>8: out.append(dr["rect"])
    return out
def marcadores(p,modo):
    """[(y, x, tipo, rect)] marcadores de alternativa da pagina"""
    m=[]; vistos=set()
    if modo in("img","todos"):
        for im in p.get_images(full=True):
            for r in p.get_image_rects(im[0]):
                k=tuple(round(v) for v in r)
                if r.width<22 and r.height<22 and r.x0<110 and k not in vistos: vistos.add(k); m.append((r.y1,r.x0,"img",r))
    if modo in("x","todos"):
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines",[]):
                sp=l["spans"]
                for i,s in enumerate(sp):
                    if s["text"].strip()=="X" and "Bold" in s["font"] and (i==0 and s["bbox"][0]<75 or i>0 and len(l["spans"])>=1):
                        m.append((s["origin"][1],s["bbox"][0],"x",fitz.Rect(s["bbox"])))
        # destaque sem marcador "X" (alternativa certa): marcador logo a esquerda do inicio do destaque
        for r in destaques(p):
            if not any(abs(y-(r.y1-2.5))<6 and abs(x-r.x0)<14 for y,x,t,rr in m): m.append((r.y1-2.5,r.x0,"dest",r))
    return sorted(m,key=lambda t:(round(t[0]/3),t[1]))
def prepara(pid,modo="auto",caminho=None,tag=""):
    d=fitz.open(caminho or R+"/"+CAT[pid]["caminho"]); ap=[]
    for i,p in enumerate(d): t=p.get_text(); ap.append((capa(t),fim(t)))
    n0=0
    while n0<len(ap) and ap[n0][0]: n0+=1
    k=len(ap)
    while k>n0 and ap[k-1][1]: k-=1
    d.select(list(range(n0,k)))
    if modo=="auto":
        nx=sum(1 for p in d for b in p.get_text("dict")["blocks"] for l in b.get("lines",[]) for s in l["spans"] if s["text"].strip()=="X" and "Bold" in s["font"])
        ni=sum(len(marcadores(p,"img")) for p in d)
        modo="x" if nx>=20 else ("img" if ni>=20 else "nenhum")
    cont=0; n=0
    if modo!="nenhum":
        for p in d:
            m=marcadores(p,modo)
            for y,x,t,r in m:
                if t in("img","x"): p.add_redact_annot(r+(-1,-1,1,1),fill=(1,1,1))
            if any(t in("img","x") for _,_,t,_ in m): p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE)
            qs=[(l["spans"][0]["origin"][1],0,"q",None) for b in p.get_text("dict")["blocks"] for l in b.get("lines",[]) if l["spans"] and re.fullmatch(r"\d{1,2}\.\s*",l["spans"][0]["text"]) and l["spans"][0]["bbox"][0]<60]
            for y,x,t,r in sorted(m+qs,key=lambda e:(round(e[0]/3),e[1])):
                if t=="q": cont=0; continue
                x0=min(x,r.x0)
                p.insert_text((x0-12 if t!="img" else x0,y),"ABCDE"[cont%5]+")",fontname="helv",fontsize=9); cont+=1; n+=1
    os.makedirs(R+"/_norm",exist_ok=True); os.makedirs(R+"/_norm_gab",exist_ok=True)
    d.save(R+"/_norm_gab/%s%s.pdf"%(pid,tag),garbage=3,deflate=True)
    if tag: return
    d=fitz.open(R+"/_norm_gab/%s.pdf"%pid); nh=0
    for p in d:
        for x in p.get_contents():
            s=d.xref_stream(x); t=s.replace(b"0 1 1 rg",b"1 1 1 rg").replace(b"1 1 0 rg",b"1 1 1 rg")
            if t!=s: nh+=s.count(b"0 1 1 rg")+s.count(b"1 1 0 rg"); d.update_stream(x,t)
    d.save(R+"/_norm/%s.pdf"%pid,garbage=3,deflate=True)
    print(pid,"paginas",len(ap),"->",k-n0,"modo",modo,"marcadores",n,"destaques branqueados",nh)
if __name__=="__main__":
    for pid in sys.argv[1:]: prepara(pid)

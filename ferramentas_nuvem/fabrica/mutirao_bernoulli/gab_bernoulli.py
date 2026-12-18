#!/usr/bin/env python3
# Le a folha de gabarito (bolinhas vetoriais) dos simulados Bernoulli. Devolve {(numero, idioma): letra}.
# Cada linha "NN -" tem 5 caixas 14x14 (contorno) e uma delas e preenchida de escuro. A pagina diz o idioma
# ("Língua estrangeira: Inglês"/"Espanhol") nas folhas do dia 1.
import sys,re,pymupdf

def _anulada_na_linha(ws,w,yc):
    t="".join(x[4] for x in sorted([x for x in ws if abs((x[1]+x[3])/2-yc)<6 and x[0]>w[2]-2 and x[0]<w[2]+110],key=lambda x:x[0]))
    return "ANULAD" in t.upper().replace("-","")
def pagina(pg):
    ws=pg.get_text("words"); dr=pg.get_drawings()
    quad=[x for x in dr if 12<x["rect"].width<16 and 12<x["rect"].height<16 and (x.get("fill") or x.get("color"))]
    cheias=[x["rect"] for x in quad if x.get("fill")]
    caixas=[x["rect"] for x in quad]
    nums=[(w,int(m.group(1))) for w in ws for m in [re.fullmatch(r"(\d{1,3})-?",w[4])] if m]
    out={}; grade={}
    for w,n in sorted(nums,key=lambda t:t[0][1]):
        yc=(w[1]+w[3])/2
        linha=[c for c in caixas if abs((c.y0+c.y1)/2-yc)<6 and c.x0>w[2]-2 and c.x0<w[2]+110]
        xs=[]
        for c in sorted(linha,key=lambda c:c.x0):
            if not xs or c.x0-xs[-1]>6: xs.append(c.x0)
        if len(xs)<5:
            if _anulada_na_linha(ws,w,yc) and n not in out: out[n]="anulada"; continue
            if len(xs)==4 and grade.get(round(w[2])): xs=grade[round(w[2])]   # caixa do contorno sumiu no PDF: usa a grade da mesma coluna
            else: continue
        xs=xs[:5]
        grade.setdefault(round(w[2]),xs)
        marc=[i for i,x0 in enumerate(xs) if any(abs(f.x0-x0)<3 and abs((f.y0+f.y1)/2-yc)<6 for f in cheias)]
        if n in out: continue
        out[n]="ABCDE"[marc[0]] if len(marc)==1 else ("?" if not marc else "??")
    return out
def le(pdf,paginas=6):
    d=pymupdf.open(pdf); res={}; info=[]
    for i,pg in enumerate(d):
        if i>=paginas: break
        t=pg.get_text()
        o=pagina(pg)
        if len(o)<40: continue
        if "spanhol" in t: idi="espanhol"
        elif "nglês" in t or "Inglês" in t: idi="inglês"
        else: idi=None
        info.append((i+1,idi,len(o),re.findall(r"VOLUME\s*\w+|PROVA\s+I+",t)[:2]))
        res[(i+1,idi)]=o
    return res,info
if __name__=="__main__":
    r,i=le(sys.argv[1]); print(i)
    for k,v in r.items(): print(k,"".join(v.get(n,"_") for n in sorted(v)))

# ---- leitura B (independente, por pixels): quadrados do desenho renderizado; escuro = marcado
def pagina_b(pg,dpi=150):
    import cv2,numpy as np
    s=dpi/72; pm=pg.get_pixmap(dpi=dpi,colorspace=pymupdf.csGRAY)
    im=np.frombuffer(pm.samples,dtype=np.uint8).reshape(pm.height,pm.width)
    bw=(im<140).astype(np.uint8)*255
    cnts,_=cv2.findContours(bw,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
    q=[]
    for c in cnts:
        x,y,w,h=cv2.boundingRect(c)
        if 0.8*14*s<w<1.2*14*s and 0.8*14*s<h<1.2*14*s and abs(w-h)<4:
            fr=bw[y+3:y+h-3,x+3:x+w-3].mean()/255
            q.append((x/s,y/s,w/s,h/s,fr))
    # remove duplicados (contorno externo e interno do mesmo quadrado)
    q.sort(); ded=[]
    for b in q:
        if not any(abs(b[0]-d[0])<2 and abs(b[1]-d[1])<2 for d in ded): ded.append(b)
    ws=pg.get_text("words"); out={}; gradeb={}
    for w in sorted(ws,key=lambda w:w[1]):
        m=re.fullmatch(r"(\d{1,3})-?",w[4])
        if not m: continue
        n=int(m.group(1)); yc=(w[1]+w[3])/2
        linha=sorted([b for b in ded if abs(b[1]+b[3]/2-yc)<6 and b[0]>w[2]-2 and b[0]<w[2]+110],key=lambda b:b[0])[:5]
        if len(linha)<5:
            if _anulada_na_linha(ws,w,yc) and n not in out: out[n]="anulada"; continue
            if len(linha)==4 and gradeb.get(round(w[2])):
                lb=gradeb[round(w[2])]; esc=[i for i,x0 in enumerate(lb) if any(abs(b[0]-x0)<3 and b[4]>0.6 for b in linha)]
                if n not in out: out[n]="ABCDE"[esc[0]] if len(esc)==1 else ("?" if not esc else "??")
            continue
        if n in out: continue
        gradeb.setdefault(round(w[2]),[b[0] for b in linha])
        esc=[i for i,b in enumerate(linha) if b[4]>0.6]
        out[n]="ABCDE"[esc[0]] if len(esc)==1 else ("?" if not esc else "??")
    return out
def le_b(pdf,paginas=6):
    d=pymupdf.open(pdf); res={}
    for i,pg in enumerate(d):
        if i>=paginas: break
        o=pagina_b(pg)
        if len(o)<40: continue
        t=pg.get_text()
        idi="espanhol" if "spanhol" in t else ("inglês" if "nglês" in t else None)
        res[(i+1,idi)]=o
    return res

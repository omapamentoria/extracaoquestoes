# PUC-PR: o gabarito oficial esta NA PROPRIA PROVA ("prova com gabarito" publicada pela PUC-PR): a alternativa correta vem
# destacada em ciano (retangulo preenchido 0,1,1; algumas provas 2024 usam amarelo 1,1,0). Sem destaque = sem gabarito.
# Leitura A (le): pdfplumber, retangulos ciano x palavra "A)"/"B)"... na mesma linha; numero = ultimo marcador "N." antes dela.
# Leitura B (le_b): independente, rasteriza a pagina (pdftoppm 100 dpi) e procura pixels ciano ao lado de cada "A)" achado
# por pdftotext -bbox. Devolve {(numero, None): letra}. Numero com 0 ou 2+ destaques = fica de fora (vira pendente/anulada a mao).
import re,subprocess,collections
COR=((0,1,1),(1,1,0))
def _marc(words):
    """numero da questao: palavra 'N.' no inicio da linha, mais a esquerda que o marcador de alternativa 'A)'"""
    return [w for w in words if re.fullmatch(r"\d{1,2}\.",w["text"])]
def le(pdf,pagina=None,cor=None):
    import pdfplumber
    out=collections.defaultdict(list); atual=None; idi=None
    with pdfplumber.open(pdf) as P:
        for pn,pg in enumerate(P.pages):
            ws=pg.extract_words(keep_blank_chars=False,use_text_flow=False)
            ret=[r for r in pg.rects if r.get("fill") and isinstance(r.get("non_stroking_color"),(list,tuple)) and tuple(round(v,2) for v in r["non_stroking_color"]) in COR and r["height"]<40 and r["width"]>8]
            ev=[]  # eventos na ordem de leitura (top): ("n",num) ou ("a",letra,top)
            for w in ws:
                if re.fullmatch(r"\d{1,2}\.",w["text"]) and w["x0"]<70: ev.append((w["top"],"n",int(w["text"][:-1])))
            for w in ws:
                if w["text"] in ("INGLÊS","ESPANHOL") and w["x0"]>150: ev.append((w["top"],"h",w["text"]))
            for r in ret:
                al=[w for w in ws if re.fullmatch(r"\(?[A-E]\)",w["text"]) and abs((w["top"]+w["bottom"])/2-(r["top"]+r["bottom"])/2)<7 and r["x0"]-45<=w["x0"]<=r["x0"]+3]
                al=al[-1:] if al else al
                if len(al)!=1: ev.append((r["top"],"x",len(al))); continue
                ev.append((r["top"],"a",al[0]["text"].strip("()")))
            for t,k,v in sorted(ev,key=lambda e:(round(e[0]),e[1] not in "hn")):
                if k=="h": idi=v.lower(); atual=-1
                elif k=="n":
                    if atual==-1 or atual is None and v==1 or atual is not None and atual<v<=atual+2: atual=v
                elif k=="a" and atual is not None and atual>=0: out[(atual,idi)].append(v)
    return {k:l[0] for k,l in out.items() if len(set(l))==1}
def _bbox(pdf):
    t=subprocess.run(["pdftotext","-bbox","-layout",pdf,"-"],capture_output=True,text=True).stdout
    pgs=[]
    for blk in t.split("<page ")[1:]:
        m=re.match(r'width="([\d.]+)" height="([\d.]+)"',blk)
        ws=[(float(a),float(b),float(c),float(d),x) for a,b,c,d,x in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',blk)]
        pgs.append((float(m.group(1)),float(m.group(2)),ws))
    return pgs
def le_b(pdf,pagina=None,cor=None):
    """leitura B: so pixels. Faixas horizontais ciano/amarelas (>= 12 px seguidos) -> rotulo "A)".. mais proximo a esquerda"""
    import numpy as np,cv2,tempfile,os
    pgs=_bbox(pdf); out=collections.defaultdict(list); atual=None; idi=None; D=100; s=D/72
    d=tempfile.mkdtemp(); subprocess.run(["pdftoppm","-r",str(D),"-png",pdf,d+"/p"],check=True)
    for (W,H,ws),f in zip(pgs,sorted(os.listdir(d))):
        im=cv2.imread(d+"/"+f).astype(int); b,g,r=im[...,0],im[...,1],im[...,2]
        m=((r<90)&(g>200)&(b>200))|((r>200)&(g>200)&(b<90))
        rows=[]
        for y in range(m.shape[0]):
            xs=np.where(m[y])[0]
            if len(xs)>=5: rows.append((y,xs.min(),xs.max()))
        bands=[]
        for y,a,c in rows:
            if bands and y-bands[-1][1]<=1: bands[-1][1]=y; bands[-1][2]=min(bands[-1][2],a)
            else: bands.append([y,y,a])
        ev=[]
        for x0,y0,x1,y1,t in ws:
            if re.fullmatch(r"\d{1,2}\.",t) and x0<70: ev.append((y0,0,"n",int(t[:-1])))
            if t in ("INGLÊS","ESPANHOL") and x0>150: ev.append((y0,0,"h",t))
        for ya,yb,xa in bands:
            yc=(ya+yb)/2/s; xa_pt=xa/s
            c=[(x0,t) for x0,y0,x1,y1,t in ws if re.fullmatch(r"\(?[A-E]\)",t) and abs((y0+y1)/2-yc)<5 and xa_pt-50<=x0<=xa_pt+3]
            if c: ev.append((yc,1,"a",max(c)[1].strip("()")))
        for y,_,k,v in sorted(ev,key=lambda e:(e[0],e[1],str(e[3]))):
            if k=="h": idi=v.lower(); atual=-1
            elif k=="n":
                if atual==-1 or atual is None and v==1 or atual is not None and atual<v<=atual+2: atual=v
            elif atual is not None and atual>=0: out[(atual,idi)].append(v)
    return {k:l[0] for k,l in out.items() if len(set(l))==1}
import os,json as _json
_R="/home/user/extracaoquestoes"
def _pdf(pid):
    """gabarito oficial: arquivo DEFINITIVO do site da PUC-PR (_norm_gab/<PID>_ofi.pdf) quando existe; senao a propria prova com destaque"""
    o=f"{_R}/_norm_gab/{pid}_ofi.pdf"; return o if os.path.exists(o) else f"{_R}/_norm_gab/{pid}.pdf"
def _manual(pid):
    # questoes que so uma leitura (ou nenhuma) acha: conferidas olhando a pagina (alternativa destacada), em gab_pucpr_manual.json
    f=os.path.dirname(os.path.abspath(__file__))+"/gab_pucpr_manual.json"
    return {(int(n),None):v for n,v in _json.load(open(f)).get(pid,{}).items()} if os.path.exists(f) else {}
def le_pid(pid): g=le(_pdf(pid)); g.update(_manual(pid)); return g
def le_b_pid(pid): g=le_b(_pdf(pid)); g.update(_manual(pid)); return g
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); n=max([k[0] for k in a]+[0])
        print(p[-45:],len(a),len(b),a==b,"faltam",[i for i in range(1,n+1) if (i,None) not in a][:15],"dif",sorted(set(a.items())^set(b.items()))[:6])

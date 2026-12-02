#!/usr/bin/env python3
# PUC-RJ 2021/2022: as alternativas vêm com bolinha ("o" Courier) e a certa com "x"/"•" (Symbol), sem letra.
# Troca cada bolinha por "(A)", "(B)"... num PDF normalizado (_norm/<PID>.pdf, que o extrator e o roda_lote já usam no lugar
# do original) e grava o gabarito lido das marcas em gabaritos/<PID>.json {"gab": {n: letra}, "nalt": {n: k}}.
# Uso: 00_normaliza.py P6766 P6767 ...   (2023/2024 não passam por aqui: têm letras e o gabarito é destaque amarelo)
import sys,os,json,re,warnings
warnings.filterwarnings("ignore")
import fitz
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from catalogo import CAT
R="/home/user/extracaoquestoes"; AQUI=os.path.dirname(os.path.abspath(__file__))
MARCA=("x","•","\uf0b7"); RESTART=True
def base_texto(pg,s):
    """linha de base do texto da alternativa (à direita da bolinha), para a letra cair na MESMA linha do texto"""
    x1=s["bbox"][2]; oy=s["origin"][1]; melhor=None
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            for sp in l["spans"]:
                if sp["size"]<15 and sp["text"].strip() and x1-1<=sp["bbox"][0]<=x1+40 and abs(sp["origin"][1]-oy)<12:
                    d=abs(sp["origin"][1]-oy)
                    if melhor is None or d<melhor[0]: melhor=(d,sp["origin"][1])
    return melhor[1] if melhor else oy
def processa(pid):
    src=R+"/"+CAT[pid]["caminho"]; d=fitz.open(src)
    ev=[]
    for pi,pg in enumerate(d):
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines",[]):
                for s in l["spans"]:
                    t=s["text"].strip()
                    if s["size"]>=15 and t in ("o",)+MARCA and s["bbox"][0]<400:
                        ev.append([pi,round(s["bbox"][0]),round(s["origin"][1],1),"b",t in MARCA,s])
    vis=set(); ev2=[]
    for e in ev:
        k=(e[0],e[1],round(e[2]))
        if k in vis: continue
        vis.add(k); ev2.append(e)
    ev=ev2
    cols={}
    for e in ev: cols.setdefault(e[0],set()).add(e[1])
    nums=[]
    for pi,pg in enumerate(d):
        cx=sorted(cols.get(pi,[]))
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines",[]):
                t="".join(s["text"] for s in l["spans"]).strip()
                if re.fullmatch(r"\d{1,2}",t) and l["spans"][0]["size"]<15:
                    x0=l["bbox"][0]
                    for c in cx:
                        if abs(x0-c)<6: nums.append([pi,c,round(l["spans"][0]["origin"][1],1),"n",int(t),(l["bbox"],l["spans"][0]["origin"][1],l["spans"][0]["size"])]); break
    def canon(pi,x):
        c=[v for v in sorted(cols.get(pi,[])) if abs(v-x)<8]; return min(c) if c else x
    for e in ev: e[1]=canon(e[0],e[1])
    for e in nums: e[1]=canon(e[0],e[1])
    todos=ev+nums
    todos.sort(key=lambda e:(e[0],e[1],e[2]))
    gab={}; nalt={}; atual=None; prox=1; idx=0; trocas=[]; ok=True; off=0; renum=[]
    for e in todos:
        if e[3]=="n":
            if e[4]==prox-off: atual=e[4]+off; prox+=1; idx=0; renum.append((e[0],e[5],atual)) if off else None
            elif e[4]==1 and prox>1 and RESTART:   # 2021: Natureza 1-20 e Humanas 1-20: a 2ª seção continua a contagem (21-40)
                off=prox-1; atual=1+off; prox+=1; idx=0; renum.append((e[0],e[5],atual))
            continue
        if atual is None: continue
        letra=chr(65+idx); idx+=1; nalt[atual]=idx
        if e[4]:
            if atual in gab: ok=False
            gab[atual]=letra
        trocas.append((e[0],e[5],letra))
    for pg in d:   # cabeçalho/rodapé repetidos (a 1ª questão da página começa logo abaixo e o extrator a perdia)
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines",[]):
                t=" ".join(s_["text"] for s_ in l["spans"]).strip(); y0=l["bbox"][1]
                if (y0<62 and re.search(r"CONCURSO VESTIBULAR|GRUPO|CIÊNCIAS|MATEMÁTICA|GABARITO",t)) or (y0>800 and re.fullmatch(r"\d{1,2}",t)) or (y0<62 and t=="GABARITO"):
                    pg.add_redact_annot(fitz.Rect(*l["bbox"]),fill=False)
        pg.apply_redactions(images=0,graphics=0)
    def _branco(m):
        v=[float(x) for x in m.group(1).split()]
        if len(v)==4 and v[2]>=0.8 and v[1]<=0.25 and v[0]<=0.35 and v[3]<=0.1: return "0 0 0 0 k"
        return m.group(0)
    def _branco_rgb(m):
        v=[float(x) for x in m.group(1).split()]
        return "1 1 1 rg" if v[0]>0.9 and v[1]>0.9 and v[2]<0.45 else m.group(0)
    for pg in d:   # destaque amarelo (cor CMYK/RGB amarela) vira branco no próprio traçado da página
        for xr in pg.get_contents():
            st=d.xref_stream(xr).decode("latin1"); n2=re.sub(r"((?:[\d.]+ ){4})k\b",_branco,st); n2=re.sub(r"((?:[\d.]+ ){3})rg\b",_branco_rgb,n2)
            if n2!=st: d.update_stream(xr,n2.encode("latin1"))
    for pg in d:   # destaque amarelo atrás da alternativa certa (retângulo): o extrator o leria como figura; sai (o gabarito já foi lido)
        ys=[dr["rect"] for dr in pg.get_drawings() if dr.get("fill") and dr["fill"][0]>0.9 and dr["fill"][1]>0.9 and dr["fill"][2]<0.45]
        for r_ in ys: pg.add_redact_annot(r_,fill=False)
        if ys: pg.apply_redactions(images=0,graphics=1,text=1)
    for pi,pg in enumerate(d):
        T=[t for t in trocas if t[0]==pi]
        for _,s,letra in T:
            x0,y0,x1,y1=s["bbox"]; oy=s["origin"][1]
            pg.add_redact_annot(fitz.Rect(x0-0.5,oy-10,x1+0.5,oy+3),fill=False)
        for pi_,(bb,oy,sz),novo_ in [r for r in renum if r[0]==pi]:
            pg.add_redact_annot(fitz.Rect(bb[0]-1,bb[1]-1,bb[2]+2,bb[3]+1),fill=False)
        pg.apply_redactions(images=0,graphics=0)
        for pi_,(bb,oy,sz),novo_ in [r for r in renum if r[0]==pi]:
            pg.insert_text((bb[0],oy),str(novo_),fontsize=sz,fontname="hebo")
        for _,s,letra in T:
            pg.insert_text((s["bbox"][0]-0.5,base_texto(pg,s)-0.8),f"({letra})",fontsize=9.5,fontname="helv")
    # margem extra no topo: o número da questão no alto da página (uma questão por página) acompanhava a numeração das páginas e o
    # extrator o tomava por número de página; com o corte do topo maior ele deixa de ser "extremo"
    d2=fitz.open()
    for pg in d:
        w,h=pg.rect.width,pg.rect.height; p2=d2.new_page(width=w,height=h+40); p2.show_pdf_page(fitz.Rect(0,40,w,h+40),d,pg.number)
    os.makedirs(R+"/_norm",exist_ok=True); d2.save(R+f"/_norm/{pid}.pdf")
    os.makedirs(AQUI+"/gabaritos",exist_ok=True)
    qs=sorted(nalt); sem=[q for q in qs if q not in gab]
    json.dump({"pid":pid,"gab":{str(k):v for k,v in sorted(gab.items())},"nalt":{str(k):v for k,v in sorted(nalt.items())},"origem":"marca x/• do PDF 'com gabarito' do próprio vestibular"},open(AQUI+f"/gabaritos/{pid}.json","w"),ensure_ascii=False,indent=1)
    print(pid,"questões",len(qs),"| alts≠4:",{k:v for k,v in nalt.items() if v!=4},"| faltam:",[k for k in range(1,max(qs or [0])+1) if k not in nalt],"| marcadas",len(gab),"| sem marca",sem,"| nº de alternativas",sorted(set(nalt.values())),"| duplas",not ok)
if __name__=="__main__":
    for p in sys.argv[1:]: processa(p)

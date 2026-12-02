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
MARCA=("x","•","")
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
                        if abs(x0-c)<6: nums.append([pi,c,round(l["spans"][0]["origin"][1],1),"n",int(t),None]); break
    todos=ev+nums
    todos.sort(key=lambda e:(e[0],e[1],e[2]))
    gab={}; nalt={}; atual=None; prox=1; idx=0; trocas=[]; ok=True
    for e in todos:
        if e[3]=="n":
            if e[4]==prox: atual=e[4]; prox+=1; idx=0
            continue
        if atual is None: continue
        letra=chr(65+idx); idx+=1; nalt[atual]=idx
        if e[4]:
            if atual in gab: ok=False
            gab[atual]=letra
        trocas.append((e[0],e[5],letra))
    for pi,pg in enumerate(d):
        T=[t for t in trocas if t[0]==pi]
        for _,s,letra in T:
            x0,y0,x1,y1=s["bbox"]; oy=s["origin"][1]
            pg.add_redact_annot(fitz.Rect(x0-0.5,oy-10,x1+0.5,oy+3),fill=(1,1,1))
        pg.apply_redactions(images=0,graphics=0)
        for _,s,letra in T:
            pg.insert_text((s["bbox"][0]-0.5,s["origin"][1]),f"({letra})",fontsize=9.5,fontname="helv")
    os.makedirs(R+"/_norm",exist_ok=True); d.save(R+f"/_norm/{pid}.pdf")
    os.makedirs(AQUI+"/gabaritos",exist_ok=True)
    qs=sorted(nalt); sem=[q for q in qs if q not in gab]
    json.dump({"pid":pid,"gab":{str(k):v for k,v in sorted(gab.items())},"nalt":{str(k):v for k,v in sorted(nalt.items())},"origem":"marca x/• do PDF 'com gabarito' do próprio vestibular"},open(AQUI+f"/gabaritos/{pid}.json","w"),ensure_ascii=False,indent=1)
    print(pid,"questões",len(qs),"| marcadas",len(gab),"| sem marca",sem,"| nº de alternativas",sorted(set(nalt.values())),"| duplas",not ok)
if __name__=="__main__":
    for p in sys.argv[1:]: processa(p)

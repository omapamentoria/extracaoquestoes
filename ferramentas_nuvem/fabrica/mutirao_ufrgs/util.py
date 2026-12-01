import json,glob,os,re
R="/home/user/extracaoquestoes"; CF=R+"/ferramentas_nuvem/fabrica/correcoes/ufrgs.json"
def prova(pid):
    qf=glob.glob(R+f"/_banco/questoes/UFRGS/*/{pid}/questoes.json")[0]; qs=json.load(open(qf))
    return qf,qs,{x["numero"]:x for x in qs}
def salva(qf,qs): json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1)
def motivo(pid,n,txt):
    C=json.load(open(CF)) if os.path.exists(CF) else {}; C[f"{pid}-Q{n:03d}"]={"motivo":txt}; json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1)
def alts(q,d):
    for a in q["alternativas"]:
        if a["letra"] in d: a["texto"]=d[a["letra"]]
def recorta(pid,pdf,pagina,clip,destino,escala=3):
    """recorta (pontos PDF) da pagina 1-based; grava em _banco/questoes/UFRGS/<ano>/<pid>/img/<destino>"""
    import fitz,warnings; warnings.filterwarnings("ignore")
    qf,_,_=prova(pid); d=fitz.open(R+"/"+pdf); pix=d[pagina-1].get_pixmap(matrix=fitz.Matrix(escala,escala),clip=fitz.Rect(*clip))
    pix.save(os.path.dirname(qf)+"/img/"+destino)
def add_img(q,destino,pagina,bbox):
    n=max([i["id"] for i in q["imagens"]]+[0])+1; q["imagens"].append({"id":n,"arquivo":"img/"+destino,"pagina":pagina,"bbox":list(bbox)}); return n
def recorta_png(pid,n,box,destino,escala=3,q=None):
    """recorta da pagina da questao n usando coordenadas do recorte _banco/pendentes/ufrgs/<pid>-Qnnn.png (pixels); grava em img/<destino>; devolve id da imagem"""
    import fitz,warnings,json as _j; warnings.filterwarnings("ignore")
    from PIL import Image
    pj=_j.load(open(f"{R}/_banco/pendentes/ufrgs/{pid}-Q{n:03d}.json")); pg=pj["paginas"][0]
    qf,qs,por=prova(pid); d=fitz.open(R+"/"+pj["arquivo"])[pg-1]; k=d.rect.width/Image.open(f"{R}/_banco/pendentes/ufrgs/{pid}-Q{n:03d}.png").size[0]
    clip=fitz.Rect(*[v*k for v in box]); d.get_pixmap(matrix=fitz.Matrix(escala,escala),clip=clip).save(os.path.dirname(qf)+"/img/"+destino)
    return add_img(q if q is not None else por[n],destino,pg,[round(v*k,1) for v in box])

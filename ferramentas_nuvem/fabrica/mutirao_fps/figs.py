# ajuda: recortes de pagina (PDF original do pacote FPS) para figuras que o extrator nao pegou / pegou em pedacos
import subprocess,os,re
import pdfplumber
R="/home/user/extracaoquestoes"; F=R+"/ferramentas_nuvem/fabrica/mutirao_fps/figuras/"
def pdf(rel): return R+"/DRIVE NOVO/FPS/"+rel
def linhas(rel,pg):
    """[(y0,y1,texto)] das linhas da pagina pg (1-based), em pontos"""
    p=pdfplumber.open(pdf(rel)).pages[pg-1]; ws=p.extract_words(); L={}
    for w in ws: L.setdefault(round(w["top"]/3),[]).append(w)
    return [(min(w["top"] for w in v),max(w["bottom"] for w in v)," ".join(w["text"] for w in sorted(v,key=lambda w:w["x0"]))) for k,v in sorted(L.items())]
def corta(rel,pg,x0,y0,x1,y1,nome,dpi=200):
    """recorta (pontos) da pagina pg e grava figuras/<nome>.png"""
    s=dpi/72
    subprocess.run(["pdftoppm","-r",str(dpi),"-f",str(pg),"-l",str(pg),"-x",str(int(x0*s)),"-y",str(int(y0*s)),"-W",str(int((x1-x0)*s)),"-H",str(int((y1-y0)*s)),"-png","-singlefile",pdf(rel),F+nome],check=True)
    return F+nome+".png"
if __name__=="__main__":
    import sys
    for a,b,t in linhas(sys.argv[1],int(sys.argv[2])): print(round(a),round(b),t[:110])
import json
def img_bboxes(pid,ano,numero):
    Q=[q for q in json.load(open(f"{R}/_banco/questoes/FPS/{ano}/{pid}/questoes.json")) if q["numero"]==numero]
    return [(i["id"],i["pagina"],i["bbox"]) for q in Q for i in q["imagens"]]
def uniao(pid,ano,numero,ids,rel,nome,pad=(30,8,30,8),extra_baixo=0):
    """recorta a uniao das imagens ids da questao (bbox do extrator) com margem pad=(esq,topo,dir,base) pt"""
    bb=[b for (i,p,b) in img_bboxes(pid,ano,numero) if i in ids]; pg=[p for (i,p,b) in img_bboxes(pid,ano,numero) if i in ids][0]
    x0=min(b[0] for b in bb)-pad[0]; y0=min(b[1] for b in bb)-pad[1]; x1=max(b[2] for b in bb)+pad[2]; y1=max(b[3] for b in bb)+pad[3]+extra_baixo
    print(nome,"pag",pg,[round(v) for v in (x0,y0,x1,y1)])
    return corta(rel,pg,max(0,x0),max(0,y0),x1,y1,nome)

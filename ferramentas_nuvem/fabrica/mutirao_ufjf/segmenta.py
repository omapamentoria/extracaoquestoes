# UFJF: acha, nas paginas de uma prova, as regioes FORA das questoes (textos-base: "Texto I...", poemas, tabelas) e recorta cada uma (fiel).
# Uso (como modulo): blocos(pid, p_ini, p_fim) -> lista de dicts {pag, y0, y1, titulo, id_bloco}; recorta(pid, blocos, nome) grava imagens.
import fitz,re,warnings,os,json,sys; warnings.filterwarnings("ignore")
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf")
from util import R,prova
BANNER=re.compile(r"^(QUESTÕES OBJETIVAS|QUESTÕES DISCURSIVAS|Objetivas|Discursivas.*|Questões de \d+ a \d+|LITERATURAS?|LÍNGUA PORTUGUESA|MATEMÁTICA|QUÍMICA|FÍSICA|BIOLOGIA|GEOGRAFIA|HISTÓRIA|PRÓ-REITORIA.*|COORDENAÇÃO GERAL.*|PISM 20\d\d.*|Página \d+ de \d+)\s*$",re.I)
def linhas(pg):
    L=[]
    for b in pg.get_text("dict")["blocks"]:
        if b["type"]!=0: continue
        for l in b["lines"]:
            t="".join(s["text"] for s in l["spans"]).strip()
            if t: L.append((l["bbox"][1],l["bbox"][3],l["bbox"][0],t))
    for im in pg.get_image_info():
        b=im["bbox"]
        if (b[2]-b[0]>30 and b[3]-b[1]>14 and b[1]>60 and b[3]<800): L.append((b[1],b[3],b[0],"[img]"))
    return sorted(L)
def blocos(pid,p0,p1,margem_topo=62,margem_base=800):
    d=fitz.open(R+"/_norm/"+pid+".pdf"); out=[]; em_q=False
    for pn in range(p0-1,p1):
        pg=d[pn]; L=linhas(pg); i=0; free=[]; cur=None
        # marca faixas de questao: de "QUESTÃO nn" ate o fim da alternativa (E)
        Q=[]; k=0
        if em_q:
            j=0
            while j<len(L) and not re.match(r"\(E\)",L[j][3]): j+=1
            if j<len(L):
                e=L[j][1]; bx=L[j][2]; j+=1
                while j<len(L) and L[j][2]>bx+5 and L[j][0]-e<8: e=L[j][1]; j+=1
                Q.append((0,e)); k=j
            else: Q.append((0,pg.rect.height)); k=len(L)
            em_q=False
        while k<len(L):
            if re.match(r"(QUESTÃO|Questão)\s+\d+",L[k][3]):
                s=L[k][0]; j=k+1
                while j<len(L) and not re.match(r"\(E\)",L[j][3]): j+=1
                if j<len(L):
                    e=L[j][1]; bx=L[j][2]; j+=1
                    while j<len(L) and L[j][2]>bx+5 and L[j][0]-e<8: e=L[j][1]; j+=1
                else: e=pg.rect.height; em_q=True
                Q.append((s,e)); k=j
            else: k+=1
        # linhas fora das questoes
        resto=[l for l in L if l[0]>margem_topo and l[1]<margem_base and not BANNER.match(l[3]) and not any(s-1<=l[0]<=e+1 for s,e in Q)]
        # agrupa em blocos contiguos (lacuna > 40pt ou questao no meio => novo bloco)
        grupos=[]
        for l in resto:
            if grupos and l[0]-grupos[-1][-1][1]<40 and not any(grupos[-1][-1][1]<=s<=l[0] for s,e in Q): grupos[-1].append(l)
            else: grupos.append([l])
        for g in grupos:
            out.append({"pag":pn+1,"y0":g[0][0],"y1":g[-1][1],"titulo":g[0][3][:60],"n":len(g),"txt":" ".join(x[3] for x in g)[:100]})
    return out
def recorta(pid,b,nome,dpi=150):
    d=fitz.open(R+"/_norm/"+pid+".pdf"); pg=d[b["pag"]-1]; r=fitz.Rect(20,max(b["y0"]-4,0),pg.rect.width-20,min(b["y1"]+5,pg.rect.height))
    D=os.path.dirname(prova(pid)[0])+"/img"; os.makedirs(D,exist_ok=True); pg.get_pixmap(clip=r,dpi=dpi).save(f"{D}/{nome}.png")
    return {"arquivo":f"img/{nome}.png","pagina":b["pag"],"bbox":[round(x,1) for x in (r.x0,r.y0,r.x1,r.y1)]}
if __name__=="__main__":
    for b in blocos(sys.argv[1],int(sys.argv[2]),int(sys.argv[3])): print(b["pag"],round(b["y0"]),round(b["y1"]),b["n"],"|",b["txt"])

# funcoes comuns das correcoes manuais (01_correcoes.py faz: import lib; lib.C[...] = ...; lib.salva())
import json,os,subprocess,sys,re
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
R="/home/user/extracaoquestoes/"; FA=R+"ferramentas_nuvem/fabrica/"
IMG=FA+"correcoes/oficiais_fuvest_img/"; SAIDA=FA+"correcoes/oficiais_fuvest.json"
os.makedirs(IMG,exist_ok=True)
C={}
def crop(pid,pg,bbox,nome,margem=3):
    """recorta da pagina (pontos PDF) a 200 dpi, devolve o caminho"""
    out=IMG+nome
    pdf=R+CAT[pid]["caminho"]
    if os.path.exists(R+f"_norm/{pid}.pdf"): pdf=R+f"_norm/{pid}.pdf"
    tmp=f"/tmp/claude-0/s/757469886465/scratchpad/_pg_{pid}_{pg}"
    if not os.path.exists(tmp+".png"): subprocess.run(["pdftoppm","-r","200","-f",str(pg),"-l",str(pg),"-png","-singlefile",pdf,tmp],check=True)
    from PIL import Image
    d=200/72; x0,y0,x1,y1=bbox
    Image.open(tmp+".png").convert("RGB").crop((int((x0-margem)*d),int((y0-margem)*d),int((x1+margem)*d),int((y1+margem)*d))).save(out); return out
def ok(pid,n,motivo="conferido no recorte da página, nada a mudar"): C[f"{pid}-Q{n:03d}"]={"motivo":motivo}
def sub(pid,n,motivo,**kw): C[f"{pid}-Q{n:03d}"]={"motivo":motivo,**kw}
def tudo(texto): return [[r"(?s)\A.*\Z",texto]]   # troca o enunciado inteiro
def salva():
    json.dump(C,open(SAIDA,"w"),ensure_ascii=False,indent=1); print(len(C),"correções em",SAIDA)

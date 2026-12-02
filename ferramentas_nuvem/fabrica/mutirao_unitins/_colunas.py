# ajuda do mutirao UNITINS: le o PDF coluna por coluna (esquerda, depois direita) e separa por "QUESTAO n"
import pdfplumber,re,sys
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from catalogo import CAT
R="/home/user/extracaoquestoes"
def linhas_col(pg,x0,x1):
    c=pg.crop((x0,0,x1,pg.height)); 
    return c.extract_text(layout=False,x_tolerance=1.5,y_tolerance=3) or ""
def gutter(pg):
    """x do meio da maior faixa vazia entre as colunas (procura em 240..360)"""
    cov=[0]*620
    for w in pg.extract_words():
        for x in range(int(w["x0"]),min(619,int(w["x1"])+1)): cov[x]+=1
    runs=[];ini=None
    for x in range(240,361):
        if cov[x]==0 and ini is None: ini=x
        if (cov[x]!=0 or x==360) and ini is not None: runs.append((x-ini,ini,x-1)); ini=None
    if runs: l,a,b=max(runs); return (a+b)/2
    return min(range(285,335),key=lambda x:cov[x])
def blocos(pid,gut=None,paginas=None,excl=None):
    """{num: texto bruto} lendo coluna a coluna; ate achar 'QUESTAO n' o texto e descartado"""
    out={}; cur=None
    with pdfplumber.open(f"{R}/{CAT[pid]['caminho']}") as pdf:
        for pn,pg in enumerate(pdf.pages,1):
            if paginas and pn not in paginas: continue
            g=gut or gutter(pg)
            for lado,(x0,x1) in enumerate(((0,g),(g,pg.width))):
                for l in linhas_col(pg,x0,x1).split("\n"):
                    m=re.match(r"\s*(?:Q)?UEST[ÃA]O\s+(\d+)\s*$",l)
                    if m: cur=int(m.group(1)); out.setdefault(cur,[]); out[cur].append(f"@@p{pn}"); continue
                    if cur is not None: out[cur].append(l)
    return {k:"\n".join(v) for k,v in out.items()}
if __name__=="__main__":
    b=blocos(sys.argv[1]); 
    for n in map(int,sys.argv[2:]): print("=====",n); print(b.get(n))

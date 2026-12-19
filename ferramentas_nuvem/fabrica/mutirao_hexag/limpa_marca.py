# Tira a marca d'água de texto dos PDFs Hexag (nome do aluno/CPF em Helvetica NAO embutida, na diagonal, que se mistura ao texto da questão).
# Remove do conteudo da pagina os blocos BT..ET que usam fonte Helvetica nao embutida; o resto fica igual. Uso: limpa_marca.py <PID>... -> _norm/<PID>.pdf
import sys,os
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem")
from catalogo import CAT
def marca(fo):
    f=fo.get_object(); bf=str(f.get("/BaseFont","")); 
    if not bf.startswith("/Helvetica"): return False
    d=f.get("/FontDescriptor")
    return not (d and any(k in d.get_object() for k in ("/FontFile","/FontFile2","/FontFile3")))
def limpa(pid,saida=None):
    r=PdfReader(R+"/"+CAT[pid]["caminho"]); w=PdfWriter(); tot=0
    for pg in r.pages:
        fonts=(pg.get("/Resources") or {}).get("/Font") or {}
        ruins={k for k,v in fonts.items() if marca(v)}
        if ruins:
            cs=ContentStream(pg.get_contents(),r); ops=cs.operations; novo=[]; bloco=[]; dentro=False; ruim=False
            for a,op in ops:
                if op==b"BT": dentro=True; ruim=False; bloco=[(a,op)]; continue
                if dentro:
                    bloco.append((a,op))
                    if op==b"Tf" and str(a[0]) in ruins: ruim=True
                    if op==b"ET":
                        dentro=False
                        if ruim: tot+=1
                        else: novo+=bloco
                    continue
                novo.append((a,op))
            cs.operations=novo; pg[NameObject("/Contents")]=w._add_object(cs) if False else cs
        w.add_page(pg)
    saida=saida or R+"/_norm/%s.pdf"%pid; os.makedirs(os.path.dirname(saida),exist_ok=True); w.write(saida); return tot
if __name__=="__main__":
    for pid in sys.argv[1:]: print(pid,"blocos de marca d'água removidos:",limpa(pid))

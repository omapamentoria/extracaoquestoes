import re,sys
HEAD=re.compile(r"^\s*(LÍNGUA PORTUGUESA E LITERATURA BRASILEIRA|LÍNGUA ESTRANGEIRA \((INGLÊS|ESPANHOL)\)|BIOLOGIA|QUÍMICA|FÍSICA|MATEMÁTICA)\s*$")
import os,sys
sys.path[:0]=[os.path.dirname(__file__),"/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from lib_cols import fluxo
from catalogo import CAT
PROVA={"18":"P6147","19":"P6149"}
def carrega(nome):
    """fluxo de linhas (página, texto) das páginas 3–14 do caderno, coluna esquerda e depois direita de cada página"""
    return fluxo("/home/user/extracaoquestoes/"+CAT[PROVA[nome]]["caminho"],range(3,15))
def segmentos(L):
    segs=[]; cur=None
    for p,l in L:
        if re.fullmatch(r"\d{1,2}",l.strip()) and (cur is None or int(l)<=50) :
            n=int(l)
            if cur is None and n!=1: continue
            if cur is not None and not (n==cur["n"]+1 or (16<=n<=21 and cur["n"]>=16) ): 
                cur["linhas"].append(l); continue
            cur={"n":n,"p":p,"linhas":[]}; segs.append(cur); continue
        if cur is not None: cur["linhas"].append(l)
    return segs
def divide(seg):
    L=seg["linhas"]; ia=[i for i,l in enumerate(L) if re.match(r"\s*\(A\)",l)]
    return L,ia
if __name__=="__main__":
    nome=sys.argv[1]; S=segmentos(carrega(nome))
    for s in S:
        L,ia=divide(s)
        i0=ia[0] if ia else None
        print(s["n"],"p",s["p"],"nlinhas",len(L),"A em",i0,"| pre:",(" ".join(L[:i0]) if i0 else "")[:90].replace("\n"," "))

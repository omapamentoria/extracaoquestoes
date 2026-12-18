#!/usr/bin/env python3
# mostra_res.py <PID_prova> <numero> [idioma]: trecho da resolucao oficial da questao (para conferir o gabarito pelo conteudo)
import sys,re;R="/home/user/extracaoquestoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import folhas as F, resolucao as RS
def trecho(pid,n,idi=None,k=420):
    out=[]
    for r in F.folhas_de(pid):
        b=RS.blocos(R+"/"+CAT[r["pid"]]["caminho"]).get((n,idi if n<=5 else None))
        if not b: continue
        t=re.sub(r"\s+"," ",b["texto"]); i=t.find("Resolução")
        out.append((r["pid"],b["cab"],sorted(b["corpo"]),t[i:i+k] if i>=0 else t[-k:]))
    return out
if __name__=="__main__":
    for o in trecho(sys.argv[1],int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None): print(o)

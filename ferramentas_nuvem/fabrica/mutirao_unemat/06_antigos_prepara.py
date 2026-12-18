# UNEMAT 2006-2012 (oficiais_publicas): ajustes na extração antes do roda_lote (idempotente).
#  - Caderno II 2010/2: o extrator leu os "Texto I-V" da proposta de redação como questões 1-5 repetidas (prova de redação = fora do escopo): saem.
import json,glob,collections
R="/home/user/extracaoquestoes"
def run(pid):
    f=glob.glob(f"{R}/_banco/questoes/UNEMAT/*/{pid}/questoes.json")[0]; qs=json.load(open(f)); n=len(qs)
    vistos=set(); out=[]
    for q in qs:
        k=q["numero"]
        if k in vistos and not q["alternativas"] and q["enunciado"].lstrip("* ").startswith("Texto "): continue   # Texto I..V da redação
        vistos.add(k); out.append(q)
    json.dump(out,open(f,"w"),ensure_ascii=False,indent=1); return n,len(out)
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]: print(p,run(p))

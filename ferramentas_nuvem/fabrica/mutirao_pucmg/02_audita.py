# Compara, por questao, o texto do enunciado (+alternativas) com o texto do PDF lido por posicao: palavras que faltam / que sobram.
import json,re,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_pucmg"]
from catalogo import CAT
import tb
tok=lambda t:set(w for w in re.findall(r"[a-zà-ÿ]{4,}",re.sub(r"\{\{.*?\}\}|<[^>]+>|\\\([^)]*\\\)","",t.lower())))
def audita(pid,mostra=True):
    c=CAT[pid]; d=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/"; qs=json.load(open(d+"questoes.json"))
    it=tb.le(R+"/"+c["caminho"]); hs=[i for i,x in enumerate(it) if x["h"] is not None]
    # texto do PDF de toda a prova (palavras): conjunto
    ruins=[]; Q_,B_=tb.analisa(R+"/"+c["caminho"]); bl={b["antes"]:tok(" ".join(x["t"] for x in b["linhas"])) for b in B_}
    for k,q in enumerate(qs):
        seg=it[hs[k]+1:(hs[k+1] if k+1<len(hs) else len(it))]
        pdf=tok(" ".join(x["t"] for x in seg))-bl.get(k+1,set()); S=tok(q["enunciado"]+" "+" ".join(a["texto"] for a in q["alternativas"])+" "+(q.get("apos_alternativas") or ""))
        # texto-base: palavras vindas do bloco anterior sao esperadas: permite qualquer palavra de blocos
        falta=pdf-S
        # palavras em S que nao estao no PDF da questao nem em nenhum bloco/prova
        tudo=tok(" ".join(x["t"] for x in it))
        extra=S-tudo
        if len(falta)>max(3,0.12*len(pdf)) or len(extra)>3: ruins.append((q["numero"],q.get("idioma"),len(falta),sorted(falta)[:6],len(extra),sorted(extra)[:5]))
    return ruins
if __name__=="__main__":
    for pid in sys.argv[1:]:
        r=audita(pid); print(pid,len(r),"questoes suspeitas")
        for x in r: print("  ",x)

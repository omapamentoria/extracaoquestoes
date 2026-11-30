# Leitor independente do gabarito oficial da PUC-SP (qualquer ano): em cada linha, o numero da questao e a letra logo a direita
# ("28  D", "13  A/D*"). Duas letras (A/D) ou "*" ficam como a propria marca ("A/D"), nunca viram letra sozinha.
# Se a numeracao recomeca (vagas complementares: Portugues 1-10, Atualidades 1-10), o 2o bloco soma o maior numero anterior.
# Uso: gab_puc_sp.py <gabarito.pdf>   -> imprime as chaves lidas
import re,sys,pdfplumber
DUPLAS=set()
LET=re.compile(r"^([A-E](?:/[A-E])?)\*?$")
def le(pdf,cor=None,restart=False):
    out={}
    with pdfplumber.open(pdf) as p:
        for pg in p.pages:
            ws=pg.extract_words(keep_blank_chars=False,x_tolerance=2)
            nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]
            res=[]
            for n in nums:
                linha=[]
                for tol in (4, 9):
                    linha=[w for w in ws if w is not n and abs(w["top"]-n["top"])<tol and 0<=w["x0"]-n["x1"]<140]
                    if linha: break
                prox=[w["x0"] for w in nums if w is not n and abs(w["top"]-n["top"])<4 and w["x0"]>n["x1"]]
                lim=min(prox) if prox else 1e9
                linha=sorted([w for w in linha if w["x0"]<lim],key=lambda w:w["x0"])
                t=linha[0]["text"] if linha else ""
                for w in linha[1:4]:
                    if re.fullmatch(r"[/*A-E]+",w["text"]) and not re.fullmatch(r"[A-E]",t): t+=w["text"]
                    elif re.fullmatch(r"[/*]+[A-E]*\**",w["text"]): t+=w["text"]
                    else: break
                if not t: continue
                if re.match(r"(?i)^anulad",t): v="anulada"
                elif re.match(r"^[A-E]/[A-E]",t): v="anulada"; DUPLAS.add((pdf.split("/")[-1],int(n["text"])))   # duas letras aceitas: Matheus decidiu (30/11) publicar como "anulada" com nota_revisao
                elif re.match(r"^[A-E](?![a-zA-Z/])",t): v=t[0]
                elif t.startswith("*"): v="anulada"
                else: continue
                res.append((int(n["text"]),v,n["top"],n["x0"]))
            if not res: continue
            ordem=sorted(res,key=lambda r:(r[3]//200,r[2]))   # por coluna, de cima para baixo
            seen=set(); off=0
            for n,v,_,_ in ordem:
                out.setdefault(("p",pg.page_number),[]).append((n,v))
    # junta: numeracao que recomeca = novo bloco
    G={}; off=0; maxn=0; vistos=set()
    for k in sorted(out):
        for n,v in out[k]:
            m=n+off
            if m in G and G[m]!=v: pass
            if restart and m in vistos: off=maxn; m=n+off
            vistos.add(m); G[m]=v; maxn=max(maxn,m)
    return {(n,None):v for n,v in G.items()}
if __name__=="__main__":
    g=le(sys.argv[1]); print(len(g),sorted(g.items())[:100])

# UNITINS: gabarito (definitivo/preliminar) em tabelas por disciplina. Devolve {(numero, idioma|None): letra|"anulada"}.
#  2020+: pares "numero letra"; numeros 46-50 (lingua estrangeira) trazem DUAS letras: ingles e espanhol.
#  2019/1: Fisica 1-10 ... Quimica 51-60 (manha, P9652) e, na 7a coluna, Portugues 1-15 e Lingua estrangeira 16-20 (tarde, P9654), numeros que se repetem.
# Leitura A (le): pdftotext -layout, tokens por linha. Leitura B (le_b): pdfplumber, palavras agrupadas por linha (y) e ordenadas por x.
import re,subprocess
L=re.compile(r"^(?:NULA|ANUL\.?|ANULADA|[A-E])$")
def _v(t): return "anulada" if t.startswith(("NULA","ANUL")) else t
def _linhas_a(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return [l.split() for l in t.split("\n")]
def _linhas_b(pdf):
    import pdfplumber
    out=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=sorted(pg.extract_words(),key=lambda w:(w["top"]+w["bottom"])/2); cur=[]; y=None
        for w in ws:
            m=(w["top"]+w["bottom"])/2
            if y is not None and m-y>4:
                out.append([x["text"] for x in sorted(cur,key=lambda x:x["x0"])]); cur=[]
            if not cur: y=m
            cur.append(w)
        if cur: out.append([x["text"] for x in sorted(cur,key=lambda x:x["x0"])])
    return out
def _pares(toks):
    """[(numero,[letras])] numa linha (so linhas formadas apenas por numeros e letras)"""
    if not toks or not all(re.fullmatch(r"\d{1,2}",t) or L.match(t) for t in toks): return []
    r=[];i=0
    while i<len(toks):
        if re.fullmatch(r"\d{1,2}",toks[i]):
            j=i+1; ls=[]
            while j<len(toks) and L.match(toks[j]): ls.append(_v(toks[j])); j+=1
            if ls: r.append((int(toks[i]),ls))
            i=j
        else: i+=1
    return r
def _le(linhas,pid):
    g={}; ano2019=pid in ("P9652","P9654")
    for toks in linhas:
        pr=_pares(toks)
        if not pr: continue
        if ano2019:
            if pid=="P9652": pr=pr[:6] if len(pr)>=6 else []
            else: pr=pr[6:] if len(pr)>=7 else (pr if len(pr)==1 else [])
            for n,ls in pr:
                if len(ls)==1: g[(n,None)]=ls[0]
                elif len(ls)==2: g[(n,"inglês")]=ls[0]; g[(n,"espanhol")]=ls[1]
        else:
            for n,ls in pr:
                if len(ls)==1: g[(n,None)]=ls[0]
                elif len(ls)==2 and 46<=n<=50: g[(n,"inglês")]=ls[0]; g[(n,"espanhol")]=ls[1]
    return g
def le(pdf,pid): return _le(_linhas_a(pdf),pid)
def le_b(pdf,pid): return _le(_linhas_b(pdf),pid)
if __name__=="__main__":
    import sys; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
    from catalogo import CAT
    R="/home/user/extracaoquestoes"
    for pid in sys.argv[1:]:
        g=CAT[pid]["gabarito_ids"].split()[0]; f=R+"/"+CAT[g]["caminho"]; a=le(f,pid); b=le_b(f,pid)
        print(pid,len(a),len(b),a==b,sorted(set(a.items())^set(b.items()))[:6],"faltam",[n for n in (range(1,61) if pid=="P9652" else range(1,21) if pid=="P9654" else range(1,51)) if (n,None) not in a and (n,"inglês") not in a])

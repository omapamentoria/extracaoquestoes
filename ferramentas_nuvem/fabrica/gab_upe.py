# Leitor independente do gabarito oficial da UPE (SSA): tabelas "QUESTAO ALTERNATIVA" lado a lado (varias disciplinas na mesma linha),
# "NULA" = anulada. Idioma: a coluna cujo titulo mais proximo e INGLES/ESPANHOL vira (numero,"inglês"/"espanhol"); linha "20 C B"
# sob o titulo "Inglês Espanhol" = duas letras (inglês, espanhol). Devolve {(numero, idioma|None): letra|"anulada"} como o gab_enem.
# Uso: gab_upe.py <gabarito.pdf>   -> imprime numero idioma letra
import re,subprocess,sys
TOK=r"(?:\d{1,3}|[A-E]|NULA|ANULADA|\*|∗)"
def _idioma(nome):
    n=nome.upper()
    return "inglês" if n.startswith("INGL") else "espanhol" if n.startswith("ESPANHOL") else None
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g={}; heads=[]
    for L in t.split("\n"):
        so_tok=re.fullmatch(r"\s*(?:%s\s+)*%s\s*"%(TOK,TOK),L) and re.match(r"\s*\d",L)
        if not so_tok:
            # linha de titulos (ex.: "LINGUA PORTUGUESA   MATEMATICA   FISICA"): guarda o centro de cada titulo
            if "QUEST" in L.upper() or "ALTERNATIVA" in L.upper() or "GABARITO" in L.upper() or "FASE" in L.upper(): continue
            # linha de titulo de idioma que traz tambem numero/letra ("Inglês Espanhol  43  A"): separa
            hs=[((m.start()+m.end())/2,m.group(0)) for m in re.finditer(r"[A-Za-zÀ-ÿ.,]+(?: [A-Za-zÀ-ÿ.,]+)*",L)]
            hs=[h for h in hs if len(h[1])>=4]
            if hs and not re.search(r"\d",L): heads=hs
            m=re.search(r"(?:Inglês|INGLÊS)\s+(?:Espanhol|ESPANHOL)\s+(\d{1,3})\s+([A-E])\s*$",L)
            if m: g.setdefault((int(m.group(1)),None),m.group(2))   # numero solto ao lado do titulo (nao e de idioma)
            continue
        toks=[(m.group(0),m.start()) for m in re.finditer(r"\S+",L)]
        grupos=[]
        for x,p in toks:
            if x.isdigit(): grupos.append([int(x),p,[]])
            elif grupos: grupos[-1][2].append(("anulada" if x in ("NULA","ANULADA","*","∗") else x,p))
        for n,p,ls in grupos:
            if len(ls)==2: g.setdefault((n,"inglês"),ls[0][0]); g.setdefault((n,"espanhol"),ls[1][0]); continue
            if len(ls)!=1: continue
            idi=None
            if heads:
                c=(p+ls[0][1])/2; idi=_idioma(min(heads,key=lambda h:abs(h[0]-c))[1])
            g.setdefault((n,idi),ls[0][0])
    return g
if __name__=="__main__":
    for k,v in sorted(le(sys.argv[1]).items(),key=lambda x:(x[0][0],str(x[0][1]))): print(k[0],k[1] or "-",v)

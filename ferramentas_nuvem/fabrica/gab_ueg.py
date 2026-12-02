# UEG: gabarito oficial (preliminar) em 1 pagina: linhas de numeros e, logo abaixo, a linha de letras. Questoes 1-4 repetem
# (1o grupo, de cima para baixo = ESPANHOL, 2o = INGLES; conferido com o titulo da lingua e com a ordem da prova); 5-52 comuns.
# Leitura A (le): pdfplumber, cada numero + a letra mais proxima abaixo (mesmo x). Leitura B (le_b): pdftotext -layout, linha de numeros
# seguida da linha de letras, por posicao de coluna. Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
def _fim(d,tok,n):
    if tok in ("ANULADA","ANUL","X","*"): return "anulada"
    return tok
def le(pdf,pagina=0,cor=None):
    import pdfplumber
    pg=pdfplumber.open(pdf).pages[pagina]; ws=pg.extract_words()
    nums=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"])]; let=[w for w in ws if re.fullmatch(r"[A-E]|ANULADA|ANULADO",w["text"])]
    por={}
    for n in sorted(nums,key=lambda w:w["top"]):
        c=[l for l in let if 3<l["top"]-n["top"]<30 and abs((l["x0"]+l["x1"])/2-(n["x0"]+n["x1"])/2)<10]
        if len(c)!=1: continue
        t=c[0]["text"]; por.setdefault(int(n["text"]),[]).append("anulada" if t.startswith("ANUL") else t)
    g={}
    for k,v in por.items():
        if len(v)==1: g[(k,None)]=v[0]
        elif len(v)==2: g[(k,"espanhol")]=v[0]; g[(k,"inglês")]=v[1]
        else: raise SystemExit(f"UEG: numero {k} aparece {len(v)}x")
    return g
def le_b(pdf,pagina=0,cor=None):
    t=subprocess.run(["pdftotext","-layout","-f",str(pagina+1),"-l",str(pagina+1),pdf,"-"],capture_output=True,text=True).stdout.split("\n")
    por={}
    for i,l in enumerate(t[:-1]):
        ns=list(re.finditer(r"(?<!\d)\d{1,2}(?!\d)",l))
        if len(ns)<4 or re.search(r"[A-Za-z]{3}",l): continue
        j=i+1
        while j<len(t) and not t[j].strip(): j+=1
        if j>=len(t): continue
        L=t[j]; ls=[(m.start(),m.group()) for m in re.finditer(r"ANULAD[AO]|(?<![A-Za-z])[A-E](?![A-Za-z])",L)]
        if len(ls)!=len(ns): continue
        for m,(_,x) in zip(ns,ls): por.setdefault(int(m.group()),[]).append("anulada" if x.startswith("ANUL") else x)
    g={}
    for k,v in por.items():
        if len(v)==1: g[(k,None)]=v[0]
        elif len(v)==2: g[(k,"espanhol")]=v[0]; g[(k,"inglês")]=v[1]
    return g
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); print(p[-50:],len(a),a==b,sorted(set(a.items())^set(b.items()))[:6],[n for n in range(1,53) if (n,None) not in a and (n,"espanhol") not in a])

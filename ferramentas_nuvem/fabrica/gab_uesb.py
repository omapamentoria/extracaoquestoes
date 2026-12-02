# Leitor de gabarito da UESB (3 formatos). Chaves: (numero, idioma) para 16-25 do dia 1 (idioma inglês/francês/espanhol) e (numero, None) nas demais.
#  2020: "Gabarito definitivo" numérico (01..05 = A..E), colunas Português | Inglês | Francês | Espanhol | Matemática (dia 1) ou Humanas | Natureza (dia 2); "Anulada"
#  2022/2023: tabelas "VESTIBULAR UESB - PROVA 01..N" (usa só a PROVA 01 = a capa do caderno da prova do Drive)
#  2024: o caderno oficial traz "Questão N (Correta: X)"
# Leitura A = pdftotext -layout; leitura B = pdfplumber (le_b). Anulada = "anulada".
import re,subprocess
NUM="ABCDE"
def _txt(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def _kind(t):
    if "GABARITO DEFINITIVO" in t and "Resposta" in t: return "2020"
    if re.search(r"VESTIBULAR UESB\s*-\s*PROVA\s*0?1",t): return "tab"
    return "2024"
def _lang_dia1(n,k):  # k = quantas vezes o numero n (16-25) ja apareceu
    return ["inglês","francês","espanhol"][k] if 16<=n<=25 else None
def _v2020(x):
    x=x.strip("*")
    return "anulada" if x.lower().startswith("anul") else NUM[int(x)-1]
def _p2020(lines):
    g={}; vis={}
    for L in lines:
        for n,v in re.findall(r"(\d{1,2})\)\s+(\d\d\*?|Anulada)",L):
            n=int(n); k=vis.get(n,0); vis[n]=k+1
            dia1=any(re.search(r"INGL[ÊE]S",l) for l in lines)
            g[(n,_lang_dia1(n,k) if dia1 else None)]=_v2020(v)
    return g
def _ptab(t):
    # so a primeira secao (PROVA 01): ate "PROVA 02"
    t=re.split(r"VESTIBULAR UESB\s*-\s*PROVA\s*0?2",t)[0]; L=[l for l in t.split("\n") if l.strip()]
    g={}; lang=None
    for i,l in enumerate(L):
        for nm,lg in (("INGLÊS","inglês"),("FRANCÊS","francês"),("ESPANHOL","espanhol")):
            if re.search(r"^\s*"+nm+r"\s*$",l): lang=lg
        if re.search(r"MATEMÁTICA|CIÊNCIAS",l): lang=None
        nums=re.findall(r"\b\d{2}\b",l)
        if len(nums)>=3 and not re.search(r"[A-Za-zÀ-ú]",l) and i+1<len(L):
            toks=re.findall(r"\b[A-E]\b",L[i+1])
            if len(toks)==len(nums):
                for n,v in zip(nums,toks):
                    n=int(n); g[(n,lang if (lang and 16<=n<=25) else None)]=v
    return g
def _p2024(t):
    g={}
    for m in re.finditer(r"Quest[ãa]o\s+(\d+)\s*\n?\s*\(Correta:\s*([A-E])\)",t): g[(int(m.group(1)),None)]=m.group(2)
    return g
def le(pdf,cor=None):
    t=_txt(pdf); k=_kind(t)
    if k=="2020": return _p2020(t.split("\n"))
    if k=="tab": return _ptab(t)
    return le_b(pdf)  # 2024: colunas misturam no pdftotext; a leitura por coluna e a unica confiavel (conferida contra a outra no 'confere')
def le_b(pdf,cor=None):
    import pdfplumber
    t=_txt(pdf); k=_kind(t)
    with pdfplumber.open(pdf) as p:
        if k=="2024":
            g={}
            for pg in p.pages:
                for a,b in ((0,pg.width/2),(pg.width/2,pg.width)):
                    for m in re.finditer(r"Quest[ãa]o\s+(\d+)\s*\n?\s*\(Correta:\s*([A-E])\)",pg.crop((a,0,b,pg.height)).extract_text() or ""): g[(int(m.group(1)),None)]=m.group(2)
            return g
        tx="\n".join((pg.extract_text(layout=True) or "") if k=="tab" else (pg.extract_text() or "") for pg in p.pages[:1 if k=="tab" else None])
    if k=="2020": return _p2020(tx.split("\n"))
    return _ptab(re.sub(r"[ ]{2,}","  ",tx))
if __name__=="__main__":
    import sys; a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),"IGUAIS" if a==b else "DIFERENTES")
    if a!=b: print({k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})
    print(sorted(a.items(),key=lambda x:(x[0][0],str(x[0][1]))))

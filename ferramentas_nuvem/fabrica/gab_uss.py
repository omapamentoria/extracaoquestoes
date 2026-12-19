# USS (Universidade de Vassouras): gabarito em linhas "números" seguidas de linhas "letras" (uma linha de letras por linha de números).
# Língua estrangeira: a linha de números repete a faixa (ex.: 16-20 e 16-20); 1ª metade = ESPANHOL, 2ª = INGLÊS (ordem dos rótulos no PDF).
# le: pdftotext -layout; le_b: pdfplumber (palavras agrupadas por linha).
import re,subprocess
def _pares(linhas):
    g={}; i=0
    L=[l.split() for l in linhas if l.strip()]
    while i<len(L)-1:
        a,b=L[i],L[i+1]
        if all(re.fullmatch(r"\d{1,3}",x) for x in a) and len(a)==len(b) and all(re.fullmatch(r"[A-E]|ANULADA|NULA",x,re.I) for x in b):
            nums=[int(x) for x in a]; letras=[("anulada" if x.upper() in("ANULADA","NULA") else x.upper()) for x in b]
            if len(set(nums))<len(nums):   # faixa repetida = espanhol depois inglês
                k=nums.index(nums[0],1); 
                for n,l in zip(nums[:k],letras[:k]): g[(n,"espanhol")]=l
                for n,l in zip(nums[k:],letras[k:]): g[(n,"inglês")]=l
            else:
                for n,l in zip(nums,letras): g[(n,None)]=l
            i+=2
        else: i+=1
    return g
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g=_pares(t.splitlines())
    if not g: raise SystemExit("gabarito USS: nada lido")
    return g
def le_b(pdf):
    import pdfplumber
    with pdfplumber.open(pdf) as p:
        linhas=[]
        for pg in p.pages:
            ws=pg.extract_words(); ws.sort(key=lambda w:(round(w["top"]/3),w["x0"]))
            cur=None; row=[]
            for w in ws:
                k=round(w["top"]/3)
                if cur is None or abs(k-cur)>0: 
                    if row: linhas.append(" ".join(row))
                    row=[]; cur=k
                row.append(w["text"])
            if row: linhas.append(" ".join(row))
    return _pares(linhas)

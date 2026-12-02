# UNIMONTES: gabarito oficial por CADERNO (101, 201, ... no PDF do gabarito; o numero do caderno esta impresso na capa da prova).
# 2024 (Edital 1/2024): linhas "numeros" / "letras" (N = anulada); Q16-19 aparecem 2x na mesma linha: ESPANHOL (esquerda) e INGLES (direita).
# 2025/2026 (Edital 4): "Nº QUESTÕES ..." / "RESPOSTAS ..." (mesma ideia).
# Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber, por posicao das palavras). Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
CADERNO={"P9608":"101","P9609":"502","P9610":"401","P9611":"802","P9612":"201","P9613":"602","P9614":"301","P9615":"702",   # 2024: numero impresso na capa
         "P9618":"101","P9619":"201","P9622":"101"}
def _blocos(linhas):
    """[(caderno, [linhas])] separando por 'CADERNO nnn'"""
    out=[]; cur=None
    for l in linhas:
        m=re.match(r"\s*CADERNO\s+(\d{3})\b",l)
        if m: cur=(m.group(1),[]); out.append(cur); continue
        if cur is not None: cur[1].append(l)
    return out
def _pares(L):
    """pares (linha de numeros, linha de letras) dentro de um bloco de caderno -> [(numeros, letras, cabecalho_anterior)]"""
    res=[]
    for i,l in enumerate(L):
        toks=l.split(); 
        if toks and toks[0].startswith("Nº"): toks=[t for t in toks if not t.startswith(("Nº","QUESTÕES"))]
        if not toks or not all(re.fullmatch(r"\d{1,2}",t) for t in toks): continue
        j=i+1
        while j<len(L) and not L[j].strip(): j+=1
        if j>=len(L): continue
        lt=[t for t in L[j].split() if t!="RESPOSTAS"]
        if not lt or not all(re.fullmatch(r"[A-EN]|ANULADA",t) for t in lt) or len(lt)!=len(toks): continue
        k=i-1
        while k>=0 and not L[k].strip(): k-=1
        res.append(([int(t) for t in toks],lt,L[k] if k>=0 else ""))
    return res
def _mapa(blocos,cad):
    g={}
    for c,L in blocos:
        if c!=cad: continue
        for nums,lets,cab in _pares(L):
            f=lambda v:"anulada" if v in ("N","ANULADA") else v
            rep=[n for n in nums if nums.count(n)>1]
            ordem=sorted(re.finditer(r"ESPANHO|INGL[ÊE]S|ESPAÑOL",cab.upper().replace("Ê","Ê")),key=lambda m:m.start()) if rep or re.search(r"ESPANHO|ING",cab.upper()) else []
            if rep or (ordem and len(set(nums))<len(nums)):
                # dois grupos de questoes iguais: o 1o conjunto (esquerda) e o 2o (direita), na ordem em que aparecem no cabecalho
                nome=[("espanhol" if m.group(0).startswith("ESP") else "inglês") for m in ordem]
                h=len(nums)//2
                for idx,(n,v) in enumerate(zip(nums,lets)):
                    g[(n,nome[0] if idx<h else nome[1])]=f(v)
            else:
                for n,v in zip(nums,lets): g[(n,None)]=f(v)
    return g
def le(pdf,cad_ou_pid):
    cad=CADERNO.get(cad_ou_pid,cad_ou_pid)
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _mapa(_blocos(t.split("\n")),cad)
def le_b(pdf,cad_ou_pid):
    import pdfplumber
    cad=CADERNO.get(cad_ou_pid,cad_ou_pid); linhas=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=sorted(pg.extract_words(),key=lambda w:(round(w["top"]/3),w["x0"])); atual=None; buf=[]
        for w in ws:
            k=round(w["top"]/3)
            if k!=atual:
                if buf: linhas.append(" ".join(b["text"] for b in buf)); 
                buf=[]; atual=k
            buf.append(w)
        if buf: linhas.append(" ".join(b["text"] for b in buf))
    return _mapa(_blocos(linhas),cad)
if __name__=="__main__":
    import sys,json
    for pid,pdf in zip(sys.argv[1::2],sys.argv[2::2]):
        a=le(pdf,pid); b=le_b(pdf,pid)
        print(pid,len(a),a==b,[k for k in set(a)|set(b) if a.get(k)!=b.get(k)][:6],sorted(k for k,v in a.items() if v=="anulada"),[n for n in range(1,46) if not any(k[0]==n for k in a)])

# FAMINAS / UNIFAMINAS (Medicina): o gabarito oficial traz um bloco por tipo ("PROVA – TIPO 01 – BRANCA", 02 VERDE, 03 AMARELA, 04 AZUL).
# As provas do Drive (2018 e 2019) são a TIPO 01 BRANCA (capa e rodapé "TIPO 01 – BRANCA"). Língua estrangeira: 16–20 inglês e 16–20 espanhol.
# Duas leituras independentes que têm de dar igual: le (pdftotext -layout) e le_b (pdfplumber, letra pela posição x do número).
import re,subprocess
TIPO="TIPO 01"
def _blocos(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n"); b={}; a=None
    for L in t:
        m=re.search(r"PROVA\s*–\s*(TIPO\s*0\d)",L)
        if m: a=m.group(1).replace("  "," "); b[a]=[]; continue
        if a: b[a].append(L)
    return b
TIT=re.compile(r"L[ÍI]NGUA PORTUGUESA E|LITERATURA BRASILEIRA|L[ÍI]NGUA ESTRANGEIRA|\(INGL[ÊE]S\)|\(ESPANHOL\)|BIOLOGIA|QU[ÍI]MICA|F[ÍI]SICA|MATEM[ÁA]TICA")
def le(pdf,cor=None):
    g={}; L=_blocos(pdf)[TIPO]; i=0
    while i<len(L)-1:
        r=TIT.sub(" ",L[i]).split()
        if len(r)>=5 and all(re.fullmatch(r"\d{1,2}",x) for x in r):
            j=i+1
            while j<len(L)-1 and not TIT.sub(" ",L[j]).split() : j+=1      # linha só com título (ex.: "BIOLOGIA") entre a de números e a de letras
            nxt=L[j]; l2=TIT.sub(" ",nxt).split(); idi="inglês" if re.search(r"INGL",nxt.upper()) else "espanhol" if "ESPANHOL" in nxt.upper() else None
            if len(l2)==len(r) and all(re.fullmatch(r"[A-E*]",x) for x in l2):
                for n,v in zip(r,l2): g[(int(n),idi)]="anulada" if v=="*" else v
                i=j+1; continue
        i+=1
    return g
def le_b(pdf,cor=None):
    import pdfplumber
    g={}
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); tops=sorted({round(w["top"]) for w in ws})
        marc=[w for w in ws if w["text"]=="TIPO"]
        # bloco TIPO 01: da linha "TIPO 01" até a próxima "TIPO"
        ini=[w for w in marc if any(x["text"]=="01" and abs(x["top"]-w["top"])<2 for x in ws)]
        if not ini: continue
        y0=ini[0]["top"]; prox=[w["top"] for w in marc if w["top"]>y0+5]; y1=min(prox) if prox else 1e9
        # a linha "PROVA – TIPO 02" do bloco seguinte pode estar na mesma página
        linhas={}
        for w in sorted(ws,key=lambda w:w["top"]):
            if y0+5<w["top"]<y1-2:
                k=next((y for y in linhas if abs(y-w["top"])<4),None)
                linhas.setdefault(round(w["top"]) if k is None else k,[]).append(w)
        ys=sorted(linhas)
        for k,y in enumerate(ys):
            nums=[w for w in linhas[y] if re.fullmatch(r"\d{1,2}",w["text"])]
            if len(nums)<5: continue
            # linha de letras: a próxima (até 14 pt abaixo) com letras A-E soltas
            for y2 in ys[k+1:k+3]:
                lets=[w for w in linhas[y2] if re.fullmatch(r"[A-E]",w["text"])]
                if len(lets)>=len(nums)-0 and y2-y<30:
                    idi=None; txt=" ".join(w["text"] for w in linhas[y2]).upper()
                    if "INGL" in txt: idi="inglês"
                    elif "ESPANHOL" in txt: idi="espanhol"
                    for n in nums:
                        c=min(lets,key=lambda w:abs((w["x0"]+w["x1"])/2-(n["x0"]+n["x1"])/2)); g[(int(n["text"]),idi)]=c["text"]
                    break
    return g
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a=le(p); b=le_b(p); print(p,len(a),len(b),"iguais" if a==b else {k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})
        print("".join(f"{n}{i[0] if i else ''}{v} " for (n,i),v in sorted(a.items(),key=lambda x:(x[0][0],x[0][1] or ''))))

# UFT/COPESE: gabarito em tabelas "linha de numeros / linha de letras". Secoes: "PROVA MANHÃ"/"PROVA TARDE" (M/T), blocos de
# Língua Inglesa/Espanhola (numeros 17-24 repetidos; idioma), EaD ("LICENCIATURA EM MÚSICA" mus / "...QUÍMICA, FÍSICA..." qfbm)
# e Extravestibular 2026 (blocos b1, b2, ... na ordem do PDF). "Anulada" = anulada. Duas leituras: le (pdftotext) e le_b (pdfplumber).
# Devolve {secao: {(numero, idioma|None): letra|"anulada"}}
import re,subprocess
SEC={"P9309":"qfbm","P9310":"M","P9312":"T","P9313":"M","P9314":"T","P9316":"M","P9318":"T",
     "P9321":"b1","P9320":"b2","P9322":"b3","P9323":"b4"}   # 2026: b1 Exatas, b2 Biologicas, b3 Humanas, b4/b5 Letras (ver mutirao_uft/README)
LIXO=re.compile(r"Quest[õo]es\s*\(\d+\s*a\s*\d+\)\s*de|L[íi]ngua Estrangeira|\(Ingl[êe]s e Espanhol\),?|est[ãa]o abaixo|\d{1,2}\s+a\s+\d{1,2}|Quest[õo]es:|L[íi]ngua (Inglesa|Espanhola)")
def _letras(s): return re.findall(r"(?<![\wÀ-ú])(Anulada|[A-E])(?![\wÀ-ú])",s)
def _nums(s): return [int(x) for x in re.findall(r"(?<![\w])(\d{1,2})(?![\w])",s)]
def _monta(linhas):
    g={}; sec=None; bl=0; i=0; idi=None
    L=[re.sub(r"\s+"," ",l).strip() for l in linhas]
    while i<len(L):
        s=L[i]
        if re.search(r"PROVA MANH",s,re.I) and "Questões" not in s: sec="M"; idi=None
        elif re.search(r"PROVA TARDE",s,re.I): sec="T"; idi=None
        elif re.search(r"LICENCIATURA EM M[ÚU]SICA",s,re.I): sec="mus"
        elif re.search(r"LICENCIATURA EM QU[ÍI]MICA",s,re.I): sec="qfbm"
        if re.search(r"Prova para (os|o) curso",s): bl+=1
        r=LIXO.sub(" ",s)
        if not re.search(r"[A-Za-zÀ-ú]",r) and _nums(r):
            ns=_nums(r)
            rot=s+" "+(L[i+1] if i+1<len(L) else "")
            if re.search(r"(?i)L[íi]ngua Inglesa",rot) and ns==list(range(17,25)): idi="inglês"
            elif re.search(r"(?i)L[íi]ngua Espanhola",rot) and ns==list(range(17,25)): idi="espanhol"
            else: idi=None
            for j in range(i+1,min(i+4,len(L))):
                lt=_letras(LIXO.sub(" ",L[j]) if not re.match(r"(?i)^quest",L[j]) else re.sub(r"^Quest[õo]es:","",L[j]))
                if len(lt)==len(ns) and not re.search(r"\d\d",re.sub(r"\d{1,2}\s+a\s+\d{1,2}","",L[j])):
                    k=sec if sec in ("M","T","mus","qfbm") else f"b{bl}"
                    for n,l in zip(ns,lt): g.setdefault(k,{})[(n,idi if 17<=n<=24 and k in("M","T") and idi else None)]=("anulada" if l=="Anulada" else l)
                    i=j; break
        i+=1
    return g
def _txt(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.splitlines()
def _txt_b(pdf):
    import pdfplumber
    L=[]
    for pg in pdfplumber.open(pdf).pages:
        rows=[]
        for w in sorted(pg.extract_words(),key=lambda w:w["top"]):
            if rows and abs(w["top"]-rows[-1][0])<=3.5: rows[-1][1].append(w)
            else: rows.append([w["top"],[w]])
        for _,ws in rows: L.append(" ".join(w["text"] for w in sorted(ws,key=lambda w:w["x0"])))
    return L
def le(pdf,cor=None,pid=None): 
    g=_monta(_txt(pdf)); return g.get(SEC[pid],{}) if pid else g
def le_b(pdf,cor=None,pid=None):
    g=_monta(_txt_b(pdf)); return g.get(SEC[pid],{}) if pid else g
if __name__=="__main__":
    import sys
    for f in sys.argv[1:]:
        a=_monta(_txt(f)); b=_monta(_txt_b(f)); print(f,a==b,{k:len(v) for k,v in a.items()},{k:len(v) for k,v in b.items()})

#!/usr/bin/env python3
# UNIFAL-MG (CEBRASPE): le o PDF por COLUNA (pdftotext -layout recortado) e separa, por "Questão N": enunciado, alternativas A-E e o
# "resto" (texto que vem depois da alternativa E: titulo de secao e TEXTO-BASE da(s) questao(oes) seguinte(s)). O texto antes da Questão 1 = "pre".
# A coluna e' lida na ordem do caderno (pagina a pagina, coluna esquerda e direita). Linhas de rodape/cabecalho sao descartadas.
import re,subprocess,json,sys
R="/home/user/extracaoquestoes"
def colunas(pdf):
    n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1)); L=[]
    for pg in range(1,n+1):
        info=subprocess.run(["pdfinfo","-f",str(pg),"-l",str(pg),pdf],capture_output=True,text=True).stdout
        m=re.search(r"Page\s+%d size:\s+([\d.]+) x ([\d.]+)"%pg,info); W,H=float(m.group(1)),float(m.group(2))
        for c,x in enumerate((0,W/2)):
            t=subprocess.run(["pdftotext","-layout","-f",str(pg),"-l",str(pg),"-x",str(int(x)),"-y","0","-W",str(int(W/2)),"-H",str(int(H)),pdf,"-"],capture_output=True,text=True).stdout
            ls=t.split("\n"); ind=[len(x)-len(x.lstrip()) for x in ls if re.match(r"\s*[A-E]\s+\S",x) and len(x.strip())>=8]; base=min(ind) if len(ind)>=3 else 0   # recuo comum da coluna (a coluna da direita comeca ~2 espacos adiante)
            for s in [x[base:] if len(x)-len(x.lstrip())>=base else x.lstrip() for x in ls]:
                if re.fullmatch(r"\s*<UNIFAL.*>\s*",s) or re.match(r"\s*CEBRASPE – UNIFAL",s) or s.strip()=="Espaço livre": continue
                L.append((pg,c+1,s.rstrip()))
    return L
def parse(pdf):
    L=colunas(pdf); hdr=[i for i,(_,_,s) in enumerate(L) if re.fullmatch(r"\s{3,}Quest[ãa]o\s*\d+",s) or re.fullmatch(r"\s*Quest[ãa]o\s*\d+\s*",s) and s.startswith(" ")]
    # cabecalho "Questão N" aparece indentado; no 1o da coluna pode vir colado ao fim do cabecalho da prova ("ONHECIMENTOS -Questão 2")
    hdr=[i for i,(_,_,s) in enumerate(L) if re.search(r"(?:^|\s|-)Quest[ãa]o\s*(\d+)\s*$",s) and len(s.strip())<40]
    out={"pre":[s for _,_,s in L[:hdr[0]]],"qs":[]}
    for k,i in enumerate(hdr):
        j=hdr[k+1] if k+1<len(hdr) else len(L); num=int(re.search(r"Quest[ãa]o\s*(\d+)\s*$",L[i][2]).group(1))
        pre_h=re.sub(r"\s*-?\s*Quest[ãa]o\s*\d+\s*$","",L[i][2]).strip()
        body=[s for _,_,s in L[i+1:j]]
        # enunciado ate a primeira alternativa "A " (em coluna 0) que vem depois de uma linha vazia; depois alternativas B..E em sequencia
        a0=None
        def seq(x):   # A, B, C, D, E em sequencia, cada uma a poucas linhas da anterior
            p=x
            for L_ in "BCDE":
                nx=[y for y in range(p+1,min(p+6,len(body))) if re.match(L_+r"\s+\S",body[y])]
                if not nx: return False
                p=nx[0]
            return True
        for x,s in enumerate(body):
            if re.match(r"A\s+\S",s) and seq(x): a0=x   # a ULTIMA candidata (o enunciado pode comecar com "A ...")
        if a0 is None: out["qs"].append({"n":num,"pg":L[i][0],"stem":"\n".join(body).strip(),"alts":{},"rest":[],"pre_h":pre_h}); continue
        stem=[s for s in body[:a0]]; alts={}; cur=None; rest=[]; x=a0
        while x<len(body):
            s=body[x]; m=re.match(r"([A-E])\s+(\S.*)",s)
            if m and (cur is None and m.group(1)=="A" or cur and ord(m.group(1))==ord(cur)+1): cur=m.group(1); alts[cur]=m.group(2).strip(); x+=1; continue
            if cur and re.match(r"\s{1,4}\S",s) and not re.match(r"\s{5,}",s): alts[cur]+=" "+s.strip(); x+=1; continue
            if cur and not s.strip() and cur!="E": x+=1; continue
            break
        rest=body[x:]
        out["qs"].append({"n":num,"pg":L[i][0],"stem":"\n".join(stem).strip(),"alts":alts,"rest":rest,"pre_h":pre_h})
    return out
if __name__=="__main__":
    d=parse(sys.argv[1]); print(len(d["qs"]),"questoes"); print("PRE:",d["pre"][:3])
    for q in d["qs"]:
        r=[s for s in q["rest"] if s.strip()]
        if r or len(q["alts"])!=5: print("Q",q["n"],"pg",q["pg"],"alts",len(q["alts"]),"| rest:",len(r),r[:2])

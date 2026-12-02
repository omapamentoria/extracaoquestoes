# UNIMONTES: le o layout do PDF e separa, para cada QUESTAO, o enunciado, as alternativas e o que vem DEPOIS da alternativa D
# (texto-base das questoes seguintes, cabecalhos de secao). Usado por 01_prepara.py.
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
QRX=re.compile(r"^\s*QUESTÃO\s+(\d+)\s*$")
SEC=re.compile(r"^\s*PROVA DE\s+(.+?)\s*$")
NUMD=re.compile(r"^\s*Questões numeradas de \d+ a \d+\s*$")
def parse(pdf):
    L=lib.linhas(pdf)
    ini=next(i for i,(p,l) in enumerate(L) if re.match(r"^\s*PROVA DE LÍNGUA PORTUGUESA\s*$",l))
    L=L[ini:]
    qi=[i for i,(p,l) in enumerate(L) if QRX.match(l)]
    # texto antes da primeira questao (apos o cabecalho da secao)
    segs=[]
    pre=[l for _,l in L[:qi[0]]]
    for k,i in enumerate(qi):
        j=qi[k+1] if k+1<len(qi) else len(L)
        S=[l for _,l in L[i+1:j]]; num=int(QRX.match(L[i][1]).group(1))
        # alternativas: ultimo A) seguido de B) C) D)
        idx={}
        for t,l in enumerate(S):
            m=re.match(r"^(\s*)([A-E])\)\s",l)
            if m: idx.setdefault(m.group(2),[]).append((t,len(m.group(1))))
        enun=S; alts=[]; gap=[]
        if "A" in idx and "D" in idx:
            a=max(t for t,_ in idx["A"]); 
            ds=[(t,ind) for t,ind in idx["D"] if t>a]
            if ds:
                d,ind=ds[0]
                e=d+1
                while e<len(S) and S[e].strip() and (len(S[e])-len(S[e].lstrip())>ind) and not re.match(r"^\s*(INSTRUÇÃO|Texto\s*\d|PROVA DE|Questões numeradas)",S[e]): e+=1
                enun=S[:a]; alts=S[a:e]; gap=S[e:]
        segs.append({"n":num,"enun":enun,"alts":alts,"gap":gap,"pagina":L[i][0]})
    return pre,segs

# Leitura do caderno FAMINAS (2 colunas) com pdftotext recortado por coluna: devolve o fluxo de linhas na ordem de leitura.
import subprocess,re
def col(pdf,pg,x,w):
    return subprocess.run(["pdftotext","-f",str(pg),"-l",str(pg),"-x",str(x),"-layout","-y","42","-W",str(w),"-H","745",pdf,"-"],capture_output=True,text=True).stdout.split("\n")
def fluxo(pdf,pags):
    L=[]
    for p in pags:
        for x,w in ((0,298),(298,297)):
            for l in col(pdf,p,x,w):
                L.append((p,l.rstrip()))
    return L

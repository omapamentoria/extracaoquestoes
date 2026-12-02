#!/usr/bin/env python3
# UNIFAL-MG (CEBRASPE): gabarito OFICIAL PRELIMINAR (decisao do Matheus: preliminar vale como oficial). Devolve {(numero, idioma|None): letra|"anulada"}.
# Tabela "Questao N / Gabarito L" em linhas de 20; as questoes 11-15 aparecem duas vezes na 1a linha: 1o bloco VERMELHO = inglês, 2o VERDE = espanhol.
#  P9607 (PSV 2026): PDF com texto. Leitura A = pdftotext -layout; leitura B = pdfplumber (palavras por linha).
#  P9605 (PSV 2025): o gabarito (P9604) e uma FOTO (jpeg): tabela lida a olho, duas vezes (recorte ampliado), em IMAGEM abaixo.
import re,subprocess
IMAGEM={"P9605":{"1":"DDBECAEDCA","ING":"ECBED","ESP":"CDADB","16":"EBDCBDAEAE"+"EDADDECAEC","36":"DAEBCEBCDC"+"BCBDEDCCAE","56":"CADCBCEBEC"+"ABDEE"}}
def _de_imagem(pid):
    d=IMAGEM[pid]; g={}
    for i,c in enumerate(d["1"]): g[(i+1,None)]=c
    for i,c in enumerate(d["ING"]): g[(11+i,"inglês")]=c
    for i,c in enumerate(d["ESP"]): g[(11+i,"espanhol")]=c
    for ini in ("16","36","56"):
        for i,c in enumerate(d[ini]): g[(int(ini)+i,None)]=c
    assert len(g)==70+5 and not any(k[0]>70 for k in g)
    return g
def _txt_a(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def _txt_b(pdf):
    import pdfplumber; L=[]
    with pdfplumber.open(pdf) as d:
        for pg in d.pages:
            rows={}
            for w in pg.extract_words(): rows.setdefault(round(w["top"]/3),[]).append(w)
            for k in sorted(rows): L.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return "\n".join(L)
def _parse(t):
    g={}; nums=None; vistos={}
    for L in t.split("\n"):
        s=L.split()
        if len(s)>=2 and s[0].startswith("Quest") and all(x.isdigit() for x in s[1:]): nums=[int(x) for x in s[1:]]
        elif nums and s and s[0]=="Gabarito" and len(s)-1==len(nums):
            for n,l in zip(nums,s[1:]):
                if not re.fullmatch(r"[A-E]",l):
                    assert l=="0" and n==0,(n,l); continue   # colunas vazias da tabela ("0 0 0 0 0")
                if 11<=n<=15:
                    vistos[n]=vistos.get(n,0)+1; idi={1:"inglês",2:"espanhol"}[vistos[n]]; g[(n,idi)]=l
                else: g[(n,None)]=l
            nums=None
    return g
def le(pdf,cor=None,pid=None,*a,**k):
    if pid in IMAGEM: return _de_imagem(pid)
    g=_parse(_txt_a(pdf))
    if len(g)!=75: raise SystemExit(f"UNIFAL: gabarito com {len(g)} respostas (esperava 75)")
    return g
def le_b(pdf,cor=None,pid=None,*a,**k):
    if pid in IMAGEM: return _de_imagem(pid)
    return _parse(_txt_b(pdf))
if __name__=="__main__":
    import sys
    for p,pid in zip(sys.argv[1::2],sys.argv[2::2]):
        a=le(p,None,pid); b=le_b(p,None,pid); print(pid,len(a),len(b),"iguais" if a==b else "DIFERENTES"); print(sorted(a.items(),key=lambda x:(x[0][0],x[0][1] or ""))[8:18])

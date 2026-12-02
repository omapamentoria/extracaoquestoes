#!/usr/bin/env python3
# UNITINS 2022 Medicina (P9663): o extrator embaralhou as colunas em varias questoes (3, 16, 17, 19, 21, 31, 33, 35, 37) e nao achou o cabecalho de 4, 18, 34 e 36.
# Aqui as questoes sao relidas coluna por coluna (_leitor.py: texto, sublinhado, fontes) e gravadas como "_novas" em _banco/transcricoes/P9663.json
# (injeta_transcritas.py, chamado pelo roda_lote, troca/insere a questao). Texto-base de 31 e 32 vira texto-base compartilhado (_tb). Idempotente.
import sys,json,re,os
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unitins"]
from _leitor import *
PID="P9663"; TP=f"{R}/_banco/transcricoes/{PID}.json"
J=json.load(open(TP)) if os.path.exists(TP) else {}
b=blocos(PID)
def q(n,pre="",troca=(),imagens=(),modelo=None,sem_tb=False,paginas=None,nota="relida coluna por coluna do PDF (o extrator embaralhou/perdeu o cabeçalho)"):
    ls,_=corta_base(b[n]); r=monta(ls); st=r["statement"]
    for a,c in troca:
        assert st.count(a)==1,(n,a,st.count(a)); st=st.replace(a,c)
    e={"modelo":modelo or n,"enunciado":pre+st,"alternativas":dict(r["alternativas"]),"fontes":r["fontes"],"apos_alternativas":"","imagens":list(imagens),"nota":nota}
    if sem_tb: e["sem_tb"]=True
    if paginas: e["paginas"]=paginas
    return e
N={}
N["3"]=q(3,troca=[("<u>\uf8ebπ</u> \uf8f6\n\nx(t) = 0,5cos\uf8ec t \uf8f7\n\n\uf8ed 2 \uf8f8","\\(x(t) = 0{,}5\\cos\\left(\\frac{\\pi}{2}\\,t\\right)\\)")],nota="fórmula do enunciado lida da imagem da página; texto relido coluna por coluna")
N["4"]=q(4,modelo=3,troca=[("2,45. 109 Hz","2,45 . 10<sup>9</sup> Hz")],paginas=[3],nota="o PDF imprime '2,45. 109 Hz' (expoente sem formatação); lido como 2,45 . 10^9 Hz (12,2 cm confere)")
N["5"]=q(5)
N["16"]=q(16); N["17"]=q(17); N["18"]=q(18,modelo=17,paginas=[9]); N["19"]=q(19); N["21"]=q(21)
N["31"]=q(31)
N["33"]=q(33); N["34"]=q(34,modelo=33,paginas=[18])
cart35={"id":1,"arquivo":"img/Q035_img1.png","pagina":18,"bbox":[295.7,430.1,555.6,683.7]}
N["35"]=q(35,pre="{{img:1}}\n\n",imagens=[cart35])
N["36"]=q(36,modelo=35,sem_tb=True,paginas=[19])
cart37={"id":1,"arquivo":"img/Q037_img2.png","pagina":19,"bbox":[295.2,424.8,556.6,607.0]}
N["37"]=q(37,pre="{{img:1}}\n\n",imagens=[cart37])
N["19"]["fontes"]=["MORITZ, Lilia. STARLING, Heloisa. Brasil: uma biografia. São Paulo: Cia. das Letras, 2018. p. 217-218 (adaptado)."]
J["_novas"]={**{k:v for k,v in J.get("_novas",{}).items() if k not in N},**N}
# texto-base de 31 e 32 ("Texto para responder as questões 31 e 32"): vem depois da alternativa E da questao 30
_,bl=corta_base(b[30]); rb=monta(bl)
ps=rb["statement"].split("\n\n"); assert ps[0].startswith("Texto para responder") and ps[2]=="{{fonte:1}}" and ps[-1]=="{{fonte:2}}"
corpo=ps[3:-1]
J["_tb"]={"31":{"texto":"**"+ps[0]+"**\n\n**"+ps[1]+"**\n\n"+rb["fontes"][0]+"\n\n"+"\n\n".join(corpo)+"\n\n{{fonte:1}}","fontes":[rb["fontes"][1]],"imagens":[],"paginas":[16],"questoes":["31","32"]}}
J["_liga_tb"]={"T1":[34]}
json.dump(J,open(TP,"w"),ensure_ascii=False,indent=1)
print(DUVIDAS)

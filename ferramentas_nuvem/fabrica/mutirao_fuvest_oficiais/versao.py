#!/usr/bin/env python3
# versao.py <PID prova> <PID resolucao> <PID gabarito> : descobre a versao (V/K/Q/X/Z) da prova pelo CONTEUDO:
# a resolucao (cursinho) traz a questao N com a letra; compara o texto da questao N da prova com o da resolucao
# e a letra da resolucao com cada coluna do gabarito oficial.
import sys,re,json,subprocess,difflib,collections
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem"); sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica")
from catalogo import CAT
R="/home/user/extracaoquestoes/"
pid,res,gab=sys.argv[1:4]
norm=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
q=json.load(open(R+f"_banco/questoes/FUVEST/{CAT[pid]['ano']}/{pid}/questoes.json")); P={x["numero"]:norm(x["enunciado"])[:160] for x in q}
t=subprocess.run(["pdftotext","-layout",R+CAT[res]["caminho"],"-"],capture_output=True,text=True).stdout
blocos=re.split(r"(?m)^\s*(\d{1,2})\s{4,}([A-E])\s*$",t)   # [pre, n, letra, texto, n, letra, texto...]
Rs={}
for i in range(1,len(blocos)-2,3):
    n=int(blocos[i]); 
    if n not in Rs: Rs[n]=(blocos[i+1],norm(blocos[i+2])[:160])
tx=subprocess.run(["pdftotext","-layout",R+CAT[gab]["caminho"],"-"],capture_output=True,text=True).stdout
cols=collections.defaultdict(dict)
for v,n,l in re.findall(r"\b([VKQXZ])\s*(\d{1,2})\s*[-‐–]\s*([A-E*])",tx): cols[v][int(n)]=l
ok=0;tot=0;score=collections.Counter()
for n,(l,txt) in sorted(Rs.items()):
    if n in P and P[n]:
        r=difflib.SequenceMatcher(None,P[n],txt).ratio()
        tot+=1; ok+=r>0.6
        if r>0.6:
            for v,c in cols.items():
                if c.get(n)==l: score[v]+=1
print(pid,"questoes da resolucao:",len(Rs),"texto igual ao da prova:",ok,"de",tot,"| letras da resolucao = coluna:",dict(score))

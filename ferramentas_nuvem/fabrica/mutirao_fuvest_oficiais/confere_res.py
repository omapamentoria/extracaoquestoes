#!/usr/bin/env python3
# confere_res.py <PID prova> <PID resolucao>: para cada pendente do lote, compara enunciado+alternativas com o texto da resolucao (leitura independente)
# imprime a semelhanca e as diferencas curtas; semelhanca >= LIM => candidata a "conferida"
import sys,re,json,subprocess,difflib,glob,os
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/enem")
from catalogo import CAT
R="/home/user/extracaoquestoes/"; pid,res=sys.argv[1:3]; LIM=float(sys.argv[3]) if len(sys.argv)>3 else 0.97
def canon(s):
    s=re.sub(r"<su[bp]>|</su[bp]>|\\\(|\\\)|\*|_|\{\{[^}]*\}\}|\\frac|\\sqrt|\\text|[{}\\^]","",s)
    s=s.replace("−","-").replace("–","-").replace("—","-").replace("’","'").replace("“",'"').replace("”",'"').replace("\u00ad","")
    s=re.sub(r"\s+","",s).lower()
    return s
t=subprocess.run(["pdftotext","-layout",R+CAT[res]["caminho"],"-"],capture_output=True,text=True).stdout
bl=re.split(r"(?m)^\s*(\d{1,2})\s{4,}([A-E])\s*$",t); Rs={}
for i in range(1,len(bl)-2,3):
    n=int(bl[i])
    if n not in Rs: Rs[n]=bl[i+2]
out={}
for f in sorted(glob.glob(R+f"_banco/pendentes/oficiais_fuvest/{pid}-Q*.json")):
    d=json.load(open(f)); n=int(f.split("-Q")[1][:3])
    txt=d["statement"]+" "+" ".join(a["texto"] for a in d["alternativas"])+" "+(d.get("apos_alternativas") or "")
    a=canon(txt); r=canon(Rs.get(n,"")); 
    # a resolucao traz o enunciado + alternativas + a explicacao: compara com o inicio (tamanho de a)
    best=0
    if r:
        sm=difflib.SequenceMatcher(None,a,r[:int(len(a)*1.15)+40],autojunk=False); best=sm.ratio()
        ops=[(tag,a[i1:i2][:25],r[j1:j2][:25]) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!="equal"][:4]
    else: ops=[]
    tipos=[m["tipo"] for m in d["motivos"]]
    print(f"Q{n:03d} {best:.3f} {sorted(set(tipos))} {ops if best<LIM else ''}")

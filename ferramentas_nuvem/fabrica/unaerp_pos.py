#!/usr/bin/env python3
# UNAERP: pos-processamento do banco_parte_116.json (roda DEPOIS do roda_lote.py).
# O extrator deixa texto em italico quebrado linha a linha ("*linha 1* *linha 2*") e hifen de fim de linha dentro do italico
# ("pro-* *duzir"), que escapa da juncao de hifen. Aqui: junta as linhas e decide o hifen pelo mesmo vocabulario do extrator
# (junto mais frequente que com hifen = junta; senao mantem; empate/desconhecido = junta, so 'sancionando' e 'amputacao').
import json,gzip,re,collections,sys
R="/home/user/extracaoquestoes"; P=sys.argv[1]
V=collections.Counter(json.load(gzip.open(R+"/_banco/vocab.json.gz","rt")))
RHIF=re.compile(r"([A-Za-zÀ-ÿ]+)-(?<!\*)\* \*([a-zà-ú]+)")
def hif(m):
    a,b=m.group(1),m.group(2); j=V.get((a+b).lower(),0); h=V.get((a+"-"+b).lower(),0)
    return (a+"-"+b) if h>j else (a+b)
def fix(t):
    if not t: return t
    t=RHIF.sub(hif,t)
    t=re.sub(r"\*\*(\d+)\*{5}\.\*{3} ",r"**\1.** ",t)                       # marcador de lista "1." em negrito
    t=re.sub(r"\*{4}\.\*{3} \*",". ",t)                                       # ponto solto em negrito-italico entre frases
    t=re.sub(r"(?<=[A-Za-zÀ-ÿ,])\*\n\n\*(?=[a-zà-ú])"," ",t)                     # paragrafo partido no meio da frase (italico)
    t=re.sub(r"(?<=[a-zà-ú])- (?=[A-ZÀ-Ú])","-",t)                              # "Centro- Oeste"
    return re.sub(r"(?<!\*)\* \*(?!\*)"," ",t)
d=json.load(open(P)); n=0
for q in d:
    for c in ("statement","apos_alternativas"):
        o=q.get(c); 
        if o: q[c]=fix(o); n+=(q[c]!=o)
    q["fontes"]=[re.sub(r"<(https?://[^>]*)>",lambda m:"<"+re.sub(r"\s+","",m.group(1))+">",f) for f in q.get("fontes",[])]   # endereco quebrado em duas linhas no PDF
    for a in q["alternativas"]:
        o=a["texto"]; a["texto"]=fix(o); n+=(a["texto"]!=o)
json.dump(d,open(P,"w"),ensure_ascii=False,indent=1); print("campos alterados:",n)

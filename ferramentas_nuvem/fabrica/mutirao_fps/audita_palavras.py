#!/usr/bin/env python3
# Compara cada questao publicada de uma prova com o texto do PDF original (pdftotext): acha palavras perdidas/trocadas pela extracao.
# Uso: audita_palavras.py <pasta banco> "<prova_completa ou PID, ex. P13661>" <pdf relativo a DRIVE NOVO/FPS> [numero ...]
import sys,json,glob,re,subprocess
banco,prova,pdf=sys.argv[1:4]; so=set(map(int,sys.argv[4:]))
P="/home/user/extracaoquestoes/DRIVE NOVO/FPS/"+pdf
txt=subprocess.check_output(["pdftotext",P,"-"]).decode()
tok=lambda t:re.findall(r"[\wÀ-ÿ]+",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|\\\(|\\\)|\\[a-z]+","",t).lower())
T=tok(txt); G={tuple(T[i:i+4]) for i in range(len(T)-3)}
Q=[]
for f in glob.glob(banco+"/final/partes/*.json"): Q+=[q for q in json.load(open(f)) if q.get("prova_completa")==prova or str(q.get("origem_texto","")).startswith(prova)]
Q.sort(key=lambda q:q.get("prova_completa_ordem") or int(q["origem_texto"][-3:]))
for q in Q:
    n=q.get("prova_completa_ordem") or int(q["origem_texto"][-3:])
    if so and n not in so: continue
    miss=[]
    for t in [q["statement"]]+[a["texto"] for a in q["alternativas"]]:
        w=tok(t)
        for i in range(len(w)-3):
            if tuple(w[i:i+4]) not in G: miss.append(" ".join(w[i:i+4]))
    if miss: print(n,len(miss),"|",miss[:3])

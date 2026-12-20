#!/usr/bin/env python3
# Acha palavras PERDIDAS pela extracao: par de palavras consecutivas da questao que no PDF tem uma palavra no meio.
# Uso: audita_perdidas.py <pasta banco> <prova_completa ou PID> <pdf relativo a DRIVE NOVO/FPS> [numero ...]
import sys,json,glob,re,subprocess,collections
banco,prova,pdf=sys.argv[1:4]; so=set(map(int,sys.argv[4:]))
txt=subprocess.check_output(["pdftotext","/home/user/extracaoquestoes/DRIVE NOVO/FPS/"+pdf,"-"]).decode()
tok=lambda t:re.findall(r"[\wÀ-ÿ]+",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|\\\(|\\\)","",t).lower())
T=tok(txt); bi={(T[i],T[i+1]) for i in range(len(T)-1)}; gap=collections.defaultdict(set)
for i in range(len(T)-2): gap[(T[i],T[i+2])].add(T[i+1])
Q=[]
for f in glob.glob(banco+"/final/partes/*.json"): Q+=[q for q in json.load(open(f)) if q.get("prova_completa")==prova or str(q.get("origem_texto","")).startswith(prova)]
num=lambda q:int(q.get("prova_completa_ordem") or re.search(r"-Q(\d+)",q["origem_texto"]).group(1))
for q in sorted(Q,key=lambda q:(num(q),q["origem_texto"])):
    if so and num(q) not in so: continue
    out=[]
    for t in [q["statement"]]+[a["texto"] for a in q["alternativas"]]:
        w=tok(t)
        for i in range(len(w)-1):
            if (w[i],w[i+1]) not in bi and (w[i],w[i+1]) in gap and len(gap[(w[i],w[i+1])])<=2: out.append(f"{w[i]} [{'|'.join(gap[(w[i],w[i+1])])}] {w[i+1]}")
    if out: print(num(q),q["origem_texto"][-4:] if q["origem_texto"][-3:] in ("ESP","ING") else "",out[:6])

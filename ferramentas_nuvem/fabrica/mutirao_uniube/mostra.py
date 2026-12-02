#!/usr/bin/env python3
# mostra.py PUNIxx n [n ...]  -> mostra a questão como ela está (enunciado já com o texto-base, alternativas, fontes e imagens com posição na página)
import json,sys,os,glob
R="/home/user/extracaoquestoes"; P={"PUNI21":"2021","PUNI22":"2021","PUNI23":"2022","PUNI24":"2022","PUNI25":"2025"}
p=sys.argv[1]; pub={x['origem_texto']:x for x in json.load(open("/home/user/banco-de-questoes/final/partes/banco_parte_118.json"))}
qs={q['numero']:q for q in json.load(open(f"{R}/_banco/questoes/Uniube/{P[p]}/{p}/questoes.json"))}
for n in map(int,sys.argv[2:]):
    o=f"{p}-Q{n:03d}"; f=f"{R}/_banco/pendentes/uniube/{o}.json"
    if os.path.exists(f): d=json.load(open(f)); st,al,ap,fo=d['statement'],[(a['letra'],a['texto']) for a in d['alternativas']],d['apos_alternativas'],d.get('fontes')
    elif o in pub: d=pub[o]; st,al,ap,fo=d['statement'],[(a['letra'],a['texto']) for a in d['alternativas']],d['apos_alternativas'],d.get('fontes')
    else: print(o,"NÃO ESTÁ NEM NOS PENDENTES NEM NOS PUBLICADOS"); continue
    q=qs[n]; print("=====",o,"gabarito",q.get('gabarito'),"| página(s) do PDF recortado:",q['paginas'])
    print("IMAGENS (n: bbox em pontos x0,y0,x1,y1):",[(i['id'],[round(v) for v in i['bbox']]) for i in q['imagens']])
    print("STATEMENT:\n"+st); print("FONTES:",fo)
    for L,t in al: print(f"  ({L}) {t}")
    if ap: print("APOS_ALTERNATIVAS:",ap)

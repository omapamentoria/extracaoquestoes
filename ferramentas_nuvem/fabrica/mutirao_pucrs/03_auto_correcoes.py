#!/usr/bin/env python3
# Correcoes automaticas dos pendentes "texto depois das alternativas" que so tem numero de pagina, underscores, titulo de secao ou faixa de cabecalho.
# Uso: 03_auto_correcoes.py <lote> ; mostra o que sobrou (hifen, outros) para ver a mao.
import json,glob,re,sys
R="/home/user/extracaoquestoes"; L=sys.argv[1]
F=f"{R}/ferramentas_nuvem/fabrica/correcoes/{L}.json"
import os
C=json.load(open(F)) if os.path.exists(F) else {}
resto=[]; n=0
for f in sorted(glob.glob(f"{R}/_banco/pendentes/{L}/*.json")):
    d=json.load(open(f)); o=d["origem"]; t=d["motivos"][0]["tipo"]
    if o in C: continue
    if t=="texto depois das alternativas":
        a=d["apos_alternativas"].strip()
        if re.fullmatch(r"(\d{1,3}|_{10,}|\*\*[A-ZÁÀÂÃÉÊÍÓÔÕÚÇ ,.&-]{3,}\*\*|\s)+",a):
            C[o]={"motivo":"texto depois das alternativas era só número de página, linha de underscores ou título de seção (cabeçalho do caderno); removido","apos_alternativas":""}; n+=1
        elif re.fullmatch(r"(\d{1,3}\s*)?\{\{img:1\}\}",a) and len(d.get("imagens",[]))==1:
            C[o]={"motivo":"texto depois das alternativas era só número de página e imagem de cabeçalho (faixa de título); removidos","apos_alternativas":"","remove_imagens":[1]}; n+=1
        else: resto.append((o,t,a[:90]))
    else: resto.append((o,t,d["motivos"][0]["texto"][:90]))
json.dump(C,open(F,"w"),ensure_ascii=False,indent=1); print("auto:",n,"restam:",len(resto))
for r in resto: print(r)

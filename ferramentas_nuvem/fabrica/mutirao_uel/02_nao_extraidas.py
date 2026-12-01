#!/usr/bin/env python3
# Passa as "não extraídas" transcritas pelo mutirão (correcoes/uel.json, statement_sub ALL + alternativas + imagens_extra)
# para _banco/transcricoes/<PID>.json "_novas" (lido por injeta_transcritas.py) e tira a correção do uel.json.
import json,glob,re,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/uel.json'; C=json.load(open(CF)); n=0
for f in glob.glob(R+'/_banco/pendentes/uel/*.json'):
    d=json.load(open(f)); o=d['origem']
    if d['motivos'][0]['tipo']!='não extraída' or o not in C: continue
    v=C[o]; pid,num=o.split('-Q'); num=int(num)
    tp=f'{R}/_banco/transcricoes/{pid}.json'; J=json.load(open(tp)) if os.path.exists(tp) else {}
    ex=[x for x in v.get('imagens_extra',[])]
    J.setdefault('_novas',{})[str(num)]={'modelo':num-1 if num>1 else num+1,'enunciado':re.sub(r'\{\{imgx:(\d+)\}\}',r'{{img:\1}}',v['statement_sub'][0][1]),
        'alternativas':v['alternativas'],'fontes':[],'apos_alternativas':v.get('apos_alternativas',''),
        'imagens':[{'id':i,'arquivo':p} for i,p in enumerate(ex,1)],'nota':v['motivo'][:150]}
    os.makedirs(os.path.dirname(tp),exist_ok=True); json.dump(J,open(tp,'w'),ensure_ascii=False,indent=1)
    del C[o]; n+=1
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print(n,'transferidas')

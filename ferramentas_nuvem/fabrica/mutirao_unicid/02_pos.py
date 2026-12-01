# Depois do roda_lote --lote unicid: (1) aplica correcoes/unicid_classif.txt na parte 71 (o publica.py não regrava questões já publicadas);
# (2) notas explicativas de gabarito (nota_revisao é número ou vazio: nunca texto).
import json,glob,re
B='/home/user/bq/final/partes'; R='/home/user/extracaoquestoes'
mapa={}
for l in open(R+'/unificacao/classif/taxonomia.txt'):
    pass
ar=ma=None; ass={}
for l in open(R+'/unificacao/classif/taxonomia.txt'):
    m=re.match(r'# ÁREA (\w+)',l)
    if m: ar=m.group(1)
    m=re.match(r'## MATÉRIA (\w+)',l)
    if m: ma=m.group(1)
    m=re.match(r'(A\d{3}-\d\d)\s',l)
    if m: mapa[m.group(1)]=(ar,ma,m.group(1)[:4])
fp=B+'/banco_parte_71.json'; qs=json.load(open(fp)); por={q['origem_texto']:q for q in qs}; n=0
for l in open(R+'/ferramentas_nuvem/fabrica/correcoes/unicid_classif.txt'):
    if l.strip() and not l.startswith('#'):
        o,s=l.split(); q=por[o]; assert s in mapa,s
        if q['subassunto_codigo']!=s: q['area_codigo'],q['materia_codigo'],q['assunto_codigo']=mapa[s]; q['subassunto_codigo']=s; n+=1
for q in qs: assert q['subassunto_codigo'] in mapa and mapa[q['subassunto_codigo']][1]==q['materia_codigo'] and mapa[q['subassunto_codigo']][0]==q['area_codigo'],q['origem_texto']
json.dump(qs,open(fp,'w'),ensure_ascii=False,indent=1); print('classif trocadas',n,'de',len(qs))

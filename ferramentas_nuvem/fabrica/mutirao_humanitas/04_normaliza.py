# Nas correções escritas pelos scripts 02/03, "\n" nos textos de SUBSTITUIÇÃO tem de ser quebra de linha de verdade (nos regex continua "\n"). Idempotente.
import json
F='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/humanitas.json'; C=json.load(open(F)); n=0
for k,v in C.items():
    if not isinstance(v,dict) or k.startswith('_'): continue
    for campo in ('statement_sub','texto_sub'):
        for par in v.get(campo,[]):
            if '\\n' in par[1]: par[1]=par[1].replace('\\n','\n'); n+=1
    for L,par in v.get('alt_sub',{}).items():
        if '\\n' in par[1]: par[1]=par[1].replace('\\n','\n'); n+=1
json.dump(C,open(F,'w'),ensure_ascii=False,indent=1); print('normalizados',n)

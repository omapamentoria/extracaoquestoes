# Junta manual.json + parciais/*.json (um por ajudante) em correcoes/unisa.json. Idempotente. Rodar antes do roda_lote.
import json,glob,os
B=os.path.dirname(os.path.abspath(__file__)); out=json.load(open(B+'/manual.json')); out.setdefault('_fora',{})
for f in sorted(glob.glob(B+'/parciais/*.json')):
    for k,v in json.load(open(f)).items():
        if k=='_fora': out['_fora'].update(v)
        else: out[k]=v
for k in list(out['_fora']):
    if k in out: del out['_fora'][k]
json.dump(out,open(B+'/../correcoes/unisa.json','w'),ensure_ascii=False,indent=1); print(len(out),'entradas;',len(out['_fora']),'fora')

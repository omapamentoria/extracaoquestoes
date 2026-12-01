# Junta as correções da 2ª conferência (lacunas, parágrafos cortados, capitulares) em correcoes/fameca.json, ACRESCENTANDO os subs depois dos já existentes.
# Uso: 03_junta_correcoes2.py <base.json> <parcial.json>...   (parte sempre da base: não é idempotente sobre o resultado)
import json,sys
base=json.load(open(sys.argv[1])); out=base
def pares(x): return x if (x and isinstance(x[0],list)) else [x]
for f in sys.argv[2:]:
    for k,v in json.load(open(f)).items():
        if k=='_ok' or k=='_duvida': continue
        e=out.setdefault(k,{}); 
        if 'motivo' in e: e['motivo']+=' | 2ª conferência: '+v['motivo']
        else: e['motivo']=v['motivo']
        if v.get('statement_sub'): e['statement_sub']=e.get('statement_sub',[])+v['statement_sub']
        for L,s in v.get('alt_sub',{}).items():
            a=e.setdefault('alt_sub',{}); a[L]=(pares(a[L]) if L in a else [])+pares(s)
        for kk in v:
            if kk not in('motivo','statement_sub','alt_sub'): e[kk]=v[kk]
json.dump(out,open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/fameca.json','w'),ensure_ascii=False,indent=1)
print(len(out))

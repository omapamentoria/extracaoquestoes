# Junta parciais/*.json em correcoes/facisb.json (por origem; campos de lista somam; motivo soma). Idempotente: parte de correcoes_base (hífens+manuais) se existir.
import json,glob,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/facisb.json'; BASE=R+'/ferramentas_nuvem/fabrica/mutirao_facisb/base.json'
if not os.path.exists(BASE): json.dump(json.load(open(CF)),open(BASE,'w'),ensure_ascii=False,indent=1)
c=json.load(open(BASE)); n=0
for f in sorted(glob.glob(os.path.dirname(BASE)+'/parciais/*.json')):
    for k,v in json.load(open(f)).items():
        if k=='_texto_base_seguinte': c.setdefault(k,{}).update(v); continue
        if k.startswith('_'): c.setdefault(k,{}).update(v); continue
        e=c.setdefault(k,{})
        for kk,vv in v.items():
            if kk=='motivo': e['motivo']=(e['motivo']+'; ' if e.get('motivo') and vv not in e['motivo'] else '')+vv if vv not in e.get('motivo','') else e['motivo']
            elif isinstance(vv,list) and isinstance(e.get(kk),list): e[kk]=e[kk]+[x for x in vv if x not in e[kk]]
            elif isinstance(vv,dict) and isinstance(e.get(kk),dict): e[kk].update(vv)
            else: e[kk]=vv
        n+=1
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1); print('entradas juntadas',n)

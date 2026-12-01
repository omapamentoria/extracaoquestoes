# Junta as correcoes feitas a mao (lidas no recorte da pagina) em correcoes/ufpel.json: correcoes/ufpel_manual/*.json (um arquivo por mutirao).
import json,glob,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/ufpel.json'
c=json.load(open(CF)) if os.path.exists(CF) else {}
for f in sorted(glob.glob(R+'/ferramentas_nuvem/fabrica/correcoes/ufpel_manual/*.json')):
    for k,v in json.load(open(f)).items():
        if k.startswith('_'): c.setdefault(k,{}).update(v)
        else:
            e=c.setdefault(k,{}); mot=e.get('motivo'); e.update(v)
            if mot and v.get('motivo') and mot!=v['motivo']: e['motivo']=mot+'; '+v['motivo']
            for ks in ('statement_sub','texto_sub'):
                if ks in v and e.get(ks) is not v[ks]: pass
# ajustes finais (marcadores de imagem que as correcoes manuais tiraram do texto)
c['P8834-Q004']['remove_imagens']=[1,2]; c['P8844-Q026']['remove_imagens']=[1]
a=c['P8852-Q011']['statement_sub'][0]
if not a[1].startswith('{{img:1}}'): a[1]='{{img:1}}\n\n'+a[1]
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1); print('manuais juntadas:',len(c))

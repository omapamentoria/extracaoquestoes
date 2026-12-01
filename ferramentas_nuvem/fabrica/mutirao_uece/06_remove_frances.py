# Decisão do Matheus (01/12/2026): a plataforma só aceita idioma "inglês" e "espanhol". Tira as questões com idioma "francês" do parte publicado
# (e as imagens delas que ninguém mais usa). Rodar DEPOIS do roda_lote em todo bloco UECE. Uso: 06_remove_frances.py <banco_parte_55.json> <pasta imagens>
import json,sys,os,re
f,imgd=sys.argv[1:3]; raw=open(f).read(); L=json.loads(raw)
fr=[q for q in L if q.get('idioma')=='francês']; keep=[q for q in L if q.get('idioma')!='francês']
usadas={os.path.basename(str(i)) for q in keep for i in (json.loads(q['imagens'].replace("'",'"')) if isinstance(q['imagens'],str) else q['imagens'])}
rem=0
for q in fr:
    for i in (q['imagens'] if isinstance(q['imagens'],list) else []):
        p=os.path.join(imgd,os.path.basename(str(i)))
        if os.path.basename(p) not in usadas and os.path.exists(p): os.remove(p); rem+=1
json.dump(keep,open(f,'w'),ensure_ascii=False,indent=None if raw.count('\n')<=1 else 1)
print('francês removido:',len(fr),'questões;',rem,'imagens; sobram',len(keep))

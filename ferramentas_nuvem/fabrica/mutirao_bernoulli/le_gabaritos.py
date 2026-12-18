#!/usr/bin/env python3
# Le todas as folhas de gabarito dos simulados Bernoulli (provas B e C) e grava _banco/fabrica/bernoulli/gabaritos.json
#  {PID_prova: {"gab_pid":..., "cab": [...], "folhas": {"None"|"inglês"|"espanhol": {num: letra}}, "avisos": [...]}}
import sys,csv,json,re,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import gab_bernoulli as g, pymupdf
rows=[x for x in csv.DictReader(open(R+'/_banco/pesquisa_drive_antigo/provas_drive_antigo.csv',encoding='utf-8-sig')) if x['tipo']=='simulado' and 'ernoulli' in x['banca']+x['inst']+x['grupo'] and x['cat'] in 'BC']
out={}
for r in rows:
    pid=r['pid']; c=CAT[pid]; cand=[]
    for k in('gabarito_ids','resolucao_ids'):
        for p in (c.get(k) or '').split(): cand.append((k[:3],p))
    d=dict(prova=pid,ano=r['ano'],dia=r['dia'],cands=[])
    for tipo,p in cand:
        f=CAT[p]['caminho']
        if not os.path.exists(f): d['cands'].append(dict(pid=p,tipo=tipo,erro='sem arquivo')); continue
        try:
            res,info=g.le(f)
            pg=pymupdf.open(f)[0].get_text().replace('\n',' ')
        except Exception as e: d['cands'].append(dict(pid=p,tipo=tipo,erro=str(e))); continue
        cab=re.findall(r"(?:SIMULADO|VOLUME|PROVA|ENEM|20\d\d)[^-]{0,40}",pg)[:1]
        d['cands'].append(dict(pid=p,tipo=tipo,cab=pg[:160] if 'VOLUME' in pg else pg[:160],info=info,
            folhas={f"{k[0]}|{k[1]}":v for k,v in res.items()}))
    out[pid]=d
os.makedirs(R+'/_banco/fabrica/bernoulli',exist_ok=True)
json.dump(out,open(R+'/_banco/fabrica/bernoulli/gabaritos.json','w'),ensure_ascii=False)
print(len(out))

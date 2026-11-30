# P6265 (FCM-MG 2023/1 Odontologia). Idempotente.
# 1) cartum da Q10 estava como figura da Q9 (p.8): vai para o texto-base T3 (sem a caixa "Para responder à questão 10...")
# 2) T4/T5 eram só cabeçalhos de seção (BIOLOGIA / QUÍMICA): removidos
# 3) T6 (texto de inglês) ligado às Q41-45; cabeçalho de seção tirado
# 4) Q11 asteriscos soltos; Q4 alt A quebra de linha; Q32 alt C "3O4" (letra O no lugar do zero no PDF) -> 304
import json,os,re
from PIL import Image
D='/home/user/extracaoquestoes/_banco/questoes/FCM-MG/2023/P6265'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json'))
por={q['numero']:q for q in qs}; tb={t['id']:t for t in tbs}
# 1
q9=por[9]
if q9['imagens']:
    im=Image.open(D+'/img/Q009_img1.png').convert('RGB'); im.crop((0,100,im.width,im.height)).save(D+'/img/T3_img1.png')
    t3=tb['P6265-T3']; t3['imagens']=[{'id':1,'arquivo':'img/T3_img1.png','pagina':8,'bbox':q9['imagens'][0]['bbox']}]
    t3['texto']='Para responder à questão **10**, leia o cartum a seguir.\n\n{{img:1}}\n\n{{fonte:1}}'
    q9['imagens']=[]; q9['enunciado']=re.sub(r'\n*\{\{img:1\}\}\s*$','',q9['enunciado']).rstrip()
# 2
tbs=[t for t in tbs if t['id'] not in('P6265-T4','P6265-T5')]
for n in(16,31):
    q=por[n]; q['textos_base_ids']=[]; q['texto_base_id']=None
# 3
t6=[t for t in tbs if t['id']=='P6265-T6'][0]
t6['texto']=re.sub(r'\A\*\*INGLÊS\*\* – QUESTÕES DE 41 A 45\n\n','',t6['texto'])
t6['questoes']=[f'P6265-Q{n:03d}' for n in range(41,46)]; t6['faixa_questoes']=[41,45]
for n in range(41,46): por[n]['textos_base_ids']=['P6265-T6']; por[n]['texto_base_id']='P6265-T6'
# 4
q=por[11]; q['enunciado']=q['enunciado'].replace('Libertinagem**,','**Libertinagem**,',1) if q['enunciado'].startswith('Libertinagem**') else q['enunciado']
for a in por[4]['alternativas']: a['texto']=re.sub(r'\s*\n+\s*—',' —',a['texto'])
for a in por[32]['alternativas']: a['texto']=a['texto'].replace('3O4','304')
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
print('ok')

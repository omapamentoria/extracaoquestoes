# P7449: o texto-base "Os ratos" (questões 6 a 8) ficou partido em dois: cabeçalho num "texto não ligado" e o resto no T3. Junta. Idempotente.
import json
D='/home/user/extracaoquestoes/_banco/questoes/Unisa (Santo Amaro)/2023/P7449/'
tbs=json.load(open(D+'textos_base.json')); t3=[t for t in tbs if t['id']=='P7449-T3'][0]
if t3['texto'].startswith('para responder'):
    t3['texto']='Leia o trecho do romance *Os ratos*, de Dyonelio Machado, '+t3['texto']; json.dump(tbs,open(D+'textos_base.json','w'),ensure_ascii=False,indent=1)
    json.dump([],open(D+'textos_nao_ligados.json','w')); print('P7449 T3 refeito')

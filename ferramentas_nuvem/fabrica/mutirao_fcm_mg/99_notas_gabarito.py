# Notas de gabarito da FCM-MG (decisão do Matheus, 01/12): arquivo lateral final/notas_gabarito_fcm_mg.json {id: nota}.
# (nota_revisao do banco é um número; por isso o texto não vai nesse campo.)
import json,sys
B='/home/user/banco-de-questoes'; d=json.load(open(B+'/final/partes/banco_parte_57.json')); d=d if isinstance(d,list) else d.get('questoes',d)
PRELIM={'FCM-MG 2021 1º semestre - dia 1','FCM-MG 2021 2º semestre - dia 1','FCM-MG 2022 2º semestre - dia 1'}
n={}
for q in d:
    if q.get('prova_completa') in PRELIM: n[str(q['id'])]='Gabarito preliminar (o definitivo não está disponível)'
    if q['origem_texto']=='P6265-Q028': n[str(q['id'])]='Gabarito oficial diz só "ALTERADO", sem letra: publicada como anulada (decisão do Matheus, 01/12/2026)'
json.dump(n,open(B+'/final/notas_gabarito_fcm_mg.json','w'),ensure_ascii=False,indent=1); print(len(n),'notas')

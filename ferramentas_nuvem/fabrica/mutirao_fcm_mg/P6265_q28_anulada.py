# Odontologia 2023-1 Q28: o gabarito oficial diz "ALTERADO" (sem letra). Decisão do Matheus (01/12): publicar como anulada. Idempotente.
import json,glob
f=glob.glob('/home/user/extracaoquestoes/_banco/questoes/FCM-MG/2023/P6265/questoes.json')[0]
qs=json.load(open(f))
for q in qs:
    if q['numero']==28: q['gabarito']=None; q['anulada']=True; q['alertas']=[a for a in q.get('alertas',[]) if a!='sem gabarito']
json.dump(qs,open(f,'w'),ensure_ascii=False,indent=1); print('Q28 anulada')

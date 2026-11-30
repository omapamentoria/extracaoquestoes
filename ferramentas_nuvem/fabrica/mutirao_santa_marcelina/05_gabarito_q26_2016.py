# P6176 (2016 1º sem.) Q26: o gabarito oficial traz duas respostas aceitas ("26 – B/D"). Decisão do Matheus (30/11/2026): D (equatorial).
# D é uma das duas respostas oficiais. Gravado direto no questoes.json (o leitor de gabarito só lê a primeira letra, B). Idempotente.
import json,glob
f=glob.glob('/home/user/extracaoquestoes/_banco/questoes/*/2016/P6176/questoes.json')[0]; qs=json.load(open(f))
for q in qs:
    if q['numero']==26 and q.get('gabarito')!='D': q['gabarito']='D'; print('P6176-Q26 gabarito = D')
json.dump(qs,open(f,'w'),ensure_ascii=False,indent=1)

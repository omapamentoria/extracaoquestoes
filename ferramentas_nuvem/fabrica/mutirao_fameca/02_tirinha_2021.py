# P6414 (Fameca 2021): a tirinha "Calvin e Haroldo" (questões 84 a 86) não foi extraída; recorte da página 23 (cópia fiel) + fonte.
import json,glob,subprocess,os
R='/home/user/extracaoquestoes'; D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/P6414/questoes.json')[0])
tbs=json.load(open(D+'/textos_base.json')); t=[x for x in tbs if x.get('faixa_questoes')==[84,86]][0]
if t['imagens']: print('já feito'); raise SystemExit
pass  # recorte feito por recorta.py corta P6414 23 46 95 405 553 TB_tirinha_84_86 100 (renomear .png.png)
t['imagens']=[{'id':1,'arquivo':'img/TB_tirinha_84_86.png','pagina':23,'bbox':[46,95,359,458]}]
t['fontes']=['(www.gocomics.com. Adaptado.)']; t['texto']=t['texto'].rstrip()+'\n\n{{img:1}}\n\n{{fonte:1}}'
json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('ok')

# UNILUS 2026 (P7277): frações das alternativas (Q14, Q16) e do enunciado (Q19) lidas pelos recortes; Q40 sem as sobras da redação. Idempotente.
import json,re
D='/home/user/extracaoquestoes/_banco/questoes/UNILUS/2026/P7277'
qs=json.load(open(D+'/questoes.json')); por={q['numero']:q for q in qs}
def alts(q,L): q['alternativas']=[{'letra':l,'texto':t} for l,t in zip('ABCDE',L)]; q['imagens']=[]
fr=lambda a,b:'\\(\\frac{%s}{%s}\\)'%(a,b)
q=por[14]; alts(q,[fr(1,3),fr(3,5),fr(1,2),fr(1,4),fr(2,3)]); q['alertas']=[]
q=por[16]; fig=q['imagens'][0]; alts(q,[fr(2,3),'0',fr(1,5),fr(1,2),fr(3,5)]); q['imagens']=[fig]
q['enunciado']=q['enunciado'].replace('CAD = α e ABC = β','\\(\\widehat{CAD}\\) = α e \\(\\widehat{ABC}\\) = β'); q['alertas']=[]
q=por[19]; i2=q['imagens'][1]; q['imagens']=[dict(i2,id=1)]
q['enunciado']=('No cilindro circular reto apresentado na figura, a medida do raio R da base é \\(\\frac{2}{9}\\) da medida da altura H, e sua área lateral (A<sub>L</sub>) é calculada pela expressão A<sub>L</sub> = 2⋅π⋅R⋅H.\n\n{{img:1}}\n\nSabendo que o volume desse cilindro é 288π cm<sup>3</sup>, a área lateral desse cilindro é'); q['alertas']=[]
q=por[40]; q['fontes']=[]; q['apos_alternativas']=''; q['paginas']=[13]; q['enunciado']=re.sub(r'\n\n\{\{fonte:\d\}\}','',q['enunciado'])
q['alternativas'][-1]['texto']='{{img:6}}'; q['alertas']=[]
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); print('ok')

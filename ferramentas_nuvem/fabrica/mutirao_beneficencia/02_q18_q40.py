# Beneficência 2027 (P6037): Q18 função desenhada (lida do recorte) e Q40 com sobras da redação (fontes, texto e título "Redação TEXTO 1" que vêm depois da Q40).
import json,re
D='/home/user/extracaoquestoes/_banco/questoes/Beneficência Portuguesa/2027/P6037'
qs=json.load(open(D+'/questoes.json')); por={q['numero']:q for q in qs}
q=por[18]
q['enunciado']=re.sub(r'seguinte função:.*?\n\nNessa função','seguinte função:\n\n\\\\(T(t) = 36{,}2 + 0{,}8 \\\\cdot \\\\operatorname{sen}\\\\left(\\\\frac{\\\\pi}{12} \\\\cdot t - \\\\pi\\\\right)\\\\)\n\nNessa função',q['enunciado'],flags=re.S)
q['alertas']=[]
q=por[40]
q['fontes']=[]; q['apos_alternativas']=''; q['paginas']=[17]
q['enunciado']=re.sub(r'(\{\{fonte:\d+\}\}\s*)+','',q['enunciado'])
q['enunciado']=q['enunciado'].replace('\n\n\n\n','\n\n')
q['alternativas'][-1]['texto']=re.sub(r'\s*\*\*Redação.*$','',q['alternativas'][-1]['texto'])
q['alertas']=[]
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
print(por[18]['enunciado']); print(por[40]['enunciado'][-330:]); print(por[40]['alternativas'][-1])

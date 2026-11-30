# SIS 2017 (P7893), questão 08: as 5 pinturas (A–E) vinham misturadas (D e E numa figura só) e o texto em inglês das questões 09–12 ficou
# dentro da alternativa C. Refaz a questão 08 (5 imagens recortadas da página 5) e põe o texto em inglês nos "textos não ligados".
import json,subprocess,sys
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem']
from catalogo import CAT
R='/home/user/extracaoquestoes'; b=f'{R}/_banco/questoes/UEA/2017/P7893'
qs=json.load(open(b+'/questoes.json')); q8=[x for x in qs if x['numero']==8][0]
if len(q8['alternativas'])==5: print('já feito'); sys.exit()
ing=q8['alternativas'][2]['texto']; assert ing.startswith('Leia o texto para responder às questões de **09** a **12**')
caixas={'A':(50,78,279,259),'B':(49,270,279,454),'C':(49,462,279,620),'D':(304,25,537,182),'E':(304,189,537,372)}
k=310/72; imgs=[]
for i,(L,(x0,y0,x1,y1)) in enumerate(caixas.items(),1):
    arq=f"{b}/img/Q008_p{L}.png"
    subprocess.run(['pdftoppm','-r','310','-f','5','-l','5','-x',str(int(x0*k)),'-y',str(int(y0*k)),'-W',str(int((x1-x0)*k)),'-H',str(int((y1-y0)*k)),'-png','-singlefile',R+'/'+CAT['P7893']['caminho'],arq[:-4]])
    imgs.append({'id':i,'arquivo':f'img/Q008_p{L}.png','pagina':5,'bbox':[x0,y0,x1,y1]})
fontes=q8['fontes']
q8['enunciado']='Das pinturas reproduzidas nas alternativas, aquela que remete ao ideário do Barroco é:'
q8['alternativas']=[{'letra':L,'texto':'{{img:%d}}'%i} for i,L in enumerate('ABCDE',1)]
q8['imagens']=imgs; q8['fontes']=[]; q8['alertas']=[]; q8['apos_alternativas']=''
nl=json.load(open(b+'/textos_nao_ligados.json')); nl.append({'id':'P7893-T3','texto':ing.rstrip(),'paginas':[5]})
json.dump(nl,open(b+'/textos_nao_ligados.json','w'),ensure_ascii=False,indent=1); json.dump(qs,open(b+'/questoes.json','w'),ensure_ascii=False,indent=1)
print('ok',ing[-200:],fontes)

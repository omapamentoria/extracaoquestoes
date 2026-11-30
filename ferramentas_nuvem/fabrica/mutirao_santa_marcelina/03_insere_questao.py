# P6173 (2015 2º sem.) Q33: o extrator não achou o cabeçalho. Registro montado lendo a página 11 do PDF (foto da Guerra do Vietnã
# recortada em img/Q033_img1.png) e gabarito oficial C (FASM_2015_V2_P2 (Gabarito).pdf, "33 - C"). Idempotente.
import json,glob,copy,os
R='/home/user/extracaoquestoes'
D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/2015/P6173/questoes.json')[0])
qs=json.load(open(D+'/questoes.json'))
if not any(q['numero']==33 for q in qs):
    t=copy.deepcopy([q for q in qs if q['numero']==32][0])
    alt={'A':'comprova que russos e norte-americanos se enfrentaram diretamente em território vietnamita, assegurando a divisão do país após o fim do conflito.',
         'B':'atesta que a intervenção das duas superpotências, durante a Guerra Fria, se dava apenas de forma indireta, por meio de apoio material às forças em luta.',
         'C':'relaciona-se à radicalização ideológica instalada a partir do desfecho da Segunda Guerra Mundial e ao declínio do colonialismo na Ásia.',
         'D':'demonstra que o terror nuclear instaurado no período da Guerra Fria promoveu acordos diplomáticos a fim de se evitar guerras regionais.',
         'E':'insere-se no confronto ideológico entre as duas superpotências, durante a Guerra Fria, que competiam por territórios asiáticos para desenvolver a corrida espacial.'}
    t.update(id='P6173-Q033',numero=33,enunciado='{{img:1}}\n\n{{fonte:1}}\n\nA foto refere-se à Guerra do Vietnã encerrada em 1975. Esse conflito',
             fontes=['(http://g1.globo.com)'],alternativas=[{'letra':k,'texto':v} for k,v in alt.items()],apos_alternativas='',
             imagens=[{'id':1,'arquivo':'img/Q033_img1.png','pagina':11,'bbox':[452.0,513.0,750.0,738.0]}],gabarito='C',anulada=False,paginas=[11],
             alertas=[],itens=[],texto_base_id=None,textos_base_ids=[],recortes=[])
    t.pop('caixas',None)
    qs.append(t); qs.sort(key=lambda q:q['numero']); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); print('Q33 inserida')

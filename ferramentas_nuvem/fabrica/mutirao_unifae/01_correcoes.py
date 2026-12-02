# UNIFAE Medicina (Prova II 2025.1, 40 objetivas): correções do mutirão. Rodar ANTES de roda_lote.py --lote unifae (sem --reextrai);
# recomeça correcoes/unifae.json do zero. Apague banco_parte_131.json do clone antes de republicar.
import json,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
R='/home/user/extracaoquestoes'; L='unifae'; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/unifae.json'
json.dump({},open(CF,'w'))
full(L,'P7429-Q018','Suponha que uma população de bactérias cresça exponencialmente segundo o modelo matemático \\(B(t)=a\\cdot b^{\\frac{t}{2}}\\), em que a e b são constantes reais e t é o tempo, em dias. Sabe-se que a população inicial era de 1 000 bactérias e que, após 10 dias, passou a ser de 32 000 bactérias. Nessas condições, estima-se que, no 20º dia, essa população de bactérias será igual a',
     None,None,'fórmula B(t)=a·b^(t/2) (símbolo cid: do PDF) lida no recorte da página; gabarito C conferido pela conta (a=1000, b=2, B(20)=1000·2^10=1 024 000)')
marca(L,'P7429-Q035','conferido no recorte: "(www.gocomics.com)" é a fonte da tirinha; texto e alternativas corretos')
c=json.load(open(CF)); e=c.setdefault('P7429-Q040',{})
e['statement_sub']=[[r'(\n\n\{\{fonte:\d+\}\}){3}','']]
e['fontes']=[]; e['apos_alternativas']=''; e['alt_sub']={'E':[r'\s*\*\*ReDAÇão\*\*','']}
e['motivo']='conferido no recorte: o texto depois da alternativa E (Redação, Textos 1–3 com suas fontes) e o título "ReDAÇão" colado na alternativa E não fazem parte da questão e foram retirados; figura das esferas mantida'
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
# soneto de Bocage (Q2–6): a 2ª estrofe veio com cada verso em parágrafo próprio; volta a ser uma estrofe (versos com quebra simples)
c=json.load(open(CF))
for n in range(2,7):
    e=c.setdefault('P7429-Q%03d'%n,{})
    e.setdefault('statement_sub',[]).append([r'diga,\n\nDá-lhes pio agasalho no teu manto;\n\nOuve-os, como costumas, ouve, enquanto\n\nDorme','diga,  \nDá-lhes pio agasalho no teu manto;  \nOuve-os, como costumas, ouve, enquanto  \nDorme'])
    e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'versos da 2ª estrofe do soneto de Bocage estavam em parágrafos separados; juntados na mesma estrofe (conferido na página 3)'
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)

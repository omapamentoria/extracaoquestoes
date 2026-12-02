# Correcoes feitas a mao depois de ler o recorte da pagina (rodar depois de 01 e 02)
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca')
from fc import addsub
addsub('P9730-Q029','hífen de quebra de linha desfeito: "bije-tiva" é "bijetiva" (função bijetiva)',('bije-tiva','bijetiva'))
addsub('P9730-Q054','hífen de quebra de linha desfeito: espécie Schistosoma haematobium',('ha-ematobium','haematobium'))
# Aspas e apóstrofo que o PDF desenhou com ´ ... ‘ (P9724 Q1, Q2, Q14, Q31): viram ‘ ... ’; "f´ísicas" e "d´água"
import json,glob,re
R='/home/user/extracaoquestoes'
addsub('P9711-Q036','acento solto sobrando em "f´ísicas" (a letra í já estava certa)',('f´ísicas','físicas'))
addsub('P9720-Q009','apóstrofo desenhado como ´ em "d´água"',('d´água','d’água'))
q=json.load(open(glob.glob(R+'/_banco/questoes/URCA/2022/P9724/questoes.json')[0]))
for x in q:
    if x['numero'] in (1,2,14,31):
        t=x['enunciado']+' '.join(a['texto'] for a in x['alternativas'])
        pares=[(m.group(),'‘'+m.group()[1:-1]+'’') for m in re.finditer(r'´[^‘´\n]{1,120}‘',t)]
        if pares: addsub('P9724-Q%03d'%x['numero'],'aspas simples desenhadas como ´ ... ‘ no PDF: viram ‘ ... ’',*pares)
        else: print('sem par',x['numero'],[t[m.start()-20:m.start()+60] for m in re.finditer('´',t)])
addsub('P9724-Q014','aspa de abertura desenhada como ´ (fecha com ’ no PDF)',('´Se continuarem','‘Se continuarem'))
# P9720-Q032 ("No poema de Sophia ...") cita o poema "A HORA DA PARTIDA" que o PDF imprime na Q31 (mesma página): o poema entra também no enunciado da Q32
_q=json.load(open(glob.glob(R+'/_banco/questoes/URCA/2021/P9720/questoes.json')[0])); _e=[y for y in _q if y['numero']==31][0]
_poema=_e['enunciado'].split('\n\n',1)[1].replace('{{fonte:1}}','('+_e['fontes'][0].strip('()')+')')
addsub('P9720-Q032','poema "A HORA DA PARTIDA" (impresso na Q31) copiado para o enunciado, porque a Q32 pergunta sobre ele',('No poema de Sophia de Melo Brayner Andresen,',_poema.replace('\\','\\\\')+'\n\nNo poema de Sophia de Melo Brayner Andresen,'))

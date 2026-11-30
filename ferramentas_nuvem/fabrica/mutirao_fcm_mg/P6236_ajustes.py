# P6236 (FCM-MG 2015 Enfermagem): tira proposta de redacao (T6) e cabecalho CONHECIMENTOS GERAIS (T7) das questoes 11 e 21,
# corrige "." solto no T2, devolve os versos ao soneto (T4) e liga o Texto 2 tambem a Q6 ("com base no texto anterior"). Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg')
from aj_enf import *
D,qs,tbs=abre('P6236'); T={t['id']:t for t in tbs}
tira_base(qs,tbs,'P6236-T6'); tira_base(qs,tbs,'P6236-T7')
T2=T['P6236-T2']; T2['texto']=T2['texto'].replace('a seguir.\n\n.\n\n**Texto 2**','a seguir.\n\n**Texto 2**')
POEMA=("Para responder às questões **07** e **08**, leia o soneto de J.G. de Araujo Jorge a seguir.\n\n**Texto 4**\n\n**A Enfermeira**\n\n"
"No seu branco uniforme, ei-la que passa... É a imagem  \ndo amor, do sacrifício... e é toda abnegação!  \nEu a chamo: Nossa Senhora da Coragem,  \nde leito em leito, sempre, em peregrinação...\n\n"
"Vigia do sofrer... Chega, e à sua passagem  \na dor é menos dor, e é menor a aflição...  \nSobre a fronte febril seu gesto é como a aragem,  \nsua presença é luz e sombra, é proteção...\n\n"
"Misto de anjo e mulher, de santa e de heroína,  \nnão sei de profissão que em si tanto resuma  \nna glória de se dar nesse árduo e puro afã...\n\n"
"É a síntese completa da alma feminina,  \npois traz no coração um pouco de cada uma:  \n- a amiga, a companheira, a mãe, a esposa, a irmã!\n\n"
"(http://www.jgaraujo.com.br/belos3/a_enfermeira.htm. Acesso em 24/07/2014.)")
T['P6236-T4']['texto']=POEMA
q6=[q for q in qs if q['numero']==6][0]
if 'P6236-T2' not in q6['textos_base_ids']: q6['textos_base_ids']=['P6236-T2']+q6['textos_base_ids']
if q6['id'] not in T2['questoes']: T2['questoes'].append(q6['id'])
salva(D,qs,tbs); print('P6236 ajustes ok')

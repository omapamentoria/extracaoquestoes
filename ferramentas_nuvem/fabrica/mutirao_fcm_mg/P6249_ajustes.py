# FCM-MG 2018/1 (P6249): cabeçalhos de seção saem dos textos-base; texto-base das obras (Q11-15) liga a todas; texto de inglês refeito (Q51-55).
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg')
from ajustes_comum import *
D,qs,tbs=carrega('P6249',2018)
tbs=tira_cabecalhos(qs,tbs,{'P6249-T6','P6249-T7','P6249-T8','P6249-T9'})
liga(qs,tbs,'P6249-T5',range(11,16))
liga(qs,tbs,'P6249-T10',range(51,56))
for t in tbs:
    if t['id']=='P6249-T10': t['texto']=refaz_paragrafos_ingles(t['texto'])
grava(D,qs,tbs)
print('P6249 ajustes ok:',[(t['id'],t['faixa_questoes']) for t in tbs])

# FCM-MG 2019/1 (P6251): cabeçalhos de seção saem dos textos-base; texto-base da obra (Q11-15) liga a todas; texto de inglês refeito (Q51-55).
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg')
from ajustes_comum import *
D,qs,tbs=carrega('P6251',2019)
tbs=tira_cabecalhos(qs,tbs,{'P6251-T4','P6251-T5','P6251-T6','P6251-T7'})
liga(qs,tbs,'P6251-T3',range(11,16))
liga(qs,tbs,'P6251-T8',range(51,56))
for t in tbs:
    if t['id']=='P6251-T8': t['texto']=refaz_paragrafos_ingles(t['texto'])
    if t['id']=='P6251-T1': t['texto']=junta_pt(t['texto'])
grava(D,qs,tbs)
print('P6251 ajustes ok:',[(t['id'],t['faixa_questoes']) for t in tbs])

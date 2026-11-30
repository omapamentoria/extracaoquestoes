# P6239 (FCM-MG 2016 Enfermagem): tira a proposta de redacao (T2) da Q11 e o cabecalho CONHECIMENTOS GERAIS (T3) da Q21. Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg')
from aj_enf import *
D,qs,tbs=abre('P6239'); tira_base(qs,tbs,'P6239-T2'); tira_base(qs,tbs,'P6239-T3'); salva(D,qs,tbs); print('P6239 ajustes ok')

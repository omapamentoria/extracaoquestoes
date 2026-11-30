# Lacunas (traços) que o extrator perdeu em questões "As lacunas ... são preenchidas, respectivamente, por": recolocadas pela estrutura da
# frase e pelo número de termos de cada alternativa (conferido: cada alternativa tem tantos termos quanto lacunas). Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *
B='________'
def L(o,n,*subs): addst(o,f'{n} lacunas (traços) perdidas pelo extrator, recolocadas conforme as alternativas ({n} termos cada)',*[[a,b] for a,b in subs])
L('P7053-Q056',2,(r"O alceno analisado\n\nisomeria",f"O alceno analisado {B} isomeria"),(r"fórmula molecular é  \n\.",f"fórmula molecular é {B}."))
L('P7062-Q043',3,(r"características em comum, como\n\n\.",f"características em comum, como {B}."),(r"o escorpião apresenta  \ne a lacraia apresenta\n\n\.",f"o escorpião apresenta {B} e a lacraia apresenta {B}."))
L('P7080-Q048',4,(r"a mulher não recebeu\n\nlogo após",f"a mulher não recebeu {B} logo após"),(r"tipo sanguíneo\n\n\. O segundo filho apresentou a doença porque os\n\nda mãe",f"tipo sanguíneo {B}. O segundo filho apresentou a doença porque os {B} da mãe"),(r"ocorrência da eritroblastose fetal é de\n\n\.",f"ocorrência da eritroblastose fetal é de {B}."))
L('P7086-Q051',2,(r"O íon mais estável do neodímio apresenta\n\nelétrons",f"O íon mais estável do neodímio apresenta {B} elétrons"),(r"classificados como  \n\.",f"classificados como {B}."))
L('P7057-Q010',2,(r"O\n\nera a apoteose do sentimento; o  \né a anatomia",f"O {B} era a apoteose do sentimento; o {B} é a anatomia"))

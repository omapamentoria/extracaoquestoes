# UFJF 2022 PISM 1 dia 2 = P8741: Texto 1 (crônica de Ferreira Gullar, Q1-3) e Texto 2 (poema de Chico Buarque, Q4-5), perdidos/misturados na Q3.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
t1=prosa("P8741",3,r"^\s*Texto 1",r"Fonte: GULLAR"); t1=re.sub(r"^Texto 1\n\nPedro Fazendeiro\n\nFerreira Gullar","**Pedro Fazendeiro**\n\n**Ferreira Gullar**",t1)
t2=poema("P8741",4,r"^\s*Texto 2",r"Fonte: http")
t2=re.sub(r"^Texto 2  \nLevantados do chão  \nChico Buarque  \n","**Levantados do chão**\n\n**Chico Buarque**\n\n",t2)
texto_base("P8741","T1","**Texto 1**\n\n"+t1,(1,3),[3])
texto_base("P8741","T2","**Texto 2**\n\n"+t2,(4,5),[4,5])
qf,qs,por=prova("P8741"); por[3]["apos_alternativas"]=""; salva(qf,qs)
motivo("P8741",3,"crônica (Texto 1) e poema (Texto 2) recolocados como texto-base lendo as páginas; sobra do poema tirada da Q3 (UFJF/08)")

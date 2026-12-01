# UFJF 2022 PISM 2 dia 2 = P8743: poemas de Drummond (Texto 1, Q1-5) e Torquato Neto (Texto 2, Q3-5), que o extrator perdeu / deixou depois da Q3.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
t1=poema("P8743",3,r"^\s*Poema de Sete Faces",r"Fonte: ANDRADE").split("\n\n",0)[0]
t1=re.sub(r"^Poema de Sete Faces  \nCarlos Drummond de Andrade  \n","**Poema de Sete Faces**\n\n**Carlos Drummond de Andrade**\n\n",t1)
t2=poema("P8743",4,r"^\s*Let`s Play That",r"Fonte: NETO")
t2=re.sub(r"^Let`s Play That  \nTorquato Neto  \n","**Let`s Play That**\n\n**Torquato Neto**\n\n",t2)
texto_base("P8743","T1","**Texto 1**\n\n"+t1+"\n\n*(Fonte: ANDRADE, Carlos Drummond de. Poesia e Prosa. Rio de Janeiro: Nova Aguilar, 1979).*\n\n**Glossário**: Gauche: “esquerdo”, “errado”, “desajeitado”, “que não tem jeito”.",(1,5),[3])
texto_base("P8743","T2","**Texto 2**\n\n"+t2+"\n\n*(Fonte: NETO, Torquato. Os Últimos dias de paupéria. São Paulo: Max limonada, 1982).*\n\n**Glossário**: “*Let`s play that*”: “Vamos fazer isso” (em tradução aproximada).",(4,5),[4,5])
qf,qs,por=prova("P8743"); q=por[3]; q["apos_alternativas"]=""; q["fontes"]=[]; q["enunciado"]=q["enunciado"].replace("{{fonte:1}}\n\n","")
salva(qf,qs)
motivo("P8743",3,"poemas (Texto 1 de Drummond, Texto 2 de Torquato Neto) recolocados como texto-base lendo a página; sobra do poema tirada da Q3 (UFJF/07)")

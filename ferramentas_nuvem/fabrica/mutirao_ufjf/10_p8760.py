# UFJF 2023 PISM 2 dia 2 = P8760: poemas (Texto 1 Quintana Q1-2; Texto 2 Murilo Mendes Q3; Texto 3 Álvares de Azevedo Q4-5) como texto-base; sobras tiradas das Q2/Q3.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
def tx(n,pag,ini,fonte_re,titulo):
    t=poema("P8760",pag,ini,fonte_re)
    t=re.sub(r"^\s*Texto \d+  \n"+re.escape(titulo)+r"  \n","**%s**\n\n"%titulo,t.strip())
    return t
FON={1:"QUINTANA, Mário. Espelho Mágico. São Paulo: Editora Globo, 2005, p.105)",2:"MENDES, Murilo. Antologia Poética. São Paulo: Cosac Naify, 2014, p.64.",3:"AZEVEDO, Álvares de. Lira dos Vinte Anos. São Paulo: Martins Fontes, 1996, p.206."}
t1=poema("P8760",3,r"^\s*Da Felicidade",r"Fonte: QUINTANA"); t1=t1.replace("Da Felicidade  \n","**Da Felicidade**\n\n",1)
t2=poema("P8760",4,r"^\s*Reflexão n\. 1",r"Fonte: MENDES"); t2=t2.replace("Reflexão n. 1  \n","**Reflexão n. 1**\n\n",1)
t3=poema("P8760",4,r"^\s*Minha desgraça",r"Fonte: AZEVEDO"); t3=t3.replace("Minha desgraça  \n","**Minha desgraça**\n\n",1)
texto_base("P8760","T1","**Texto 1**\n\n"+t1+"\n\n*(Fonte: "+FON[1]+")*",(1,2),[3])
texto_base("P8760","T2","**Texto 2**\n\n"+t2+"\n\n*(Fonte: "+FON[2]+")*",(3,3),[4])
texto_base("P8760","T3","**Texto 3**\n\n"+t3+"\n\n*(Fonte: "+FON[3]+")*",(4,5),[4])
qf,qs,por=prova("P8760")
for n in (2,3): por[n]["apos_alternativas"]=""; por[n]["fontes"]=[]; por[n]["enunciado"]=por[n]["enunciado"].replace("{{fonte:1}}\n\n","")
por[1]["enunciado"]=re.sub(r"^-\*\*\s*","- ",por[1]["enunciado"])
salva(qf,qs)
for n in (1,2,3): motivo("P8760",n,"poemas recolocados como texto-base lendo as páginas 3-4; sobras/fontes tiradas das questões (UFJF/10)")
print(t2)

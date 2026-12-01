# UFJF 2024 PISM 1 dia 2 = P8776: Textos I–V da Literatura (Q1-5): I, III e IV em duas colunas -> recorte da página (fiel); II e V em texto.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
t2=poema("P8776",3,r"^\s*VÍCIO DA FALA",r"Fonte: ANDRADE"); t2=re.sub(r"^VÍCIO DA FALA  \nOswald de Andrade  \n","**VÍCIO DA FALA**\n\n**Oswald de Andrade**\n\n",t2)
t5=prosa("P8776",5,r"^\s*QUARTO DE DESPEJO",r"Fonte: JESUS"); t5=re.sub(r"^QUARTO DE DESPEJO\n\nCarolina Maria de Jesus\n\n","**QUARTO DE DESPEJO**\n\n**Carolina Maria de Jesus**\n\n",t5)
texto_base("P8776","TI","**Texto I**\n\n{{img:1}}",(1,2),[3],recorte_tb("P8776",3,"Texto I","Fonte: CRAVEIRINHA","TI"))
texto_base("P8776","TII","**Texto II**\n\n"+t2+"\n\n*(Fonte: ANDRADE, O. Poesias Reunidas. 5ªed. Civilização Brasileira, 1978, p. 89)*",(2,2),[3])
texto_base("P8776","TIII","**Texto III**\n\n{{img:1}}",(3,3),[4],recorte_tb("P8776",4,"Texto III","Fonte: EVARISTO","TIII"))
texto_base("P8776","TIV","**Texto IV**\n\n{{img:1}}",(4,4),[5],recorte_tb("P8776",5,"Texto IV","Fonte: SOUSA","TIV"))
texto_base("P8776","TV","**Texto V**\n\n"+t5,(5,5),[5,6])
qf,qs,por=prova("P8776")
for n in (1,2,3,4): por[n]["apos_alternativas"]=""; por[n]["fontes"]=[]; por[n]["enunciado"]=por[n]["enunciado"].replace("{{fonte:1}}\n\n","")
salva(qf,qs)
for n in (1,2,3,4): motivo("P8776",n,"textos I–V recolocados como texto-base (I, III, IV em recorte da página por serem em duas colunas); sobras/fontes tiradas das questões (UFJF/13)")
print(t5[-300:])

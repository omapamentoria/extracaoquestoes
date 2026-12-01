# UNIFACEF 2025 Q67–70 (poema "Guardar" e tirinha) e figuras conferidas de 2022 (rodar depois do 03)
import json,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
from mutirao_util import _estado,_grava
L='unifacef'; R='/home/user/extracaoquestoes'
POEMA='Leia o poema “Guardar”, do escritor carioca Antonio Cicero, para responder às questões **67** e **68**.\n\nGuardar uma coisa não é escondê-la ou trancá-la.  \nEm cofre não se guarda coisa alguma.  \nEm cofre perde-se a coisa à vista.  \nGuardar uma coisa é olhá-la, fitá-la, mirá-la por admirá-la, isto é, iluminá-la ou ser por ela iluminado.  \nGuardar uma coisa é vigiá-la, isto é, fazer vigília por ela, isto é, velar por ela, isto é, estar acordado por ela, isto é, estar por ela ou ser por ela.  \nPor isso melhor se guarda o voo de um pássaro  \nDo que um pássaro sem voos.\n\nPor isso se escreve, por isso se diz, por isso se publica, por isso se declara e declama um poema:  \nPara guardá-lo:  \nPara que ele, por sua vez, guarde o que guarda:  \nGuarde o que quer que guarda um poema:  \nPor isso o lance do poema:  \nPor guardar-se o que se quer guardar.\n\n(Heloisa Buarque de Holanda (org.). *Esses poetas: uma antologia dos anos 90*, 1998.)\n\n'
TIRA='Analise a tirinha de Alberto Benett, publicada em seu perfil do Instagram @albertobenett, para responder às questões **69** e **70**.\n\n{{imgx:1}}\n\n'
d,c,e=_estado(L,'P7393-Q068')
e['statement_sub']=[[r'(?s)\A.*?\{\{fonte:1\}\}\n\n',POEMA.replace('\\','\\\\')]]; e['fontes']=[]; e['apos_alternativas']=''; e['remove_imagens']=[1]
e['motivo']='o cabeçalho do poema (que estava cortado) e o poema "Guardar" refeitos como na página (versos em linhas); a tirinha das Q69–70, que o extrator deixou depois da alternativa E, foi levada para as Q69 e Q70'
c['P7393-Q068']=e
c['P7393-Q067']={'motivo':'poema "Guardar" (texto-base das Q67 e 68, que o extrator só deixou na Q68) posto no começo da questão','statement_sub':[['\\A',POEMA.replace('\\','\\\\')]]}
img=R+'/_banco/questoes/UniFACEF/2025/P7393/img/Q068_img1.png'
for a in ('P7393-Q069','P7393-Q070'):
    c[a]={'motivo':'tirinha e cabeçalho (vindos depois da alternativa E da Q68) postos no começo da questão','statement_sub':[['\\A',TIRA]],'imagens_extra':[img]}
_grava(L,c)
for o,m in [('P7389-Q021','"Países de origem/destino" são os títulos dos dois mapas'),('P7389-Q029','"(www.portosenavios.com.br)" é a fonte da foto'),('P7389-Q055','"(https://educador.brasilescola.uol.com.br)" é a fonte da figura'),('P7389-Q056','"Caminho da reação" é o rótulo do eixo do diagrama')]:
    marca(L,o,'conferido no recorte da página: '+m+'; nada a mudar')

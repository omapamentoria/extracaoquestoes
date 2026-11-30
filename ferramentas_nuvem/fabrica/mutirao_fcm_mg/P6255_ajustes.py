#!/usr/bin/env python3
# FCM-MG 2021/2 Medicina (P6255): texto-base das obras (Q11-15), cabeçalhos de seção, parágrafos partidos, Q18 sublinhados, Q21 cargas, Q23 ordem,
# fontes das Q29/Q30, Q41 vetores, Q43 alternativas desenhadas (recortes), Q45 expoentes, Q49 fórmulas transcritas.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg")
from _aj_util import *
from PIL import Image
P=Prova("P6255")
for t in ("P6255-T7","P6255-T8","P6255-T9","P6255-T10"): P.desliga_apaga(t)
P.tbrep("P6255-T6","*Sentimento do*\n\n*mundo*","*Sentimento do mundo*")
P.liga("P6255-T6",[11,12,13,14,15])
P.junta()
# Q24: parágrafo partido depois de ")"
P.rep(24,"enunciado","(metilmercaptana)\n\ncaracteriza","(metilmercaptana) caracteriza")
# Q18: substâncias sublinhadas no enunciado; Cl em negrito por engano nas alternativas
e=P.por[18]["enunciado"]
if "<u>" not in e:
    for a in ("solução aquosa de hipoclorito de sódio","gás clorídrico","amônia","cloramina","hidróxido de sódio"):
        assert e.count(a)==1,a; e=e.replace(a,"<u>"+a+"</u>")
    P.por[18]["enunciado"]=e
for a in P.por[18]["alternativas"]: a["texto"]=a["texto"].replace("**Cl**","Cl")
# Q20: caixa de soluções em linhas
P.setf(20,"enunciado","Observe as seguintes soluções aquosas, onde se encontram, **NÃO** respectivamente, 1 não eletrólito, 1 eletrólito fraco e 2 eletrólitos fortes.\n\nCH<sub>3</sub>COOH: pH = 3; Ka = 1 x 10<sup>-5</sup>;  \nC<sub>12</sub>H<sub>22</sub>O<sub>11</sub>: 6,84%(p/v);  \nNaCl: 5,85g/L;  \nSr(OH)<sub>2</sub>: 0,2 mol/L de íons hidroxila.\n\nO gráfico abaixo ilustra a variação da pressão de vapor (atm) com a temperatura (<sup>o</sup>C) para a água pura e duas das soluções listadas acima:\n\n{{img:1}}")
# Q21: cargas dos íons (o sinal "-" foi parar fora das alternativas) e ℓ
P.rep(21,"enunciado","considerando a força de ácidos e bases.\n\n-","considerando a força de ácidos e bases.")
P.setf(21,"A","KOH (s) = K<sup>+</sup> (aq) + OH<sup>-</sup> (aq).")
P.setf(21,"B","HClO<sub>4</sub>(s) → H<sup>+</sup> (aq) + ClO<sub>4</sub><sup>-</sup> (aq).")
P.setf(21,"C","CH<sub>3</sub>COOH(ℓ) → CH<sub>3</sub>COO<sup>-</sup>(aq) + H<sup>+</sup> (aq).")
P.setf(21,"D","CH<sub>3</sub>CH<sub>2</sub>OH(ℓ) → CH<sub>3</sub>CH<sub>2</sub><sup>+</sup> (aq) + OH<sup>-</sup>(aq).")
# Q23: a figura (caixa "Dados") estava no meio da frase
P.setf(23,"enunciado","Na eletrólise de uma solução aquosa de cloreto de sódio, a 25<sup>o</sup>C e 1,96atm de pressão, foram obtidos 2,5 litros de gás combustível. Usando o mesmo procedimento, durante o mesmo tempo, com a mesma amperagem e as mesmas condições de temperatura e pressão, numa solução aquosa de cloreto de cobre (II), é **CORRETO** afirmar que ocorreria:\n\n{{img:1}}")
# Q29/Q30: a fonte estava partida (parte no enunciado)
x=P.por[29]; x["fontes"]=["(http://docente.ifsc.edu.br/leandro.parussolo/MaterialDidatico/C%C3%A2mpus%20Lages/T%C3%A9cnico%20em%20Biotecnologia/Histofisiologia%20Animal/Livro%20de%20Histologia/2Epitel.pdf. Acessado em 13/04/2021.)"]
x["enunciado"]="Analise a imagem a seguir.\n\n{{img:1}}\n\n{{fonte:1}}\n\nA imagem apresentada corresponde a um corte histológico de um órgão do corpo humano. É **CORRETO** afirmar que, o epitélio mostrado está presente no:"
x=P.por[30]; x["fontes"]=["(https://www.coc.com.br/blog/soualuno/biologia/como-funciona-o-sistema-digestorio. Acessado em 13/04/21. Adaptada.)"]
x["enunciado"]="Analise a imagem a seguir.\n\n{{img:1}}\n\n{{fonte:1}}\n\nCom base na imagem, é **CORRETO** afirmar que:"
P.rep(32,"A","exócrina*.*","exócrina.")
# Q41: setas de vetor (imagens pequenas) viram \vec{}
quita_imgs(P,41,{"img/Q041_img1.png","img/Q041_img3.png"},
 "Uma pequena esfera com carga negativa percorre os trechos PQ, inclinado, QR e RS horizontais, com atrito desprezível, como mostrado na figura abaixo. Ela desce a rampa, a partir do ponto P, com velocidade inicial \\(\\vec{V}\\).\n\n{{img:2}}\n\nDepois que a esfera percorre o trecho horizontal QR, penetra numa região em que existe um campo elétrico uniforme \\(\\vec{E}\\), que é paralelo à trajetória RS. O gráfico que melhor representa o módulo da componente horizontal da velocidade da esfera V<sub>h</sub>, em função do tempo t, é:")
# Q43: alternativas desenhadas A-D (cada imagem original trazia duas alternativas)
x=P.por[43]
if not any(i["arquivo"]=="img/Q043_altA.png" for i in x["imagens"]):
    D=P.d+"/img/"; a=Image.open(D+"Q043_img2.png"); b=Image.open(D+"Q043_img3.png")
    a.crop((0,0,a.width,534)).save(D+"Q043_altA.png"); a.crop((0,534,a.width,a.height)).save(D+"Q043_altB.png")
    b.crop((0,0,b.width,477)).save(D+"Q043_altC.png"); b.crop((0,477,b.width,b.height)).save(D+"Q043_altD.png")
    base=[i for i in x["imagens"] if i["arquivo"]=="img/Q043_img1.png"]
    x["imagens"]=base+[{"id":k,"arquivo":f"img/Q043_alt{L}.png","pagina":28,"bbox":[127.4,315.6,365.7,787.0]} for k,L in enumerate("ABCD",2)]
    for k,L in enumerate("ABCD",2): P.alt(43,L)["texto"]="{{img:%d}}"%k
# Q45: expoentes das alternativas
for L,n in zip("ABCD",(6,5,4,3)): P.setf(45,L,f"10<sup>{n}</sup>")
# Q49: fórmulas transcritas (imagens eram a caixa de equações, "x, y" e as alternativas)
quita_imgs(P,49,{f"img/Q049_img{k}.png" for k in range(1,7)},
 "Ao acompanhar o comportamento de duas variáveis em diferentes eventos experimentais, foram estabelecidas as seguintes funções:\n\n\\(\\log_3(3x+y)=2\\)  e  \\(3^{-2y}=\\dfrac{1}{3^{(4+x)}}\\)\n\nSe o par ordenado (x, y) sinaliza os valores que atendem, simultaneamente, ambas as situações em estudo, é **CORRETO** afirmar que:",
 {"A":"\\(y=\\sqrt[3]{x^{2}}\\)","B":"\\(x=\\sqrt[3]{y^{2}}\\)","C":"\\(y=\\dfrac{2}{3}x\\)","D":"\\(x=\\dfrac{2}{3}y\\)"})
P.save(); print("P6255 ok")

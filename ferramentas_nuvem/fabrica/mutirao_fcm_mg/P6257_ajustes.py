#!/usr/bin/env python3
# FCM-MG 2021/1 Medicina (P6257): ligações de texto-base, parágrafos partidos, expoentes, sublinhados, poema em 2 colunas, itens I-IV da Q46.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg")
from _aj_util import *
P=Prova("P6257")
# cabeçalhos de seção ("QUÍMICA - QUESTÕES DE 16 A 25" etc.) não são texto de apoio
for t in ("P6257-T6","P6257-T7","P6257-T8","P6257-T9"): P.desliga_apaga(t)
# T5: introdução às obras literárias vale para as questões 11 a 15
P.tbrep("P6257-T5","*O encontro marcado*,\n\nde Fernando Sabino.","*O encontro marcado*, de Fernando Sabino.")
P.liga("P6257-T5",[11,12,13,14,15])
P.junta()
# Q9: palavra grifada (sublinhada) em cada alternativa
P.setf(9,"A","“Outra vez eu corri <u>até</u> o fim da praça, e lá de longe olhei para trás.”")
P.setf(9,"B","“[...] havia sempre tanta gente e <u>tanto</u> movimento na casa [...]”")
P.setf(9,"C","“[...] às vezes <u>até</u> se esqueciam da existência dele.”")
P.setf(9,"D","“Nunca tinha visto <u>tanto</u> sangue.”")
# versos das alternativas (quebras de linha como na prova)
L=lambda *v:"  \n".join(v)
P.setf(11,"A",L("Mas não foi pelas gorjetas, não,","que vim pedir remoção:","é porque tem menos trabalho","que quero vir para Santo Amaro;","aqui ao menos há mais gente","para atender a freguesia,","para botar a caixa cheia","dentro da caixa vazia."))
P.setf(11,"B",L("Vejo agora: não é fácil","seguir essa ladainha;","entre uma conta e outra conta,","entre uma e outra ave-maria,","há certas paragens brancas","de planta e bicho vazias,","vazias até de donos,","e onde o pé se descaminha."))
P.setf(11,"D",L("vejo-o dentro de uma fábrica:","se está negro não é lama,","é graxa de sua máquina,","coisa mais limpa que a lama","do pescador de maré","que vemos aqui, vestido","de lama da cara ao pé."))
P.setf(12,"A",L("Somos muitos Severinos","iguais em tudo na vida","na mesma cabeça grande","que a custo é que se equilibra,","no mesmo ventre crescido","sobre as mesmas pernas finas","e iguais também porque o sangue","que usamos tem pouca tinta."))
P.setf(12,"B",L("E belo porque com o novo","todo o velho contagia.","— Belo porque corrompe","com sangue novo a anemia.","— Infecciona a miséria","com vida nova e sadia.","— Com oásis, o deserto,","com ventos, a calmaria."))
P.setf(12,"C",L("— É uma cova grande","para tua carne pouca,","mas a terra dada","não se abre a boca."))
P.setf(12,"D",L("— Vou explicar rapidamente,","logo compreenderá:","como aqui a morte é tanta,","vivo de a morte ajudar."))
# Q32: poema em duas colunas (o extrator intercalou as linhas das colunas)
x=P.por[32]; i=x["enunciado"].index("O poema refere-se")
x["enunciado"]=("Leia e analise o poema a seguir.\n\n**Casamento dos Buritis**  \n*Paulo Robson de Souza*\n\n"+L("O garoto buriti","Sonhava em crescer bastante","Encontrar a sua amada","E, no anual rompante,","Espalhar-se nas veredas,","Formar seu lindo semblante.")+"\n\n"+L("Na lagoa de águas mornas","Crescia todo encharcado,","Sonhando em ter o mais belo","Cacho de flores dourado","Durante as águas de março","(...)")+"\n\n{{fonte:1}}\n\n"+x["enunciado"][i:])
P.rep(32,"B","Cerrado*.*","Cerrado.")
# Q41: expoentes perdidos
P.rep(41,"enunciado","distância da ordem de 1017 km","distância da ordem de 10<sup>17</sup> km")
P.rep(41,"enunciado","da ordem de 1030 kg, que 1 ano corresponde a 107 s e que a constante de gravitação universal é, -10  \n2 2  \naproximadamente, 10 N.m /kg .","da ordem de 10<sup>30</sup> kg, que 1 ano corresponde a 10<sup>7</sup> s e que a constante de gravitação universal é, aproximadamente, 10<sup>-10</sup> N.m<sup>2</sup>/kg<sup>2</sup>.")
# Q46: itens I-IV (caixa de texto) não vieram
P.rep(46,"enunciado","{{img:1}}\n\nSeguindo","{{img:1}}\n\nAs etapas envolvidas no processo, ilustradas na figura, indicam que:\n\nI. Cada um dos discos obtidos foi dividido em três setores circulares.  \nII. 4 setores circulares sobrepostos dois a dois são costurados ao longo do raio e do comprimento, formando um cone.  \nIII. A peça confeccionada é recortada a 6cm de seu vértice e costurada numa linha paralela ao diâmetro do cone.  \nIV. Uma das peças obtidas fornece a máscara projetada.\n\nSeguindo")
P.save(); print("P6257 ok")

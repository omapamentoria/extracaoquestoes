from cu import *
o='P0789-Q047'
bx=[(160,268,500,575),(583,268,915,575),(160,590,500,890),(583,595,915,895),(160,900,500,1200)]
ps=[crop(o,19,b,'g%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'O actínio-225 é obtido artificialmente e tem tempo de meia-vida igual a 10 dias. Isso significa que, a cada 10 dias, a quantidade dessa espécie radioativa em uma amostra cai à metade. Sendo assim, nanobombas contendo uma quantidade x de actínio-225, após 10 dias, passam a conter uma quantidade x/2, após mais 10 dias, passa a conter x/4 e assim por diante.\n\nEntre os gráficos representados abaixo, o que mostra a variação da atividade radioativa do actínio-225 em função do tempo, está na alternativa:',
 ['{{imgx:%d}}'%i for i in range(1,6)],remove=[1,2,3,4],extra=ps,motivo='alternativas são 5 gráficos desenhados (atividade do actínio-225 × tempo): um recorte por alternativa, nítido, feito da página 19 (a extração tinha só 4 imagens soltas); texto conferido; gabarito E (queda exponencial) bate com o gráfico E')

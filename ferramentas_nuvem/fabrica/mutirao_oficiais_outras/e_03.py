from e_lib import *
# P2354-Q036 cruzamento
o='P2354-Q036'
f=crop(o,5,(358,262,668,575),'fig')
gs=[crop(o,5,b,n) for b,n in [((100,672,420,988),'A'),((100,1008,420,1322),'B'),((552,672,878,988),'C'),((552,1008,878,1322),'D')]]
quest(o,'Vários carros chegam a um cruzamento entre duas vias. A seta à frente de cada carro está informando se ele fará uma curva à direita, à esquerda ou se seguirá em frente após o cruzamento, conforme indicado na figura.\n\n{{imgx:1}}\n\nDepois que todos os carros passarem pelo cruzamento, uma configuração que fornece uma possível disposição na qual todos os carros apareçam nesse campo de visualização é',
 ['{{imgx:%d}}'%i for i in range(2,6)],remove=[1,2,3,4,5],extra=[f]+gs,motivo='conferido no recorte: figura do cruzamento e as 4 alternativas A–D (uma figura cada) recortadas da página 5 na ordem A–D; as 5 imagens do extrator estavam fora de ordem e a alternativa A vazia')
# P2354-Q059 gráficos
o='P2354-Q059'
gs=[crop(o,14,b,n) for b,n in [((100,628,430,862),'A'),((100,885,430,1112),'B'),((550,628,882,862),'C'),((550,885,882,1112),'D')]]
quest(o,'O técnico de um maratonista está monitorando os tempos obtidos pelo atleta em seu treinamento. Ele registrou o tempo gasto e a distância percorrida durante uma sessão de treinos, conforme indicado. Em seguida, observou que o tempo gasto era diretamente proporcional à distância percorrida.\n\n| **Distância percorrida *d* (km)** | **Tempo gasto *t* (min)** |\n|---|---|\n| 6 | 18 |\n| 10 | 30 |\n| 14 | 42 |\n| 18 | 54 |\n\nPara divulgação impressa desses resultados, optaram pela apresentação dos dados observados em um gráfico cartesiano, mostrando a distância percorrida *d* e o tempo gasto *t*.\n\nQual gráfico representa a relação entre a distância percorrida *d* e o tempo gasto *t*?',
 ['{{imgx:%d}}'%i for i in range(1,5)],remove=[1,2,3,4],extra=gs,motivo='conferido no recorte: tabela d/t conferida; os 4 gráficos das alternativas recortados da página 14 na ordem A–D (o extrator pôs o gráfico A como imagem do enunciado e deixou a alternativa A vazia)')
# P2354-Q057 quadro nutricional
o='P2354-Q057'
t=crop(o,13,(50,832,502,1050),'quadro')
quest(o,'A embalagem de um alimento produzido, destinado ao público juvenil, possui o seguinte quadro nutricional:\n\n{{imgx:1}}\n\nUma recomendação indica que alimentos destinados a esse público devem ter uma distribuição nutricional mais rica em carboidratos, contendo 60% dos valores diários recomendados, e mais pobre em sódio, contendo 30% dos valores diários recomendados. Um nutricionista deverá adequar a nova quantidade desses nutrientes para a mesma porção de produto e elaborar um novo quadro nutricional que atenda à recomendação.\n\nDessa forma, no novo quadro nutricional deverão constar como novas quantidades de carboidrato e de sódio, respectivamente,',
 ['120 g e 300 mg.','64 g e 350 mg.','90 g e 45 mg.','24 g e 150 mg.'],remove=[1],extra=[t],motivo='conferido no recorte: quadro nutricional completo recortado da página 13 (a imagem do extrator estava cortada) e as linhas soltas duplicadas saíram')
# P2354-Q060 gráfico
o='P2354-Q060'
g=crop(o,15,(180,250,850,625),'graf')
quest(o,'O gráfico descreve o volume de água, em milhão de metros cúbicos, presente em um reservatório, no dia 31 de dezembro nos anos de 2015 a 2017.\n\n{{imgx:1}}\n\nSuponha que em 31 de dezembro de 2018 o volume de água presente nesse reservatório registrou a mesma queda percentual que as observadas nos anos anteriores.\n\nO volume de água, em milhão de metros cúbicos, registrado em 31 de dezembro de 2018 foi',
 ['36,45.','36,00.','35,50.','35,00.'],remove=[1],extra=[g],motivo='conferido no recorte: gráfico com título e anos 2015/2016/2017 recortado da página 15 (a imagem do extrator estava sem título e sem os anos)')
# P2356
o='P2356-Q038'
g=crop(o,7,(80,190,945,992),'mapa')
quest(o,'{{imgx:1}}\n\n{{fonte:1}}\n\nA análise do mapa indica que esta prova que você está fazendo começou com os relógios',
 ['marcando a mesma hora em todo o Brasil.','marcando horas iguais em toda a Região Norte.','no Acre indicando horário mais cedo do que em Goiás.','em Minas Gerais indicando horário diferente do que no Ceará.'],remove=[1],extra=[g],motivo='conferido no recorte: mapa dos fusos com a legenda (-5 a -2 horas) recortado da página 7; a imagem do extrator estava sem a legenda')
o='P2356-Q039'
g=crop(o,8,(175,190,850,775),'graf')
quest(o,'{{imgx:1}}\n\n{{fonte:1}}\n\nO avanço da fronteira agropecuária representado no gráfico é maior em qual região?',
 ['Sul.','Nordeste.','Sudeste.','Norte.'],remove=[1],extra=[g],motivo='conferido no recorte: gráfico com título e legenda das regiões recortado da página 8 (a imagem do extrator estava sem título e sem legenda); as linhas soltas da legenda saíram do texto')
o='P2356-Q056'
g=crop(o,20,(80,190,980,755),'graf')
quest(o,'{{imgx:1}}\n\n{{fonte:1}}\n\n{{fonte:2}}\n\nNo gráfico, a proporção da população que vive em favelas apresentou',
 ['redução na África.','acréscimo na Ásia.','aumento na América Latina.','diminuição na América do Norte.'],remove=[1],extra=[g],motivo='conferido no recorte: gráfico com título, legenda 2000/2014 e eixo (%) recortado da página 20; a imagem do extrator estava sem título e sem o "(%)"')
# P2345-Q045 pizza
o='P2345-Q045'
g=crop(o,9,(50,345,502,605),'pizza')
quest(o,'Uma indústria, necessitando contratar mão de obra, elaborou um gráfico no qual apresenta a distribuição das 80 vagas que precisa preencher. Porém, ficou faltando especificar o percentual de vagas para operador de máquinas.\n\n{{imgx:1}}\n\nQuantas vagas foram oferecidas para operador de máquinas?',
 ['20','32','40','48'],remove=[1],extra=[g],motivo='conferido no recorte: gráfico de pizza com título e legenda recortado da página 9 (a imagem do extrator estava sem título e sem legenda)')
# P2368-Q060
o='P2368-Q060'
g=crop(o,15,(58,714,968,902),'quadro')
quest(o,'Uma pessoa realizou consultas em um aplicativo para verificar a distância do ponto *P*, onde se localizava, a quatro diferentes locais: *X*, *Y*, *Z* e *W*. O aplicativo que utilizou informou a distância, em centímetro, do ponto *P* a cada um desses locais e, além disso, especificou as escalas em que essas imagens foram exibidas.\n\n{{imgx:1}}\n\nQual dos quatro locais está mais próximo do ponto onde essa pessoa se localizava?',
 ['*X*','*Y*','*Z*','*W*'],remove=[1,2],extra=[g],motivo='conferido no recorte: os 4 painéis (distâncias 1, 2, 2 e 7 cm e escalas) recortados da página 15 em uma só figura; as imagens e as escalas soltas do extrator saíram')

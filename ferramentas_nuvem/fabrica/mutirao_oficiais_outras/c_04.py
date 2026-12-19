from cu import *
o='P0793-Q025'
tank=crop(o,9,(365,205,715,405),'tanque')
bx=[(112,425,305,590),(427,425,625,590),(735,425,930,590),(207,645,410,815),(655,645,860,815)]
gs=[crop(o,9,b,'g%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'Uma esfera oca de metal flutua, na água, com metade de seu volume imerso. Sabe-se que a densidade da água é de aproximadamente 1,0 g/cm<sup>3</sup> e que a pressão atmosférica é de 1,0.10<sup>5</sup> Pa.\n\nNessas condições, o gráfico que melhor representa o perfil da distribuição da pressão total, ao longo da linha horizontal XY, abaixo da esfera, é\n\n{{imgx:1}}',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1,2,3,4,5],extra=[tank]+gs,motivo='figura do tanque com a esfera e a linha XY recortada da página 9; alternativas A–E são 5 gráficos (Pressão × posição de X a Y), um recorte por alternativa; o título "GEOGRAFIA" da próxima seção que veio colado na alternativa saiu; gabarito E (pressão constante à mesma profundidade) bate com o gráfico E')

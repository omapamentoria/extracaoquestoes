from cu import *
o='P0807-Q012'
f=crop(o,7,(226,214,882,534),'figs')
bx=[(155,640,405,815),(155,880,405,1055),(160,1095,410,1270),(615,640,865,815),(618,882,868,1058)]
gs=[crop(o,7,b,'alt%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'Observe as imagens para responder à questão proposta.  \nAo se recortar a figura 1, obteve-se a figura 2.\n\n{{imgx:1}}\n\n(Fonte: Clip-Art)\n\nAssinale a alternativa que apresenta o complemento correto da figura 2 para se refazer a figura 1.',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1,2,3,4,5,6],fontes=[],extra=[f]+gs,motivo='figuras 1 e 2 e as 5 alternativas (recortes da figura) recortadas da página 7, um recorte por alternativa na ordem A–E; as 6 imagens do extrator estavam fora de ordem e saíram; fonte posta como texto')

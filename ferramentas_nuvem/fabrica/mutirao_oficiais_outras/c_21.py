from cu import *
o='P0809-Q014'
f=crop(o,6,(488,138,600,235),'tetraedro')
bx=[(150,305,365,495),(150,533,365,718),(645,280,862,465),(645,495,912,595),(645,668,965,765)]
gs=[crop(o,6,b,'alt%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'O sólido representado na figura é um tetraedro regular.\n\n{{imgx:1}}\n\nAssinale a alternativa que apresenta uma planificação de um tetraedro regular, em que cada lado comum a dois triângulos representa uma aresta do tetraedro.',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1,2,3,4,5,6],extra=[f]+gs,motivo='tetraedro e as 5 planificações A–E recortados da página 6, um recorte por alternativa (as imagens do extrator estavam sem rótulo e foram descartadas); o título "HISTÓRIA" da seção seguinte saiu; gabarito D (4 triângulos em faixa) bate')

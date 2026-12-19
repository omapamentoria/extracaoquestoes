from cu import *
o='P0803-Q010'
fg=crop(o,6,(478,190,616,278),'retangulo')
bx=[(133,338,328,452),(133,488,402,602),(133,630,378,744),(623,340,868,454),(623,488,892,602)]
gs=[crop(o,6,b,'alt%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'Um quebra-cabeça é composto por apenas três peças que, quando encaixadas corretamente, formam o retângulo da figura.\n\n{{imgx:1}}\n\nAssinale a alternativa que apresenta as três peças que permitem montar esse quebra-cabeça.',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1,2,3,4],extra=[fg]+gs,motivo='retângulo (tabela vazia no extrator) e as 5 alternativas de três peças desenhadas recortados da página 6, um recorte por alternativa na ordem A–E; as imagens do extrator (só 4, incompletas) saíram')

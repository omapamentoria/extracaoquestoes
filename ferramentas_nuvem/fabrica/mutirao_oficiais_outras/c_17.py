from cu import *
o='P0805-Q006'
h=crop(o,4,(145,462,997,502),'cab')
rows=[(505,655),(660,808),(814,961),(967,1115),(1120,1273)]
gs=[crop(o,4,(145,a+2,997,b-2),'alt%d'%(i+1)) for i,(a,b) in enumerate(rows)]
quest(o,'Assim como qualquer atleta, um jogador de futebol deve tomar muitos cuidados em relação à sua dieta e hábitos alimentares, pois o que ele ingere no dia a dia fará grande diferença para o rendimento nos treinos, para a recuperação do corpo e nos dias de jogo.\n\nSe o jogador não se organizar em relação à sua dieta e suplementação, poderá perder força, rendimento e velocidade dentro do campo.\n\nUma alimentação balanceada deve apresentar alguns itens, como:\n\n| I. | Carboidratos |\n|---|---|\n| II. | Proteínas |\n| III. | Gorduras |\n| IV. | Vitaminas e Minerais |\n\n(http://www.anutricionista.com/como-deve-ser-o-cardapio-de-um-jogador-de-futebol.html Acesso em: 14.02.2014. Adaptado)\n\nConsiderando os quatro itens mencionados no texto, assinale a alternativa que exemplifica cada um deles, respectivamente.\n\n{{imgx:1}}',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1],fontes=[],extra=[h]+gs,motivo='quadro de alternativas (fórmulas estruturais desenhadas, em 4 colunas I–IV) recortado linha a linha da página 4: cabeçalho I–IV no enunciado e uma linha por alternativa A–E; tabela embaralhada do extrator saiu; fonte posta como texto')

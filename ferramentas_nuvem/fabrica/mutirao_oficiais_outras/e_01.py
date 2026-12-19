from e_lib import *
M={
'P2330-Q003':'quadro de 7 fontes (70,6/7,6/1,1/11,3/4,4/2,4/2,6) conferido linha a linha',
'P2330-Q025':'quadro altura/tempo (5-1, 20-2, 45-3) conferido',
'P2341-Q045':'quadro de comidas por região conferido, 5 colunas e pratos iguais ao recorte',
'P2343-Q007':'propaganda do hotel é a própria figura, fica como imagem; texto do enunciado conferido',
'P2345-Q034':'quadro de planos (imagem) e tabela de idades conferidos',
'P2345-Q035':'tabela de preços (imagem) conferida',
'P2345-Q040':'imagens do tambor e das alternativas A–D (decágono, estrela, zigue-zague, círculo) na ordem certa',
'P2352-Q010':'infográfico é a própria figura (imagem); texto e alternativas conferidos, hífen de sub-representadas correto',
'P2354-Q052':'tabela dos hotéis (imagem) conferida; alternativas A–D conferidas',
'P2354-Q053':'quadro de refugiados/mortos dos 8 países conferido linha a linha',
'P2354-Q055':'quadro de lanches (preço e quantidade) conferido',
'P2360-Q032':'tabela escola/salas conferida',
'P2360-Q046':'tabela massa/dosagem conferida',
'P2362-Q017':'pirâmide é a própria figura (imagem completa)',
'P2362-Q020':'tabela nutricional (imagem) completa e conferida',
'P2366-Q027':'quadro de técnicas de atração é a figura (imagem completa)',
'P2368-Q041':'figura do toldo completa (imagem); quadro de comprimentos conferido',
'P2368-Q042':'quadro das 4 promoções (imagem) completo',
'P2368-Q043':'tabela de IMC por escola conferida linha a linha',
'P2368-Q044':'gráfico de linha do tomate é a figura (imagem com título e valores)',
}
for o,m in M.items(): marca(L,o,'conferido no recorte: '+m)

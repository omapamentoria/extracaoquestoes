# UFRGS 2014: GEO Q68 (quadro e imagem, conferido) e LIT Q45 (titulo do conto sem espacos).
import sys,re; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
motivo("P9083",68,"quadro da taxa de crescimento é figura (img 1), conferido no recorte da pág. 9 (UFRGS/05)")
qf,qs,por=prova("P9087"); q=por[45]
assert "ex-mágicodaTabernaMinhota" in q["enunciado"]
q["enunciado"]=q["enunciado"].replace("ex-mágicodaTabernaMinhota","ex-mágico da Taberna Minhota")
motivo("P9087",45,"título do conto 'O ex-mágico da Taberna Minhota' sem espaços no extrator; corrigido pelo PDF (hífen de 'ex-mágico' é do termo) (UFRGS/05)")
salva(qf,qs)

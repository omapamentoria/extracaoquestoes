# Trocas gerais (geral_subs.json, gerado por gera_geral.py): palavra partida em dois parágrafos e itálico partido pela quebra de linha.
import sys,json; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *
S=json.load(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa/geral_subs.json'))
for o,v in S.items(): addsub(o,'palavra/itálico partido pela quebra de linha (-\\n\\n ou -* *) juntado',*[(a,b) for a,b in v])

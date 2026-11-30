# Lacunas (traços) que o extrator perdeu em questões "As lacunas do texto devem ser preenchidas": recolocadas pela estrutura da frase
# e pelo número de termos de cada alternativa (conferido: cada alternativa tem tantos termos quanto lacunas).
import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
from eins import add
B='________'
def L(o,n,*subs): add(o,motivo=f'{n} lacunas (traços) perdidas pelo extrator, recolocadas conforme as alternativas ({n} termos cada)',statement_sub=[[a,b] for a,b in subs])
L('P6055-Q028',3,(r"tem\s*número de bases",f"tem {B} número de bases"),(r"associou-se a um\s*,\s*que orientou a síntese de uma cadeia polipeptídica com\s*aminoácidos\.",f"associou-se a um {B}, que orientou a síntese de uma cadeia polipeptídica com {B} aminoácidos."))
L('P6055-Q034',3,(r"Kw,\s*com a elevação",f"Kw, {B} com a elevação"),(r"autoionização da água\s*energia",f"autoionização da água {B} energia"),(r"um processo\s*\.",f"um processo {B}."))
L('P6060-Q029',2,(r"ambiente\s*e os produtos",f"ambiente {B} e os produtos"),(r"foram\s*\.",f"foram {B}."))
L('P6060-Q035',3,(r"químicas\s*e \. Eles são\s*ao ambiente",f"químicas {B} e {B}. Eles são {B} ao ambiente"))
L('P6064-Q033',3,(r"ocorre\s*da temperatura",f"ocorre {B} da temperatura"),(r"em água é\s*e sua solubilidade com",f"em água é {B} e sua solubilidade {B} com"))
L('P6073-Q035',2,(r"desidratação\s*,\s*em que a espécie química representada por\s*atua",f"desidratação {B}, em que a espécie química representada por {B} atua"))
L('P6088-Q026',4,(r"ao filo\s*e pode reproduzir-se de forma por regeneração",f"ao filo {B} e pode reproduzir-se de forma {B} por regeneração"),(r"o animal morre porque\s*por \.",f"o animal morre porque {B} por {B}."))
L('P6088-Q032',2,(r"ânion fosfato,\s*\.",f"ânion fosfato, {B}."),(r"classificado como óxido\s*\.",f"classificado como óxido {B}."))
L('P6096-Q032',2,(r"é um processo\s*e a sua entalpia",f"é um processo {B} e a sua entalpia"),(r"dissolução\)\s*é\s*\.",f"dissolução) é {B}."))
L('P6101-Q034',2,(r"é o\s*e o composto que apresenta",f"é o {B} e o composto que apresenta"),(r"mais alto é o\s*\.",f"mais alto é o {B}."))
add('P6069-Q010',motivo='lacuna (traço) perdida pelo extrator: "o ______ resultou"',statement_sub=[[r"movimentos literários anteriores, o resultou",f"movimentos literários anteriores, o {B} resultou"]])

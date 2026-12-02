# Correções das pendentes de 2021 (cadernos de Natureza/Humanas e Matemática), lidas no recorte da página.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
from fc import add
ALL="(?s)\\A.*\\Z"
def M(s): return '\\('+s+'\\)'
for o in ('P6767-Q020','P6769-Q019'):
    add(o,motivo='símbolo π (ligações do tipo π) lido no recorte; título da seção seguinte (CIÊNCIAS HUMANAS) tirado da alternativa D',
        texto_sub=[["\\(cid:83\\)","π"],["\\s*\\*\\*CIÊNCIAS HUMANAS\\*\\*",""]])
add('P6768-Q002',motivo='símbolo π lido no recorte',texto_sub=[["\\(cid:83\\)","π"]])
add('P6768-Q007',motivo='sinais < entre as raízes lidos no recorte',
    alternativas={'A':M('3<1+\\sqrt{5}<\\sqrt{10}'),'B':M('\\sqrt{10}<1+\\sqrt{5}<\\sqrt{11}'),'C':M('\\sqrt{11}<1+\\sqrt{5}<\\sqrt{13}'),'D':M('\\sqrt{13}<1+\\sqrt{5}<4')})
add('P6768-Q009',motivo='símbolos (expoentes, índices e sinais) conferidos com o recorte: texto está correto')
add('P6770-Q002',motivo='índices a1, a2, a3, a9, a7 lidos no recorte',
    statement_sub=[[ALL,"Considere a progressão aritmética cujos primeiros termos são "+M('a_{1}=11')+", "+M('a_{2}=21')+", "+M('a_{3}=31')+".\n\nQuanto vale a diferença "+M('a_{9}-a_{7}')+"?"]])
add('P6770-Q003',motivo='frações de π lidas no recorte',
    statement_sub=[[ALL,"Seja "+M('x=12\\cos\\left(\\dfrac{16\\pi}{3}\\right)+6\\operatorname{sen}\\left(\\dfrac{\\pi}{6}\\right)')+".\n\nAssinale o valor de x:"]],
    alternativas={'A':'–3','B':'–1','C':'0','D':'π'})
add('P6770-Q004',motivo='raízes das alternativas lidas no recorte',
    alternativas={'A':M('a=3b'),'B':M('b=3a'),'C':M('a=b\\sqrt{3}'),'D':M('b=a\\sqrt{3}')})
add('P6770-Q010',motivo='expoentes, coordenadas e equações lidos no recorte',
    statement_sub=[[ALL,"A equação "+M('x^{2}+y^{2}=5')+" admite exatamente 8 soluções inteiras distintas. Uma delas é (2,1), ou seja, "+M('x=2')+" e "+M('y=1')+".\n\nObserve que contamos (1,2) e (2,1) como soluções distintas e que soluções com coordenadas negativas como (–1,2) ou (1, –2) também devem ser contadas.\n\nQuantas soluções inteiras distintas admite a equação "+M('x^{2}+y^{2}=65')+"?"]])
# --- Matemática 2021: conferidos todos os 20 enunciados/alternativas com a página; ajustes
add('P6768-Q001',motivo='capa (GRUPOS 1 e 3 / GABARITO / data) tinha entrado no enunciado; removida',statement_sub=[["(?s)\\A\\*\\*GRUPOS 1 e 3\\*\\*\\s+\\*\\*GABARITO\\*\\*\\s+\\*\\*1 de novembro de 2020\\*\\*\\s+",""]])
add('P6770-Q001',motivo='capa (GRUPOS 2, 4 e 5 / GABARITO / data) tinha entrado no enunciado; removida',statement_sub=[["(?s)\\A\\*\\*GRUPOS 2, 4 e 5\\*\\*\\s+\\*\\*GABARITO\\*\\*\\s+\\*\\*1 de novembro de 2020\\*\\*\\s+",""]])
add('P6768-Q004',motivo='alternativa D (2/√3) lida no recorte',alternativas={'A':'2','B':'3','C':'6','D':M('2/\\sqrt{3}')})
add('P6768-Q005',motivo='alternativas com raiz lidas no recorte',alternativas={'A':'1/4','B':M('1/\\sqrt{5}'),'C':'1/2','D':M('1/\\sqrt{2}')})
add('P6770-Q005',motivo='alternativas com raiz lidas no recorte',alternativas={'A':'12','B':'6'+M('\\sqrt{3}'),'C':'4'+M('\\sqrt{6}'),'D':'8'+M('\\sqrt{2}')})

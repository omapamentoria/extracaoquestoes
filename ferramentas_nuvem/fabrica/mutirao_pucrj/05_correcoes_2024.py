# Correções das pendentes de 2024 (grupos 3, 4 e 5), lidas no recorte da página.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
from fc import add
ALL="(?s)\\A.*\\Z"
def M(s): return '\\('+s+'\\)'
for o in ('P6791-Q015','P6793-Q015','P6795-Q017'):
    add(o,motivo='alternativas A e C idênticas no próprio PDF (conferido ampliando a página): cópia fiel mantida')
for o in ('P6791-Q022','P6793-Q022'):
    add(o,motivo='o que sobrava depois das alternativas era só a marca d\'água RASCUNHO e a seta "Continua" (imagem 1); removidos',apos_alternativas='',remove_imagens=[1])
add('P6795-Q001',motivo='f: R→R, g(x)=x/2−3/2 e rótulos do gráfico lidos no recorte; figura mantida',
    statement_sub=[[ALL,"Seja *f* : "+M('\\mathbb{R}\\to\\mathbb{R}')+" a função cujo gráfico está mostrado abaixo. Seja *g* a função definida por "+M('g(x)=\\dfrac{1}{2}x-\\dfrac{3}{2}')+".\n\n{{img:1}}\n\nQuantas soluções **reais** no intervalo fechado [-2,4] tem a equação *f*(*x*) = *g*(*x*)?"]])
add('P6795-Q006',motivo='intervalo, frações e raízes lidos no recorte (questão ANULADA pelo vestibular: carimbo no PDF com gabarito)',
    statement_sub=[[ALL,"Seja "+M('\\theta\\in\\left[\\dfrac{\\pi}{4},\\dfrac{3\\pi}{8}\\right]')+" tal que "+M('\\operatorname{sen}(2\\theta)=\\dfrac{1}{3}')+".\n\nQual é o valor de "+M('\\cos(2\\theta)')+"?"]],
    alternativas={'A':M('-\\dfrac{\\sqrt{2}}{3}'),'B':M('-\\dfrac{2\\sqrt{2}}{3}'),'C':M('\\dfrac{\\sqrt{5}}{3}'),'D':M('\\dfrac{1+\\sqrt{2}}{3}'),'E':M('\\sqrt{\\dfrac{2}{3}}')})

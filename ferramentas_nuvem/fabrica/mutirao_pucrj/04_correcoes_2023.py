# Correções das pendentes de 2023 (lidas no recorte da página; cópia fiel). Grava em correcoes/pucrj.json
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
from fc import add
ALL="(?s)\\A.*\\Z"
def M(s): return '\\('+s+'\\)'
# --- triângulo ABC, ângulo ABO (P6781 Q012, P6783 Q012, P6785 Q014)
ST12="Uma placa fina tem distribuição de massa uniforme possuindo a forma de um triângulo isósceles de vértices *ABC*, com "+M('\\widehat{ABC}=90^{\\circ}')+". Seja *O* o centro de massa desse triângulo.\n\nO ângulo "+M('\\widehat{ABO}')+", em graus, vale"
for o in ('P6781-Q012','P6783-Q012','P6785-Q014'):
    add(o,motivo='ângulos ABC e ABO eram símbolos desenhados; lidos no recorte; hífens de quebra de linha desfeitos',statement_sub=[[ALL,ST12]])
# --- reagente de Tollens (P6781 Q022, P6783 Q022, P6785 Q025)
AG='\\mathrm{Ag(NH_{3})_{2}^{+}}'
ST22="O reagente de Tollens é usado em análise orgânica para diferenciar aldeídos de cetonas. O reagente é preparado com íons prata em meio amoniacal, e a equação de formação do íons Ag(NH<sub>3</sub>)<sub>2</sub><sup>+</sup> é dada por:\n\n"+M('\\mathrm{Ag^{+}_{(aq)} + 2\\,NH_{3(aq)} \\rightleftharpoons Ag(NH_{3})_{2}^{+}{}_{(aq)}}')+"\n\nA equação da constante de equilíbrio K da reação de formação da espécie Ag(NH<sub>3</sub>)<sub>2</sub><sup>+</sup> é"
A22={'A':M('\\dfrac{[\\mathrm{Ag^{+}}]}{[\\mathrm{NH_{3}}]\\,['+AG+']}'),'B':M('\\dfrac{[\\mathrm{NH_{3}}]^{2}\\,['+AG+']}{[\\mathrm{Ag^{+}}]}'),
     'C':M('\\dfrac{[\\mathrm{Ag^{+}}]\\,[\\mathrm{NH_{3}}]}{['+AG+']}'),'D':M('\\dfrac{[\\mathrm{Ag^{+}}]\\,['+AG+']}{[\\mathrm{NH_{3}}]^{2}}'),
     'E':M('\\dfrac{['+AG+']}{[\\mathrm{Ag^{+}}]\\,[\\mathrm{NH_{3}}]^{2}}')}
for o in ('P6781-Q022','P6783-Q022','P6785-Q025'):
    add(o,motivo='equação de equilíbrio e frações das alternativas (colchetes desenhados) lidas no recorte',statement_sub=[[ALL,ST22]],alternativas=A22)
# --- tabela do milagre econômico: fica como imagem (P6777 Q040, P6781 Q040, P6783 Q040, P6785 Q045)
for o in ('P6777-Q040','P6781-Q040','P6783-Q040','P6785-Q045'):
    add(o,motivo='quadro (tabela) conferido no recorte: fica como imagem, enunciado e alternativas conferidos')
# --- esquema da hidrogenação: rótulo H2 / Ni entre as duas figuras
add('P6777-Q023',motivo='rótulos H2 e Ni da seta da reação (soltos no texto) conferidos no recorte; figuras mantidas',
    statement_sub=[["\\{\\{img:1\\}\\}\\n\\nH\\n\\n2\\n\\nNi\\n\\n\\{\\{img:2\\}\\}","{{img:1}}\n\n"+M('\\xrightarrow[\\mathrm{Ni}]{\\mathrm{H_{2}}}')+"\n\n{{img:2}}"]])
# --- cubo e prisma (P6785 Q006)
add('P6785-Q006',motivo='raízes de índice 4 e frações das alternativas lidas no recorte',
    statement_sub=[[ALL,"Seja ***a*** > 0. Considere um cubo com aresta medindo ***a*** e um prisma reto com altura ***a*** cuja base é um triângulo equilátero com lado medindo 2.\n\nSe o volume do cubo é igual ao volume do prisma, qual é o valor de ***a***?"]],
    alternativas={'A':M('\\dfrac{\\sqrt[4]{3}}{2}'),'B':M('2\\sqrt[4]{3}'),'C':M('\\dfrac{\\sqrt{3}}{2}'),'D':M('\\sqrt{3}'),'E':M('\\sqrt[4]{3}')})
# --- árvore das plantas (P6778 Q011): a imagem 2 era só um pedaço da tabela das alternativas
add('P6778-Q011',motivo='imagem 2 era um pedaço da tabela das alternativas (colunas II e III): removida; alternativas (tabela) lidas no recorte; figura mantida',remove_imagens=[2],
    statement_sub=[[ALL,"A sobrevivência das plantas em diferentes ambientes é resultado do surgimento de uma diversidade de características durante a evolução dessas espécies. Na Figura abaixo, estão representados os grupos de plantas, numerados de acordo com algumas dessas características.\n\n{{img:1}}\n\n{{fonte:1}}\n\nOs grupos de plantas representados em I, II, III, IV e V apresentam, respectivamente, as seguintes características evolutivas:"]],
    alternativas={'A':'embrião protegido; tecido vascular; flores; sementes; frutos','B':'embrião protegido; crescimento apical; sementes; flores; frutos','C':'crescimento apical; sementes; tecido vascular; flores; frutos','D':'embrião protegido; crescimento apical; tecido vascular; sementes; frutos','E':'tecido vascular; embrião protegido; crescimento apical; flores; frutos'})

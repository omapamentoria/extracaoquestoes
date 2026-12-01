# UFRGS 2023 dia 1 (P9162): Matematica Q47-Q57 e Q59 transcritas do recorte (expressoes desenhadas); Q57 graficos A-E = imagens 1,2,3,4,5 por posicao; hifens Q23/Q31 conferidos.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
qf,qs,por=prova("P9162")
def refaz(n,enun,A=None,fica=()):
    q=por[n]; q["enunciado"]=enun; q["imagens"]=[i for i in q["imagens"] if i["id"] in fica]; q["apos_alternativas"]=""
    if A: q["alternativas"]=[{"letra":L,"texto":t} for L,t in zip("ABCDE",A)]
F=lambda s:"\\("+s+"\\)"
refaz(47,"Dados "+F("a")+" e "+F("b")+" números reais positivos, considere as afirmações abaixo.\n\nI - Se "+F("a>b")+", então "+F("\\sqrt{a}>\\sqrt{b}")+".\n\nII - Para quaisquer "+F("a")+" e "+F("b")+", "+F("\\sqrt{a}+\\sqrt{b}")+" é um número irracional.\n\nIII - Para quaisquer "+F("a")+" e "+F("b")+", "+F("\\sqrt{a}+\\sqrt{b}>1")+".\n\nQuais estão corretas?")
refaz(48,"Se "+F("p=10")+" e "+F("q")+" são as raízes reais da equação "+F("x^{2}-Sx+20=0")+", então o valor de "+F("S")+" é")
refaz(49,"Em uma escola, sabe-se que "+F("\\frac{2}{5}")+" dos estudantes gostam de praticar somente o esporte A, "+F("\\frac{1}{3}")+" dos estudantes gostam de praticar somente o esporte B, e "+F("\\frac{1}{6}")+" dos estudantes gostam de praticar os esportes A e B.\n\nA fração que representa a quantidade de estudantes dessa escola que não praticam o esporte A e não praticam o esporte B é",
 [F("\\frac{1}{10}")+".",F("\\frac{1}{5}")+".",F("\\frac{2}{7}")+".",F("\\frac{1}{2}")+".",F("\\frac{9}{10}")+"."])
refaz(50,"O valor de "+F("\\log 2^{2}+\\log 2^{3}+\\log 2^{4}+\\cdots+\\log 2^{50}")+" é",
 [F("\\log 2^{1247}")+".",F("\\log 2^{1274}")+".",F("\\log 2^{1472}")+".",F("\\log 2^{59}")+".",F("\\log 8^{59}")+"."])
refaz(51,"Na figura abaixo, há dois hexágonos regulares de lado "+F("a")+" com o vértice B em comum.\n\nOs pontos A, B e C são colineares.\n\n{{img:1}}\n\nA distância entre os pontos A e C é",
 [F("\\frac{\\sqrt{3}}{4}a")+".",F("\\frac{\\sqrt{3}}{2}a")+".",F("\\sqrt{3}a")+".",F("2\\sqrt{3}a")+".",F("3\\sqrt{3}a")+"."],fica=(1,))
refaz(52,"Na figura abaixo, há três círculos tangentes externamente, com centros colineares.\n\nAs semirretas **r** e **s** têm origem no centro **O** do primeiro círculo e são tangentes aos outros dois círculos, como mostra a figura abaixo.\n\n{{img:1}}\n\nSabendo que os dois círculos menores possuem mesma área igual a 1, a área do círculo sombreado é",
 ["9.","10.","12.",F("9\\pi")+".",F("10\\pi")+"."],fica=(1,))
refaz(53,"No retângulo ABCD, representado na figura abaixo, os três ângulos destacados com vértice em C são iguais.\n\n{{img:1}}\n\nA área do triângulo sombreado AEC, em relação à área total do retângulo, corresponde a",
 [F("\\frac{1}{2}")+".",F("\\frac{1}{3}")+".",F("\\frac{2}{5}")+".",F("\\frac{3}{5}")+".",F("\\frac{2}{3}")+"."],fica=(1,))
refaz(54,"A figura abaixo é a planificação de um sólido geométrico, composta por quatro quadrados e dois losangos, em que todas as arestas têm medida igual a 1. Os ângulos marcados na figura têm medida 60°.\n\n{{img:1}}\n\nO volume do sólido é",
 [F("\\frac{\\sqrt{3}}{6}")+".",F("\\frac{\\sqrt{3}}{4}")+".",F("\\frac{\\sqrt{3}}{2}")+".",F("\\sqrt{3}")+".",F("2\\sqrt{3}")+"."],fica=(1,))
refaz(55,"Na figura abaixo, ABCDEFGH é um cubo de aresta "+F("a")+" e M é ponto médio do segmento EH.\n\n{{img:1}}\n\nO volume da pirâmide de vértices BCGFM é",
 [F("\\frac{a^{3}\\sqrt{2}}{2}")+".",F("\\frac{a^{3}\\sqrt{2}}{3}")+".",F("\\frac{a^{3}}{2}")+".",F("\\frac{a^{3}}{3}")+".",F("\\frac{a^{3}}{4}")+"."],fica=(1,))
refaz(56,"Na figura abaixo, o triângulo ABC é equilátero de lado 4. O ponto D pertence ao lado AB, o ponto E pertence ao lado BC, o ponto F pertence ao lado AC, e os segmentos AD, BE e CF têm medida "+F("x")+".\n\n{{img:1}}\n\nA função "+F("A(x)")+" que expressa a área do triângulo equilátero DEF, para "+F("0\\le x\\le 4")+", é",
 [F("A(x)=\\frac{\\sqrt{3}}{2}(3x^{2}-6x+8)")+".",F("A(x)=\\frac{\\sqrt{3}}{2}(3x^{2}+12x+16)")+".",F("A(x)=-\\frac{\\sqrt{3}}{4}(3x^{2}+12x-16)")+".",F("A(x)=\\frac{\\sqrt{3}}{4}(3x^{2}+12x+16)")+".",F("A(x)=\\frac{\\sqrt{3}}{4}(3x^{2}-12x+16)")+"."],fica=(1,))
refaz(57,"O gráfico da função "+F("f")+" definida por "+F("f(x)=\\begin{cases}-x^{2}+4, & \\text{para } -\\infty<x\\le 1\\\\ (x-2)^{2}+2, & \\text{para } 1<x\\le 3\\\\ x, & \\text{para } 3<x<+\\infty\\end{cases}")+" é",
 ["{{img:1}}","{{img:2}}","{{img:3}}","{{img:4}}","{{img:5}}"],fica=(1,2,3,4,5))
refaz(59,"Uma biblioteca está elaborando etiquetas de identificação para os livros do acervo de tal forma que, em cada etiqueta, são usadas quatro letras distintas, de um alfabeto de 26 letras, e quatro algarismos também distintos, de 0 a 9.\n\nA figura abaixo mostra um exemplo de modelo da etiqueta produzida.\n\n{{img:1}}\n\nAssinale a alternativa que apresenta o número total de etiquetas distintas produzidas pela biblioteca.",
 [F("26+10"),F("26\\cdot 10"),F("A_{26,4}\\cdot A_{10,4}"),F("A_{26,4}+A_{10,4}"),F("10A_{26,4}+26A_{10,4}")],fica=(1,))
for n in (47,48,49,50,51,52,53,54,55,56,57,59): motivo("P9162",n,"expressões matemáticas desenhadas no PDF transcritas do recorte da página; conferidas com o gabarito (UFRGS/10)")
motivo("P9162",23,"hífens de 'Senti-me', 'piu-piu' e 'pós-acidente' são do texto — conferido (UFRGS/10)")
motivo("P9162",31,"hífens de 'encontram-se' e 'recém-inaugurado' são do texto — conferido (UFRGS/10)")
salva(qf,qs)

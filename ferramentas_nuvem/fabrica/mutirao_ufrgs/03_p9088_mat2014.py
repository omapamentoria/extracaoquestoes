# UFRGS 2014 Matematica (P9088): simbolos matematicos desenhados (sem texto no PDF) transcritos do recorte; Q40 e Q47 mantem a figura.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
qf,qs,por=prova("P9088")
def refaz(n,enun,A,fica=(),apos=""):
    q=por[n]; q["imagens"]=[i for i in q["imagens"] if i["id"] in fica]; q["enunciado"]=enun; q["apos_alternativas"]=apos
    q["alternativas"]=[{"letra":L,"texto":t} for L,t in zip("ABCDE",A)]
refaz(28,"Considere \\(a\\), \\(b\\) e \\(c\\) três números reais não nulos, sendo \\(a < b < c\\), e as afirmações abaixo.\n\n(I) \\(a + b < b + c\\)\n\n(II) \\(a^{2} < b^{2}\\)\n\n(III) \\(b - a > c - b\\)\n\nQuais afirmações são verdadeiras?",
 ["Apenas I.","Apenas II.","Apenas III.","Apenas I e II.","Apenas II e III."])
refaz(36,"A função \\(f\\), definida por \\(f(x) = 4^{-x} - 2\\), intercepta o eixo das abscissas em",
 ["\\(-2\\).","\\(-1\\).","\\(-\\frac{1}{2}\\).","0.","\\(\\frac{1}{2}\\)."])
refaz(37,"Atribuindo para \\(\\log 2\\) o valor 0,3, então os valores de \\(\\log 0{,}2\\) e \\(\\log 20\\) são, respectivamente,",
 ["\\(-0{,}7\\) e 3.","\\(-0{,}7\\) e 1,3.","0,3 e 1,3.","0,7 e 2,3.","0,7 e 3."])
refaz(38,"Considere os polinômios \\(p(x) = x^{3}\\) e \\(q(x) = x^{2} + x\\). O número de soluções da equação \\(p(x) = q(x)\\), no conjunto dos números reais, é",
 ["0.","1.","2.","3.","4."])
refaz(40,"A figura abaixo é formada por oito semicircunferências, cada uma com centro nos pontos médios dos lados de um octógono regular de lado 2.\n\n{{img:1}}\n\nA área da região sombreada é",
 ["\\(4\\pi + 8 + 8\\sqrt{2}\\).","\\(4\\pi + 8 + 4\\sqrt{2}\\).","\\(4\\pi + 4 + 8\\sqrt{2}\\).","\\(4\\pi + 4 + 4\\sqrt{2}\\).","\\(4\\pi + 2 + 8\\sqrt{2}\\)."],fica=(1,))
refaz(46,"A área de um quadrado inscrito na circunferência de equação \\(x^{2} - 2y + y^{2} = 0\\) é",
 ["\\(\\frac{1}{2}\\).","1.","\\(\\sqrt{2}\\).","2.","\\(2\\sqrt{2}\\)."])
refaz(47,"No pentágono representado no sistema de coordenadas cartesianas abaixo, os vértices possuem coordenadas inteiras.\n\n{{img:1}}\n\nAs retas suporte dos lados AE e BC interceptam-se no ponto",
 ["\\(\\left(5, \\frac{4}{3}\\right)\\).","\\(\\left(5, \\frac{5}{2}\\right)\\).","\\(\\left(5, \\frac{5}{3}\\right)\\).","\\(\\left(5, \\frac{5}{4}\\right)\\).","\\(\\left(5, \\frac{6}{5}\\right)\\)."],fica=(1,))
for n in (28,36,37,38,40,46,47): motivo("P9088",n,"expressões matemáticas desenhadas no PDF transcritas do recorte da página; conferidas com o gabarito (UFRGS/03)")
salva(qf,qs)

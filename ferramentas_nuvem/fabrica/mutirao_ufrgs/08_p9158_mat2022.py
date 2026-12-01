# UFRGS 2022 dia 1 (P9158): Matematica Q47, Q49, Q50, Q53 (expressoes desenhadas transcritas do recorte).
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
qf,qs,por=prova("P9158")
def refaz(n,enun,A=None,fica=()):
    q=por[n]; q["enunciado"]=enun; q["imagens"]=[i for i in q["imagens"] if i["id"] in fica]
    if A: q["alternativas"]=[{"letra":L,"texto":t} for L,t in zip("ABCDE",A)]
refaz(47,"Considere as seguintes afirmações sobre números reais.\n\nI. \\(\\sqrt{a^{2}+b^{2}} = a+b\\).\n\nII. \\(\\sqrt{a^{2}} = a\\).\n\nIII. Se \\(0<b<a\\), então \\(\\sqrt{ab} \\le \\dfrac{a+b}{2}\\).\n\nQuais estão corretas?")
refaz(49,"Se \\(\\log_{2}x + (\\log_{2}x)^{2} = 12\\), então o valor de \\(x\\) é",["8 ou \\(\\dfrac{1}{16}\\).","\\(\\dfrac{1}{8}\\) ou 16.","\\(-4\\) ou 3.","4 ou \\(-3\\).","\\(2^{12}\\)."])
refaz(50,"Considere o padrão de construção que fez uso de discos, conforme as figuras representadas nas etapas 1, 2 e 3, abaixo.\n\n{{img:1}}\n\nNa etapa 200, serão usados \\(n\\) discos. Seguindo esse padrão de construção, \\(n\\) é igual a",fica=(1,))
refaz(53,"Na figura abaixo, ABCD é um quadrado de lado \\(a\\) e \\(\\overset{\\frown}{AB}\\) e \\(\\overset{\\frown}{BD}\\) são arcos de circunferência.\n\n{{img:1}}\n\nA área da região sombreada é",
 ["\\(\\dfrac{a^{2}}{16}(\\pi-1)\\).","\\(\\dfrac{a^{2}}{16}(\\pi-2)\\).","\\(\\dfrac{a^{2}}{8}(\\pi-1)\\).","\\(\\dfrac{a^{2}}{4}(\\pi-2)\\).","\\(\\dfrac{a^{2}}{8}(\\pi-2)\\)."],fica=(1,))
for n in (47,49,50,53): motivo("P9158",n,"expressões matemáticas desenhadas no PDF transcritas do recorte da página; conferidas com o gabarito (UFRGS/08)")
salva(qf,qs)

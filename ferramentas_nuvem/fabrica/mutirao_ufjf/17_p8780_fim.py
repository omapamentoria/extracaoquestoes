import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8780")
q=por[11]; q["enunciado"]=q["enunciado"].replace("\\(\\widehat{√3:}\\)","\\(\\sqrt{3}\\)."); motivo("P8780",11,"raiz de 3 lida no recorte; figura da porta conferida (UFJF/17)")
q=por[14]; q["enunciado"]="- Considere \\(\\alpha\\) um ângulo do segundo quadrante no ciclo trigonométrico com \\(\\operatorname{sen}\\,\\alpha = \\frac{3}{4}\\).\n\nO valor de \\(\\operatorname{tg}\\,\\alpha\\) é igual a"
for a,t in zip(q["alternativas"],["\\(-\\frac{3\\sqrt{7}}{7}\\)","\\(-\\frac{\\sqrt{7}}{3}\\)","\\(-\\frac{\\sqrt{7}}{4}\\)","\\(\\frac{\\sqrt{7}}{4}\\)","\\(\\frac{3\\sqrt{7}}{7}\\)"]): a["texto"]=t
motivo("P8780",14,"α, sen α = 3/4 e as frações com raiz lidos no recorte (UFJF/17)")
motivo("P8780",15,"questão conferida; a 'figura descartada' era o letreiro da seção seguinte (UFJF/17)")
salva(qf,qs)

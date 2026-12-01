# UFJF 2023 PISM 3 dia 1 = P8761: Matemática Q16, Q18–Q20 lidas nos recortes; letreiros de seção colados nas alternativas E; Q10/Q15 conferidas.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8761")
for q in qs:
    for a in q["alternativas"]: a["texto"]=re.sub(r"\s*\*\*(Questões de \d+ a \d+|MATEMÁTICA|QUÍMICA|FÍSICA|BIOLOGIA|GEOGRAFIA|HISTÓRIA|LÍNGUA PORTUGUESA|LITERATURAS?)\*\*\s*$","",a["texto"]).strip()
    q["apos_alternativas"]=re.sub(r"^\s*\*\*(Questões de \d+ a \d+|MATEMÁTICA)\*\*\s*$","",q["apos_alternativas"]).strip()
q=por[16]; q["enunciado"]=("- Um quadrado mágico de tamanho 3x3 é uma tabela com nove números organizados em 3 linhas e 3 colunas de forma que obtemos sempre o mesmo resultado quando somamos os números que ocupam uma mesma linha, uma mesma coluna ou uma mesma diagonal do quadrado. O número obtido nessas somas é chamado de número mágico do quadrado. A tabela (I) é um exemplo de quadrado mágico 3x3 com número mágico 15 e a tabela (II) é um quadrado mágico incompleto:\n\n"
 "| 2 | 7 | 6 |\n|---|---|---|\n| 9 | 5 | 1 |\n| 4 | 3 | 8 |\n\n(I)\n\n| \\(x\\) | 66 | 25 |\n|---|---|---|\n|  | \\(y\\) | 24 |\n|  | 4 | \\(z\\) |\n\n(II)\n\nConsiderando o quadrado mágico (II), o valor de \\(x + y + z\\) é:")
q["imagens"]=[]
q=por[18]; q["enunciado"]="- Uma circunferência \\(C\\) possui centro \\(P(3,4)\\) e raio \\(r\\). Os pontos \\(Q(1,2)\\) e \\(R(0,7)\\) são, respectivamente, interior e exterior à circunferência \\(C\\). Que condição a medida do raio \\(r\\) dessa circunferência deve satisfazer?"
for a,t in zip(q["alternativas"],["\\(2\\sqrt{2} < r < 3\\sqrt{2}\\)","\\(\\sqrt{2} < r < \\sqrt{3}\\)","\\(8 < r < 18\\)","\\(r \\geq 3\\sqrt{3}\\)","\\(r < 2\\sqrt{2}\\)"]): a["texto"]=t
q=por[19]; q["enunciado"]="- Considere \\(p(x)\\) um polinômio de grau 4, com coeficientes reais. A soma e o produto de duas de suas raízes reais são 0 e −4, respectivamente. O coeficiente de grau 4 de \\(p(x)\\) tem valor 1, \\(p(1) = 9\\) e \\(p(0) = 8\\).\n\nSobre as raízes de \\(p(x)\\) é **CORRETO** afirmar que:"
for a,t in zip(q["alternativas"],["\\(p(x)\\) tem exatamente 2 (duas) raízes reais.","\\(p(x)\\) tem exatamente 3 (três) raízes reais.","\\(p(x)\\) tem exatamente 4 (quatro) raízes reais.","\\(p(x)\\) não tem raízes racionais.","\\(p(x)\\) não tem raiz real negativa."]): a["texto"]=t
q=por[20]; q["enunciado"]="- Considere as retas \\(r: y = 4x - 4\\) e \\(s: y + 2x = 14\\). A área do triângulo formado pelo ponto de interseção das retas \\(r\\) e \\(s\\), o ponto de interseção de \\(r\\) com o eixo-\\(y\\) (ordenadas) e o ponto de interseção de \\(s\\) com o eixo-\\(x\\) (abscissas) é:"; q["apos_alternativas"]=""
salva(qf,qs)
for n in (16,18,19,20): motivo("P8761",n,"tabelas, variáveis e expressões lidas no recorte (UFJF/18)")
motivo("P8761",10,"questão conferida; letreiro 'Questões de 11 a 15' tirado da alt. E (UFJF/18)"); motivo("P8761",15,"questão conferida; letreiros de seção tirados da alt. E (UFJF/18)")

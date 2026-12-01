import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8739")
q=por[11]; q["enunciado"]="- Considere os seguintes intervalos: \\(A = ]-5, 4]\\), \\(B = [1, 6[\\) e \\(C = [2, 3]\\).\n\nO conjunto formado por todos os números inteiros pertencentes a \\((A \\cap B) - C\\) é"
q=por[12]; q["enunciado"]="- Considere os seguintes números reais:\n\n\\(a = 0{,}0625^{-0{,}25}\\) e \\(b = 81^{0{,}5}\\)\n\nSobre os números \\(a\\) e \\(b\\), é correto afirmar que".replace("{,}",",")
for a,t in zip(q["alternativas"],["\\(a = b\\)","\\(a > b^{0,5}\\)","\\(a^{3} > b\\)","\\(a \\times b\\) é um número racional positivo.","\\(\\frac{4a}{b}\\) é um número racional maior do que 1."]): a["texto"]=t
q=por[13]; q["enunciado"]=re.sub(r"a fórmula\n\n[\s\S]*?\n\nrelaciona a energia sísmica liberada [\s\S]*?do terremoto, em que \" é uma constante positiva\.",lambda m:"a fórmula\n\n\\(\\log_{10} E = K + \\frac{3}{2} \\cdot M\\)\n\nrelaciona a energia sísmica liberada \\(E\\), medida em erg, com a magnitude \\(M\\) do terremoto, em que \\(K\\) é uma constante positiva.",q["enunciado"]); print(q["enunciado"][300:560])
for a,t in zip(q["alternativas"],["\\(\\frac{3}{7}\\)","\\(\\frac{7}{3}\\)","4","\\(10^{-6}\\)","\\(10^{6}\\)"]): a["texto"]=t
q=por[14]; q["enunciado"]="- Para cada número real \\(a \\neq -1\\), podemos considerar a função polinomial de segundo grau, de \\(\\mathbb{R}\\) em \\(\\mathbb{R}\\), dada por\n\n\\(f_{a}(x) = (a + 1)x^{2} + 3ax + 2a\\)\n\nsendo \\(\\mathbb{R}\\) o conjunto dos números reais.\n\nO conjunto formado por todos os números reais \\(a\\), para os quais \\(f_{a}(x) \\geq 0\\) para todo \\(x\\) em \\(\\mathbb{R}\\), é"
for a,t in zip(q["alternativas"],["\\([0, 8]\\)","\\(\\mathbb{R} - \\{[0, 8] \\cup \\{-1\\}\\}\\)","\\([8, +\\infty[\\)","\\([0, +\\infty[\\)","\\(]-\\infty, 0] - \\{-1\\}\\)"]): a["texto"]=t
q=por[15]; q["enunciado"]="- Observe a equação abaixo.\n\n\\((5^{x})^{(x-12)} = 25^{32}\\)\n\nSobre suas soluções, pode-se afirmar que essa equação"
q=por[18]; A=q["alternativas"]; A[2]["texto"]="O elemento com número atômico 11 possui um raio atômico maior que o elemento com número atômico 17."; A[3]["texto"]="Os símbolos desses elementos são, respectivamente, S e Cℓ."
q=por[20]; q["enunciado"]=re.sub(r"\{\{fonte:\d\}\}\n*","",q["enunciado"]); q["fontes"]=[]
salva(qf,qs)
for n,t in ((11,"intervalos conferidos"),(12,"expoentes lidos no recorte"),(13,"fórmula de Gutenberg-Richter lida no recorte"),(14,"função f_a e alternativas lidas no recorte"),(15,"equação lida no recorte"),(18,"alternativas C e D lidas no recorte"),(20,"molécula/alternativas conferidas; fontes das discursivas tiradas")): motivo("P8739",n,t+" (UFJF/23)")

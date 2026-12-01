#!/usr/bin/env python3
# UFAM: refaz correcoes/ufam.json (fórmulas/tabelas/lacunas conferidas lendo a imagem da página) e o catálogo de edições. Rodar depois do 01_prepara.py.
import json,re,sys
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica")
R="/home/user/extracaoquestoes"; C={}
def e(o,**k): C.setdefault(o,{}).update(k)
L=lambda s:"\\("+s+"\\)"
def fr(a,b): return "\\frac{%s}{%s}"%(a,b)
# --- só conferidos (nada a mudar)
for o in "P8696-Q028 P8699-Q002 P8699-Q014 P8706-Q001 P8708-Q019 P8710-Q006 P8710-Q027 P8712-Q029 P8716-Q011".split(): e(o,motivo="conferido: o 'Fonte:' é a legenda da figura")
for o in "P8696-Q040 P8700-Q013 P8700-Q017 P8712-Q010 P8712-Q036 P8713-Q035 P8716-Q033".split(): e(o,motivo="conferido: hífens são do texto original (palavras compostas/ênclise)")
for o in "P8696-Q052 P8700-Q052 P8708-Q050".split(): e(o,motivo="conferido: tabela transcrita bate com a página")
e("P8700-Q057",motivo="conferido: alternativas B e D são idênticas no PDF da prova; raiz sem chapéu")
# --- fórmulas transcritas da imagem
e("P8696-Q054",motivo="fórmulas refeitas lendo a imagem",enunciado_proprio="Sejam os pontos do plano cartesiano "+L("A(5,3)")+" e "+L("B(0,4)")+". Então as coordenadas dos pontos que dividem o segmento "+L("AB")+" em três partes de mesmo comprimento são:",
  alternativas={k:L("\\left(%s,%s\\right)"%(fr(*a),fr(*b)))+" e "+L("\\left(%s,%s\\right)"%(fr(*c),fr(*d))) for k,(a,b,c,d) in zip("ABCDE",[((5,3),(8,3),(10,3),(10,3)),((5,3),(11,3),(8,3),(10,3)),((8,3),(11,3),(10,3),(10,3)),((5,3),(11,3),(10,3),(8,3)),((5,3),(11,3),(10,3),(10,3))])})
e("P8704-Q036",motivo="tabela e fórmulas refeitas lendo a imagem",enunciado_proprio="A Lei de Hess estabelece que, para uma dada reação, a variação da entalpia é sempre a mesma, esteja essa reação ocorrendo em uma ou em várias etapas. Para exemplificar, no quadro a seguir são dadas algumas reações químicas e suas respectivas variações de entalpia de reação:\n\n| Reação | ΔH/(kJ mol<sup>−1</sup>) |\n|---|---|\n| S(s) + O<sub>2</sub>(g) → SO<sub>2</sub>(g) | −296,8 |\n| H<sub>2</sub>(g) + ½O<sub>2</sub>(g) → H<sub>2</sub>O(ℓ) | −285,8 |\n| H<sub>2</sub>(g) + S(s) → H<sub>2</sub>S(g) | −20,6 |\n\nConsidere a seguinte reação:\n\n2H<sub>2</sub>S(g) + 3O<sub>2</sub>(g) → 2H<sub>2</sub>O(ℓ) + 2SO<sub>2</sub>(g)\n\nA partir dessas informações, podemos afirmar que a variação de entalpia dessa reação é:",
  alternativas={k:v+" kJ mol<sup>−1</sup>." for k,v in zip("ABCDE",["−1206,4","−1124,0","−920,6","−603,2","−562,0"])})
e("P8704-Q039",motivo="símbolo ℓ refeito lendo a imagem",enunciado_proprio="Considere a situação na qual um estudante acidentalmente preparou uma solução de 250,0 mL de NaCℓ com uma concentração de 0,150 mol L<sup>−1</sup>, em vez de 0,250 mol L<sup>−1</sup>. O volume de água necessário para evaporar a solução para obter a concentração desejada de 0,250 mol L<sup>−1</sup> é:",
  alternativas={k:v+" L" for k,v in zip("ABCDE",["0,025","0,050","0,075","0,100","0,150"])})
e("P8699-Q035",motivo="alternativa A refeita lendo a imagem",alternativas={"A":L(fr(1,16)+"\\,p_T")})
x=lambda a:"x_%d"%a
e("P8699-Q037",motivo="alternativas refeitas lendo a imagem",alternativas={k:L(v) for k,v in zip("ABCDE",[
  "x_1+\\frac{x_2}{2}-2x_3+x_4","x_1+\\frac{x_2}{2}-2x_3-x_4","x_3-x_1-\\frac{x_2}{2}-2x_4","2x_3-x_1-\\frac{x_2}{2}-x_4","2x_3+x_1-\\frac{x_2}{2}+x_4"])})
e("P8712-Q049",motivo="alternativas refeitas lendo a imagem; número de página solto removido",statement_sub=[[r"\n\n57\Z",""]],
  alternativas={k:L(fr(a,b)+"\\text{ e }-"+fr(c,d)) for k,(a,b,c,d) in zip("ABCDE",[(57,5,108,5),(66,5,110,5),(78,7,112,7),(85,8,116,7),(92,9,118,9)])})
e("P8712-Q050",motivo="alternativas refeitas lendo a imagem",alternativas={k:L(v) for k,v in zip("ABCDE",[
  "\\sqrt{2}\\left(-\\cos\\frac{5\\pi}{4}+i\\,\\mathrm{sen}\\frac{5\\pi}{4}\\right)","\\frac{1}{\\sqrt{2}}\\left(\\cos\\frac{5\\pi}{4}-i\\,\\mathrm{sen}\\frac{5\\pi}{4}\\right)",
  "\\sqrt{2}\\left(\\cos\\frac{5\\pi}{4}-i\\,\\mathrm{sen}\\frac{5\\pi}{4}\\right)","\\frac{1}{\\sqrt{2}}\\left(\\cos\\frac{5\\pi}{4}+i\\,\\mathrm{sen}\\frac{5\\pi}{4}\\right)","\\sqrt{2}\\left(\\cos\\frac{5\\pi}{4}+i\\,\\mathrm{sen}\\frac{5\\pi}{4}\\right)"])})
mat=lambda *r:"\\begin{pmatrix}"+"\\\\".join("&".join(x) for x in r)+"\\end{pmatrix}"
e("P8713-Q058",motivo="matrizes refeitas lendo a imagem",enunciado_proprio="Considere as matrizes A e B a seguir:\n\n"+L("A="+mat(["2","1"],["0","-4"]))+"\n\n"+L("B="+mat(["3","2"],["-1","4"]))+"\n\nA matriz inversa da matriz "+L("X")+", definida pela equação:\n\n"+L("X+A=2B")+"\n\né dada por:",
  alternativas={k:L("X^{-1}="+mat([fr(*p),fr(*q)],[fr(*r),fr(*s)])+".") for k,(p,q,r,s) in zip("ABCDE",[((2,9),(1,18),(1,27),(2,27)),((2,9),(1,18),(-1,27),(2,27)),((2,9),(-1,18),(1,27),(-2,27)),((-2,9),(-1,18),(1,27),(2,27)),((2,9),(-1,18),(1,27),(2,27))])})
e("P8708-Q060",motivo="determinante refeito lendo a imagem",enunciado_proprio="Os valores de "+L("\\alpha")+", "+L("0\\le\\alpha\\le\\pi")+" de maneira que o determinante:\n\n"+L("\\begin{vmatrix}\\cos\\alpha&\\mathrm{sen}\\,\\alpha&\\cos\\alpha\\\\0&1&\\mathrm{sen}\\,\\alpha\\\\\\mathrm{sen}\\,\\alpha&\\cos\\alpha&\\mathrm{sen}\\,\\alpha\\end{vmatrix}")+"\n\nseja nulo, são:")
e("P8712-Q053",motivo="tabela refeita lendo a imagem",statement_sub=[[r"(?s)\|  \| 𝑋 𝑖.*?\| 4 \|","| 𝑋<sub>𝑖</sub> | 7 | 11 | 15 | 19 |\n|---|---|---|---|---|\n| 𝑓<sub>𝑖</sub> | 6 | 15 | 19 | 4 |"]])
e("P8716-Q036",motivo="alternativas refeitas lendo a imagem; fórmula solta removida do enunciado",statement_sub=[[r"\n\n\\\(\\frac\{.*?\}\{.*?\}\\\)\.\s*\Z",""]],
  alternativas={k:L("m(\\mathrm{H_2SO_4})="+v) for k,v in zip("ABCDE",["\\frac{m(S)\\times M(S)}{M(\\mathrm{H_2SO_4})}","\\frac{2\\times m(S)\\times M(\\mathrm{H_2SO_4})}{M(S)}","m(S)\\times M(\\mathrm{H_2SO_4})","\\frac{m(S)\\times M(\\mathrm{H_2SO_4})}{M(S)}","\\frac{m(S)+M(\\mathrm{H_2SO_4})}{M(S)}"])})
# --- lacunas
e("P8710-Q004",motivo="lacunas sublinhadas recolocadas; alternativas D e E idênticas no PDF (questão anulada no gabarito oficial)")
e("P8710-Q045",motivo="enunciado reordenado (colunas) e lacunas recolocadas",statement_sub=[[r"(?s)podemos afirmar que\n\n,\n\n\\\(\\frac\{I\}\{entre\}\\\).*?dada por ____II____ \.","podemos afirmar que ____I____, de modo que a variação da energia de interação entre a carga pontual positiva e o campo elétrico é dada por ____II____."]])
e("P8706-Q058",motivo="lacuna recolocada",statement_sub=[[r"distância de {2}\nde seus olhos","distância de ________ de seus olhos"]])
e("P8702-Q041",motivo="lacuna recolocada",statement_sub=[[r"aproximadamente {2}\nde nós","aproximadamente ________ de nós"]])
json.dump(C,open(R+"/ferramentas_nuvem/fabrica/correcoes/ufam.json","w"),ensure_ascii=False,indent=1)
# --- catálogo de edições (nome da prova completa = "UFAM ANO edição - dia N")
cat=[d for d in json.load(open(R+"/_banco/catalogo_drive2/drive2_ufam.json")) if d["papel"]=="prova"]
ED={"P8696":("PSC 3ª etapa","1"),"P8702":("PSC 1ª etapa","1"),"P8704":("PSC 2ª etapa","1"),"P8710":("PSC 3ª etapa","1"),"P8712":("PSC 3ª etapa","1"),
    "P8700":("PSI prova 1","1"),"P8699":("PSI prova 2","1"),"P8708":("PSI prova 1","1"),"P8706":("PSI prova 2","1"),"P8713":("PSI","1"),"P8716":("PSI","2")}
out=[]
for d in cat:
    if d["id"] in ED: d=dict(d,edicao=ED[d["id"]][0],dia=ED[d["id"]][1]); out.append(d)
json.dump(out,open(R+"/_banco/catalogo_drive2/2022_ufam_edicoes.json","w"),ensure_ascii=False,indent=1)
print(len(C),len(out))

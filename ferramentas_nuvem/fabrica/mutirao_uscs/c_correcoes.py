# USCS (lote "uscs"): P7334 (2021.2) e P7354-Q012. Grava em correcoes/uscs_c.json (CORR_FILE).
import sys,os,json
R="/home/user/extracaoquestoes"
os.environ["CORR_FILE"]=R+"/ferramentas_nuvem/fabrica/correcoes/uscs_c.json"
sys.path.insert(0,R+"/ferramentas_nuvem/fabrica")
json.dump({},open(os.environ["CORR_FILE"],"w"))
from mutirao_util import *
from PIL import Image
L="uscs"; IMG=R+"/ferramentas_nuvem/fabrica/mutirao_uscs/img_c/"
F=lambda a,b:"\\(\\frac{%s}{%s}\\)"%(a,b)
for q in (4,7,10,14,17,20,23,26,29,31,36,40):
    descarta_apos(L,"P7334-Q%03d"%q,"número de página do caderno (em duas colunas) que ficou depois da alternativa E; não faz parte da questão")
full(L,"P7334-Q018","Na figura, as circunferências de raios R<sub>1</sub> e R<sub>2</sub>, com R<sub>1</sub> < R<sub>2</sub>, são concêntricas.\n\n{{img:1}}\n\nPara que a área do círculo de raio R<sub>1</sub> seja o dobro da área da coroa circular limitada pelas circunferências, é preciso que a razão "+F("R_2","R_1")+" seja igual a",
     ["\\(\\sqrt{2}\\)",F("\\sqrt{10}",2),F("\\sqrt{6}",2),"\\(\\sqrt{3}\\)","2"],[2,3,4,5],"razão R2/R1 e alternativas (desenhadas no PDF) lidas no recorte; gabarito C conferido pela conta (πR1²=2π(R2²−R1²) ⇒ R2/R1=√6/2)")
im=Image.open(R+"/_banco/questoes/USCS/2021/P7334/img/Q019_img2.png"); w,h=im.size; im.crop((0,0,w,int(h*0.86))).save(IMG+"P7334_Q019_fig.png")
full(L,"P7334-Q019","A figura mostra um prisma reto cuja base é o triângulo ABC e cuja altura mede 24 cm. O ponto P está sobre a aresta \\(\\overline{AD}\\) desse prisma.\n\n{{imgx:1}}\n\nSe x é a medida do segmento \\(\\overline{DP}\\), então o valor de x para que o volume da pirâmide EFDP seja igual a um oitavo do volume do sólido BCFEPA é",
     None,[1,2],extra=[IMG+"P7334_Q019_fig.png"],motivo="traços sobre AD e DP (desenhados no PDF) lidos no recorte; o rótulo \"DP\" colado embaixo da figura foi cortado")
full(L,"P7354-Q012","Considere a progressão aritmética de primeiro termo igual a 2 e razão não nula. Sabendo que o primeiro e o terceiro termos dessa progressão aritmética iniciam, nessa ordem, uma progressão geométrica cuja razão é igual ao quarto termo da progressão aritmética, o sétimo termo dessa progressão aritmética é igual a",
     ["−2","−1","−3","\\(-\\frac{5}{2}\\)","\\(-\\frac{3}{2}\\)"],[1,2,3,4,5],"alternativas (frações desenhadas no PDF) lidas no recorte")

import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
from eins import add,crop
ALL=r"(?s)\A.*\Z"
def K(*alts): return dict(zip('ABCDE',['\\('+a+'\\)' if a else a for a in alts]))
def F(n,d): return '\\dfrac{%s}{%s}'%(n,d)
def alt_imgs(o,motivo,alts,rem,**kw): add(o,motivo=motivo,alternativas=K(*alts),remove_imagens=rem,**kw)
# --- lote 1
alt_imgs('P6055-Q043','alternativas eram frações em imagem, lidas no recorte (A 3/50, B 3/20, C 1/3, D 3/5, E 3/7)',[F(3,50),F(3,20),F(1,3),F(3,5),F(3,7)],[1,2,3,4,5])
alt_imgs('P6060-Q050','alternativas eram frações em imagem, lidas no recorte (9/4, 5/2, 21/10, 12/5, 11/5); figura mantida',[F(9,4),F(5,2),F(21,10),F(12,5),F(11,5)],[2,3,4,5,6])
alt_imgs('P6064-Q044','alternativas (logaritmos) e ℝ lidos no recorte; figura mantida',['\\log_{2} 5','\\log 4','\\log_{5} 2','\\log \\sqrt{8}','\\log 2'],[2,3,4,5,6],
    statement_sub=[[r"de em , definida por y = 5 ⋅ 2<sup>3x</sup>","de \\(\\mathbb{R}\\) em \\(\\mathbb{R}\\), definida por \\(y = 5 \\cdot 2^{3x}\\)"],[r"log<sub>10</sub> y, em função de x","\\(\\log_{10} y\\), em função de x"]])
p=crop('P6060-Q047',(505,125,750,420),'X_Q047_1.png')
alt_imgs('P6060-Q047','figura montada de 4 pedaços: recortada inteira da página; ângulos, segmentos e alternativas lidos no recorte',
    [F('n \\cdot m','\\ell \\cdot (m+n)'),F('\\ell + n + m','m \\cdot n'),F('m+n','\\ell \\cdot m \\cdot n'),F('\\ell \\cdot n \\cdot m','m+n'),F('\\ell \\cdot (m+n)','m \\cdot n')],list(range(1,10)),
    statement_sub=[[ALL,"A imagem, obtida por tomografia computadorizada, revela a presença de um tumor cerebral no ponto A. O método de triangulação sobre essa imagem indica que as medidas dos ângulos \\(A\\hat{B}C\\) e \\(A\\hat{C}B\\) são, respectivamente, 80° e 60°.\n\n{{imgx:1}}\n\n(https://drbraindrop.wordpress.com)\n\nAdotando-se tg 60º = m, tg 80º = n e utilizando-se a medida de \\(\\overline{BC}\\) igual a \\(\\ell\\), a distância do ponto A ao segmento de reta \\(\\overline{BC}\\), indicada na figura por \\(\\overline{AD}\\), será igual a"]],imagens_extra=[p],fontes=[])
# --- lote 2
alt_imgs('P6064-Q046','alternativas lidas no recorte (√15, 3√5/2, 4, 7/2, 5√3/2); figura mantida',['\\sqrt{15}',F('3\\sqrt{5}',2),'4',F(7,2),F('5\\sqrt{3}',2)],[2,3,4,5,6])
alt_imgs('P6064-Q047','função c = 20t/(t²+4) e intervalos das alternativas lidos no recorte; imagens 1 e 2 eram pedaços da fórmula',
    ['1<t<'+F(7,2),F(3,2)+'<t<'+F(7,2),F(3,2)+'<t<4',F('\\sqrt{15}',3)+'<t<\\sqrt{15}','1<t<4'],list(range(1,8)),
    statement_sub=[[ALL,"Para que uma medicação faça efeito, sua concentração no sangue precisa exceder certo valor, que é chamado de nível mínimo terapêutico. Admita que a concentração c de uma medicação no sangue, em mg/L, t horas após sua ingestão oral, seja dada pela função \\(c = \\dfrac{20t}{t^{2}+4}\\). Se o nível mínimo terapêutico dessa medicação é de 4 mg/L, o exato intervalo real de tempo previsto pela função para que esse nível seja excedido é dado por"]])
p=crop('P6064-Q048',(70,100,340,360),'X_Q048_1.png')
add('P6064-Q048',motivo='figura em dois pedaços recortada inteira da página; ângulo 12π/5 lido no recorte',remove_imagens=[1,2],imagens_extra=[p],
    statement_sub=[[ALL,"A imagem descreve o içamento de uma caixa por meio de uma corda fixada a ela e a uma roda circular de raio r = 30 cm.\n\n{{imgx:1}}\n\nConsiderando desprezível a espessura da corda durante todo o içamento, que foi concluído após um giro de \\(\\dfrac{12\\pi}{5}\\) radianos da roda, o deslocamento vertical da caixa foi de, aproximadamente,"]])
R2='\\sqrt{2}'
alt_imgs('P6069-Q036','alternativas lidas no recorte; figura mantida',['2 \\cdot m \\cdot g \\cdot R \\cdot '+R2,'4 \\cdot m \\cdot g \\cdot R \\cdot '+R2,'m \\cdot g \\cdot R \\cdot '+R2,F('m \\cdot g \\cdot R \\cdot '+R2,4),F('m \\cdot g \\cdot R \\cdot '+R2,2)],[2,3,4,5,6])
# --- lote 3
XP='x_{P}'
alt_imgs('P6069-Q039','relação f2/f1 lida no recorte; imagem 3 era só o pedaço da fração',['2{,}0','3{,}5','1{,}5','3{,}0','2{,}5'],[3],
    statement_sub=[[ALL,"A figura mostra uma mesma corda fixa em suas duas extremidades, submetida a uma força de tração de intensidade constante e vibrando de dois modos diferentes, representados pela situação 1 e pela situação 2.\n\n{{img:1}}\n\n{{img:2}}\n\nSendo f<sub>1</sub> a frequência de vibração dessa corda na situação 1 e f<sub>2</sub> a frequência de vibração na situação 2, a relação \\(\\dfrac{f_{2}}{f_{1}}\\) é igual a"]])
alt_imgs('P6069-Q042','ordenada 4/3, texto "Estando DC..." e alternativas lidos no recorte (a alternativa E estava vazia; lida no rodapé da página)',[F('4'+XP,3),F('3'+XP,2),F('5'+XP,6),F('5'+XP,9),F('2'+XP,3)],[1,3,4,5,6],
    statement_sub=[[ALL,"A reta r passa pela origem (0, 0) do sistema cartesiano de eixos ortogonais e pelos pontos A e B, de ordenadas \\(\\dfrac{4}{3}\\) e 2, respectivamente. P é um ponto de coordenadas \\((x_{P}, 2)\\) e também é colinear aos pontos A e D, como mostra a figura.\n\n{{img:2}}\n\nEstando \\(\\overline{DC}\\) contido no eixo das abscissas, a área do trapézio retângulo ABCD, em função de \\(x_{P}\\), é igual a"]])
S10='\\sqrt{10}'
alt_imgs('P6069-Q044','tg(2x) e alternativas lidos no recorte; figura mantida',['(8+'+S10+')\\ \\text{cm}','4(2+'+S10+')\\ \\text{cm}','8(2+'+S10+')\\ \\text{cm}','2(8+'+S10+')\\ \\text{cm}','2(4+3'+S10+')\\ \\text{cm}'],[2,3,4,5,6],
    statement_sub=[[ALL,"{{img:1}}\n\nABD é um triângulo retângulo com ângulo de medida α no vértice B, e ABC é um triângulo retângulo com ângulo de medida 2α no vértice C, como indica a figura.\n\nSabendo que \\(\\operatorname{tg}(2x)=\\dfrac{2\\,\\operatorname{tg}\\,x}{1-\\operatorname{tg}^{2}x}\\) e que AB = CD = 6 cm, o perímetro do triângulo BCD é igual a"]])
add('P6069-Q045',motivo='símbolo ℂ (complexos) era imagem; lido no recorte',remove_imagens=[1],
    statement_sub=[[ALL,"Se a, b e c são as três raízes da equação algébrica \\(x^{3} - 3x + 7 = 0\\) em \\(\\mathbb{C}\\), então o valor de \\((a + 1)(b + 1)(c + 1)\\) é igual a"]])
# --- lote 4
alt_imgs('P6069-Q049','texto "Sabe-se que AE..." faltava; alternativas lidas no recorte; hífen "reto- -regular" corrigido; figuras mantidas',['512\\sqrt{2}\\ \\text{cm}^{3}','1024\\sqrt{2}\\ \\text{cm}^{3}','758\\sqrt{2}\\ \\text{cm}^{3}','1536\\sqrt{2}\\ \\text{cm}^{3}','2048\\sqrt{2}\\ \\text{cm}^{3}'],[2,3,4,5,6],
    statement_sub=[[ALL,"Uma embalagem de pizza tem a forma de um prisma reto-regular de base octogonal, conforme mostram as figuras. Sabe-se que \\(\\overline{AE}\\) é a maior diagonal da parte superior da tampa, medindo 32 cm, e que \\(\\overline{HI}\\) é a aresta lateral da embalagem, medindo 4 cm.\n\n{{img:1}}\n\nDesconsiderando os encaixes e a espessura do material de que é feita a embalagem e utilizando, se necessário, a fórmula sen(2x) = 2 sen(x) cos(x), o volume dessa embalagem é igual a"]])
add('P6073-Q043',motivo='imagem 1 era só o acento do ângulo FÂE; lido no recorte; figura mantida',remove_imagens=[1],
    statement_sub=[[ALL,"FAE é um triângulo, de área 370 cm<sup>2</sup>, que está inscrito em uma circunferência, com FE = 20 cm e ângulo \\(F\\hat{A}E\\) de medida igual a 30º, como mostra a figura.\n\n{{img:2}}\n\nConsiderando π = 3,14, a área da região hachurada da figura é igual a"]])
add('P6073-Q044',motivo='frações 1/5, 1/12 e 1/6 eram imagens; lidas no recorte',remove_imagens=[1,2,3],
    statement_sub=[[ALL,"Catarina viveu \\(\\dfrac{1}{5}\\) da sua vida na infância, mais \\(\\dfrac{1}{12}\\) na adolescência. Passados mais \\(\\dfrac{1}{6}\\) da sua vida ela se casou e, depois de 6 anos de casada, nasceu seu único filho. Depois da morte de seu filho, Catarina viveu mais 9 anos antes de morrer. Sabendo-se que o filho de Catarina viveu apenas 30% do tempo de vida dela, ele viveu um total de"]])
add('P6073-Q046',motivo='fração n/10 e inequação eram imagens; lidas no recorte',remove_imagens=[1,2],
    statement_sub=[[ALL,"O número de soluções racionais do tipo \\(\\dfrac{n}{10}\\), sendo n um número natural menor do que 10 e diferente de zero, da inequação \\(\\dfrac{(5x-1)(-x+2)}{1-2x} \\le 0\\) é igual a"]])
# --- lote 5
alt_imgs('P6073-Q050','sistema de equações e alternativas lidos no recorte',['-'+F(1,2),'-'+F(2,5),'-'+F(3,5),'-'+F(1,5),'-'+F(4,5)],[1,2,3,4,5,6],
    statement_sub=[[ALL,"O sistema de equações \\(\\begin{cases}(m-1)x - 3y = 2\\\\ 2x + 5y = -1\\end{cases}\\), com m sendo um número real, tem um par de retas paralelas distintas como representação gráfica no sistema cartesiano de eixos ortogonais OXY quando m é igual a"]])
alt_imgs('P6078-Q045','sistema linear e alternativas lidos no recorte',[F(5,12),F(12,5),'-'+F(12,5),'-'+F(5,12),F(28,5)],[1,2,3,4,5,6],
    statement_sub=[[ALL,"Para um certo número real k, o sistema de equações lineares \\(\\begin{cases}kx - 3y = 4\\\\ 4x - 5y = 7\\end{cases}\\), nas incógnitas x e y, possui como representação gráfica um par de retas paralelas distintas. O valor de k é"]])
alt_imgs('P6078-Q046','alternativas (frações) lidas no recorte; "Sabe- -se" corrigido',[F(3,13),F(99,487),F(1,13),F(1,400),F(1,26)],[1,2,3,4,5],
    statement_sub=[[r"Sabe- -se que 1%","Sabe-se que 1%"]])
add('P6078-Q037',motivo='razão mT/mL era imagem pequena (fração); lida no recorte; figura mantida',remove_imagens=[2],
    statement_sub=[[r"considerando as medidas indicadas na figura, a razão$","considerando as medidas indicadas na figura, a razão \\(\\dfrac{m_{T}}{m_{L}}\\) é"]])
# --- lote 6
alt_imgs('P6078-Q048','vetores QP e QR (texto desenhado) e alternativas lidos no recorte; figura mantida',[F('9\\sqrt{34}',170),F(9,25),F('5\\sqrt{34}',85),F('3\\sqrt{34}',85),F(7,170)],[2,3,4,5,6],
    statement_sub=[[r"sendo(?=\n\n\{\{img:1\}\})","sendo α o ângulo de lados \\(\\overrightarrow{QP}\\) e \\(\\overrightarrow{QR}\\)."]])
alt_imgs('P6088-Q033','alternativas (relações entre m1 e m2) lidas no recorte; foto mantida',['m_{2} = '+F(1,4)+'m_{1}','m_{2} = 4m_{1}','m_{2} = 2m_{1}','m_{2} = 8m_{1}','m_{2} = '+F(1,8)+'m_{1}'],[2,3,4,5,6])
alt_imgs('P6088-Q040','alternativas lidas no recorte; figuras 1 e 2 mantidas',['i_{2} = 3i_{1}','i_{2} = 9i_{1}','i_{2} = '+F('i_{1}',9),'i_{2} = '+F('i_{1}',3),'i_{2} = i_{1}'],[3,4,5,6,7])
alt_imgs('P6088-Q043','equação de r é y = −(5/2)x + 12 (fração era imagem); alternativas lidas no recorte; quebras de linha no meio da frase',[F(54,5),F(51,5),F(44,5),F(49,5),F(47,5)],[1,3,4,5,6,7],
    statement_sub=[[ALL,"No plano cartesiano, a reta r, de equação \\(y = -\\dfrac{5}{2}x + 12\\), intersecta a reta s, de equação \\(y = x + 5\\), no ponto P. A reta r intersecta o eixo x no ponto R, e a reta s intersecta o eixo y no ponto S, como na figura.\n\n{{img:2}}\n\nA área do triângulo de vértices PRS é"]])
# --- lote 7
alt_imgs('P6088-Q045','alternativas lidas no recorte',['100\\left(1-'+F(1,'K^{2}')+'\\right)','100\\left(K^{2}-1\\right)','100\\left(1-'+F(1,'K')+'\\right)','100\\left(K-1\\right)','100\\left(K^{3}-1\\right)'],[1,2,3,4,5])
alt_imgs('P6088-Q047','alternativas lidas no recorte; figura mantida',['11\\ \\text{cm}^{2}',F('9\\sqrt{6}',2)+'\\ \\text{cm}^{2}',F('22\\sqrt{2}',3)+'\\ \\text{cm}^{2}','10\\ \\text{cm}^{2}','6\\sqrt{3}\\ \\text{cm}^{2}'],[2,3,4,5,6])
alt_imgs('P6088-Q048','frase "na reta que contém a aresta CG...", segmentos BL, FG, DL, GH e alternativas lidos no recorte; figura mantida',[F(25,36),F(64,125),F(16,25),F(125,216),F(3,4)],[2,3,4,5,6,7],
    statement_sub=[[ALL,"Na figura, estão representados o prisma retorretângulo ABCDEFGH e a pirâmide BCDL. O vértice L da pirâmide está na reta que contém a aresta \\(\\overline{CG}\\) do prisma. O prisma e a pirâmide BCDL têm o mesmo volume.\n\n{{img:1}}\n\nO ponto J está na interseção dos segmentos \\(\\overline{BL}\\) e \\(\\overline{FG}\\), e o ponto K está na interseção dos segmentos \\(\\overline{DL}\\) e \\(\\overline{GH}\\). O volume da pirâmide GJKL, em relação ao volume do prisma, corresponde a"]])
# --- P6060 Q43/Q44 (texto-base com tabela e gráfico recortados em 05_tb_p6060.py)
alt_imgs('P6060-Q043','alternativas (fórmulas de P em função de i) lidas no recorte da página',['P = '+F('70(i+12)','i'),'P = '+F('70i','i+12'),'P = '+F('-i^{2}+27i',5),'P = '+F('12i','70-i'),'P = '+F('35i','i+6')],[3,4,5,6,7])
alt_imgs('P6060-Q044','alternativas (intervalos do domínio) lidas no recorte da página',['1 \\le i \\le 9','1 \\le i \\le '+F(17,2),'1 \\le i \\le 8','1 \\le i \\le '+F(19,2),'1 \\le i \\le '+F(18,5)],[3,4,5,6,7])
# --- fórmulas que o extrator deixou em branco sem alerta (achadas na varredura final)
SQ='\\(v=\\sqrt{\\dfrac{T}{\\mu}}\\)'
add('P6055-Q039',motivo='fórmula v = √(T/µ) (desenhada) faltava e o texto estava embaralhado; lido no recorte; imagem 2 era só o pedaço da fórmula',remove_imagens=[2],
    statement_sub=[[ALL,"Um bloco de massa m = 4 kg é mantido em repouso, preso a uma corda de densidade linear de massa µ = 4 × 10<sup>–3</sup> kg/m, que tem sua outra extremidade fixa no ponto A de uma parede vertical. Essa corda passa por uma roldana ideal presa em uma barra fixa na parede, formando um ângulo de 60º com a barra. Considere que um diapasão seja colocado para vibrar próximo desse sistema e que ondas estacionárias se estabeleçam no trecho AB da corda.\n\n{{img:1}}\n\nSabendo que a velocidade de propagação de uma onda por uma corda de densidade linear de massa µ, submetida a uma força de tração T, é dada por "+SQ+", que g = 10 m/s<sup>2</sup>, que cos 60º = sen 30º = 0,5 e considerando as informações da figura, pode-se afirmar que a frequência fundamental de ondas estacionárias no trecho AB da corda é"]])
add('P6064-Q050',motivo='sistema de equações (chave grande) faltava no texto; lido no recorte; a imagem 1 era só o pedaço do sistema',remove_imagens=[1],
    statement_sub=[[ALL,"O sistema de equações \\(\\begin{cases}x+2y=4\\\\ x+my=5\\end{cases}\\), nas incógnitas x e y, apresenta grande mudança no par ordenado (x, y) de sua solução quando o parâmetro m é alterado de 1,99 para 1,999. Para essa variação de m, o valor de x aumenta em"]])
add('P6073-Q039',motivo='fórmula v = √(T/µ) faltava no texto; lida no recorte; a imagem 1 era só o pedaço da fórmula',remove_imagens=[1],
    statement_sub=[[ALL,"A velocidade de propagação de uma onda em uma corda pode ser calculada pela expressão "+SQ+", em que T é a intensidade da força com que a corda é tracionada e µ é sua densidade linear de massa. Considere que uma corda tenha massa de 120 g, 3 m de comprimento e que se pretenda estabelecer ondas estacionárias nessa corda, como representado na figura.\n\n{{img:2}}\n\nPara que a frequência de oscilação das ondas nessa corda seja de 30 Hz, deve-se submetê-la a uma força de tração de intensidade"]])
add('P6073-Q049',motivo='os cinco pares S1 a S5 (imagem) transcritos do recorte; frase final recomposta',remove_imagens=[2],
    statement_sub=[[r"(?s)dados por\s*\n\n\{\{img:2\}\}\s*\n\nS<sub>1</sub> =\s*\n, sendo que apenas um deles garante que o alvo\s*\n\nserá atingido corretamente\.","dados por \\(S_{1}=\\left(2\\sqrt{3},\\dfrac{\\pi}{3}\\right)\\), \\(S_{2}=\\left(3\\sqrt{3},\\dfrac{\\pi}{6}\\right)\\), \\(S_{3}=\\left(2,\\dfrac{\\pi}{4}\\right)\\), \\(S_{4}=\\left(\\dfrac{2\\sqrt{3}}{3},\\dfrac{\\pi}{6}\\right)\\) e \\(S_{5}=\\left(1,\\dfrac{\\pi}{4}\\right)\\), sendo que apenas um deles garante que o alvo será atingido corretamente."]])
add('P6088-Q050',motivo='índices e expoentes da definição de base B reescritos em KaTeX conforme o recorte (estavam quebrados em linhas soltas)',
    statement_sub=[[ALL,"Dados dois inteiros positivos n e B, a representação de n na base B é denotada por \\((a_{k} : a_{k-1} : \\ldots : a_{1} : a_{0})_{B}\\), em que \\(a_{i} \\in \\{0, 1, \\ldots, B-1\\}\\), se:\n\n\\(n = a_{k}\\cdot B^{k} + a_{k-1}\\cdot B^{k-1} + \\ldots + a_{1}\\cdot B^{1} + a_{0}\\cdot B^{0}\\)\n\nPor exemplo, a representação de 139 na base 8 é \\((2 : 1 : 3)_{8}\\), pois \\(139 = 2\\cdot 8^{2} + 1\\cdot 8^{1} + 3\\cdot 8^{0}\\). A representação na base 6 do inteiro positivo que tem representação \\((1 : 0 : 2 : 6)_{7}\\) na base 7 é"]])

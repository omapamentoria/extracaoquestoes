# Correções lidas nos recortes das páginas (UNICERRADO). Roda depois de 01_hifens.py.
import re,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unicerrado')
from fc import add
ALL=r"(?s)\A.*\Z"
def full(o,motivo,stmt,**kw): add(o,motivo=motivo,statement_sub=[[ALL,stmt]],**kw)
def redacao(o,motivo,E,stmt=None,**kw):   # tira a redação colada na questão 40
    d=dict(motivo=motivo,alternativas={"E":E},apos_alternativas="",fontes=[]); d.update(kw)
    if stmt: d["statement_sub"]=[[ALL,stmt]]
    add(o,**d)
# ---- P7401
add("P7401-Q029",motivo="lido no recorte: cabeçalho da coluna é λ (nm); espaços colados desfeitos (é absorvida, e permite, a percepção); 10^–9 sem negrito; tabela e alternativas conferem",
 texto_sub=[["\\(cid:31\\)\\(nm\\)","λ (nm)"],["éabsorvida","é absorvida"],["epermite","e permite"],["apercepção","a percepção"],[re.escape("10**<sup>–</sup>**<sup>9</sup>"),"10<sup>–9</sup>"]])
full("P7401-Q034","lido no recorte: reta r de equação y = 2x/7 − 8/7 (sinal '=' não saiu do PDF); Q(18, 4), pentágono ABCQP de área 80; figura mantida; alternativas conferem",
 "No plano cartesiano, o ponto A coincide com a origem do sistema, o ponto B está sobre o eixo y e ABCD é um retângulo.\n\nA reta r, de equação \\( y = \\dfrac{2x}{7} - \\dfrac{8}{7} \\), intersecta os lados do retângulo nos pontos P e Q(18, 4), conforme mostra a figura.\n\n{{img:1}}\n\nSabendo que a área do pentágono ABCQP é 80, a área do retângulo ABCD é")
full("P7401-Q035","lido no recorte: tg α = 1/2 (sinal '=' não saiu do PDF); triângulos ABC e CDE, BEF com 6 cm²; alternativas 11/10, 7/4, 3/5, 1/10, 14/9 conferem",
 "No plano, os pontos A, D e C estão sobre uma mesma reta, o lado BC do triângulo retângulo ABC intersecta o lado DE do triângulo retângulo CDE no ponto F e o triângulo BEF tem 6 cm<sup>2</sup> de área, conforme mostra a figura, que destaca os ângulos \\( \\alpha = A\\hat{C}B \\) e \\( \\beta = C\\hat{E}D \\).\n\n{{img:1}}\n\nSabendo que \\( \\operatorname{tg} \\alpha = \\dfrac{1}{2} \\), o valor da \\( \\operatorname{tg} \\beta \\) é igual a:")
redacao("P7401-Q040","a proposta de redação (textos 1 e 2) estava colada no fim da Q40 e foi retirada; enunciado e alternativas conferem no recorte","390.")
# ---- P7405
add("P7405-Q018",motivo="lido no recorte: o endereço entre parênteses é a fonte da imagem (legenda), não faz parte do enunciado; mantido como legenda")
add("P7405-Q021",motivo="lido no recorte: o endereço entre parênteses é a fonte da imagem (legenda); mantido")
add("P7405-Q034",motivo="alternativas desenhadas, lidas no recorte: 3/4, 1/4, 5/19, 23/38, 10/19 (as 5 imagens pequenas saem)",
 alternativas={"A":"\\( \\dfrac{3}{4} \\)","B":"\\( \\dfrac{1}{4} \\)","C":"\\( \\dfrac{5}{19} \\)","D":"\\( \\dfrac{23}{38} \\)","E":"\\( \\dfrac{10}{19} \\)"},remove_imagens=[1,2,3,4,5])
add("P7405-Q037",motivo="alternativas desenhadas, lidas no recorte: 3/14, 9/14, 3/7, 9/25, 9/28 (imagens 2 a 6 saem; a figura dos prismas fica)",
 alternativas={"A":"\\( \\dfrac{3}{14} \\)","B":"\\( \\dfrac{9}{14} \\)","C":"\\( \\dfrac{3}{7} \\)","D":"\\( \\dfrac{9}{25} \\)","E":"\\( \\dfrac{9}{28} \\)"},remove_imagens=[2,3,4,5,6])
full("P7405-Q038","lido no recorte: razão 3/7 (fração desenhada não saiu do PDF); texto reunido em um parágrafo",
 "Em uma concessionária, a razão entre os números de carros vendidos em 2023 e 2024 foi igual a \\( \\dfrac{3}{7} \\). Se, nesses dois anos, a média aritmética dos números de carros vendidos por ano foi igual a 600, o número de carros vendidos em 2024 excedeu o número de carros vendidos em 2023 em")
redacao("P7405-Q040","a proposta de redação estava colada no fim da Q40 e foi retirada; figura do trapézio mantida","5,4 cm.",
 stmt="No plano, o ponto E está sobre o lado AB de um trapézio retângulo ABCD tal que AECD é um retângulo, conforme mostra a figura.\n\n{{img:1}}\n\nUsando as aproximações tg 20º = 0,36 e tg 50º = 1,2, a medida do segmento BE é")
# ---- P7409
full("P7409-Q026","lido no recorte: a força é o vetor T (seta sobre T) e não saiu do PDF; texto reunido; legenda da imagem mantida como fonte",
 "*Parasailing* é uma atividade aquática em que uma pessoa presa a um paraquedas é puxada por uma lancha, sobe e mantém-se no ar por alguns instantes. A figura representa uma pessoa praticando essa atividade em uma represa.\n\n{{img:1}}\n\n{{fonte:1}}\n\nConsidere que, nessa situação, o cabo que liga o conjunto formado pela pessoa e pelo paraquedas à lancha esteja inclinado em 60º em relação à horizontal e exerça, sobre esse conjunto, uma força \\( \\vec{T} \\) constante de intensidade 920 N, durante 5 s. Sabendo que, nesse intervalo de tempo, a pessoa puxada se move horizontalmente com velocidade constante de 10 m/s e que cos 60º = 0,5, o trabalho realizado pela força \\( \\vec{T} \\), nesse intervalo de tempo, é de")
full("P7409-Q037","lido no recorte: cos(θ) = 5/8 (fração desenhada não saiu do PDF); texto reunido",
 "Um navio de cruzeiro, que navega a uma velocidade constante de 40 km/h, está a 60 km do porto onde irá atracar. Por conta de uma tempestade, o navio teve de fazer um desvio de um ângulo θ em relação à rota original, de A até B, conforme mostra a figura. Após 30 minutos navegando em linha reta, de A até C, o navio retorna a uma rota em direção ao porto, de C até B.\n\n{{img:1}}\n\nSabendo que \\( \\cos(\\theta) = \\dfrac{5}{8} \\), o atraso causado pela tempestade foi de")
full("P7409-Q038","lido no recorte: DC = 1 cm e ângulos BÂC e AB̂D congruentes de medida θ (frase incompleta no PDF); alternativas desenhadas 1/3, √3/2, √2/2, 1/2, √3/3 (imagens 2 a 6 saem)",
 "A figura mostra o triângulo retângulo ABC, com ângulo reto em C, e um ponto D no lado AC. Sabe-se que AD = 2 cm, DC = 1 cm e que os ângulos \\( B\\hat{A}C \\) e \\( A\\hat{B}D \\) são congruentes e têm medida θ, conforme mostra a figura.\n\n{{img:1}}\n\nNessas condições, o valor de \\( \\cos(2\\theta) \\) é:",
 alternativas={"A":"\\( \\dfrac{1}{3} \\)","B":"\\( \\dfrac{\\sqrt{3}}{2} \\)","C":"\\( \\dfrac{\\sqrt{2}}{2} \\)","D":"\\( \\dfrac{1}{2} \\)","E":"\\( \\dfrac{\\sqrt{3}}{3} \\)"},remove_imagens=[2,3,4,5,6])
redacao("P7409-Q040","redação (textos 1 a 3) colada na Q40 retirada; alternativas desenhadas lidas no recorte: 1/6, 1/3, 1/2, 1/4, 1/5 (imagens saem)","\\( \\dfrac{1}{5} \\)",
 stmt="Os números 1, 2, 3 e 4 serão dispostos, de maneira aleatória, nas quatro posições de um tabuleiro 2 × 2, de modo que cada um desses números ocupe uma posição diferente. A probabilidade de que a soma dos números da primeira linha seja igual a 6 é:",
 remove_imagens=[1,2,3,4,5])
# ---- P7414
redacao("P7414-Q040","redação colada na Q40 retirada; enunciado e alternativas conferem","550 km.",
 stmt="Um motorista percorreu uma distância total de 1 750 km em 3 dias de viagem. No primeiro dia, ele percorreu 28% da distância total e, no segundo dia, ele percorreu 80% da distância que percorreu no terceiro dia de viagem. A distância percorrida por esse motorista no segundo dia de viagem foi")
# ---- P7417
add("P7417-Q021",motivo="lido no recorte: o endereço entre parênteses é a fonte da imagem (legenda); mantido")
add("P7417-Q034",motivo="lido no recorte: o endereço entre parênteses é a fonte da imagem (legenda); mantido")
full("P7417-Q027","lido no recorte: equação c = (n_material/n_meio − 1)(1/R1 + 1/R2) em dioptrias, desenhada; textos conferem",
 "Um cientista desenvolveu um material para confecção de lentes cujo índice de refração, n<sub>material</sub>, pode ser alterado, de forma que a vergência, c, comumente chamada de grau da lente, pode ser adaptada conforme a necessidade, de acordo com a equação de Halley, também conhecida como equação dos fabricantes de lentes:\n\n\\( c = \\left( \\dfrac{n_{material}}{n_{meio}} - 1 \\right) \\left( \\dfrac{1}{R_1} + \\dfrac{1}{R_2} \\right) \\) [em dioptrias]\n\nNessa equação, n<sub>meio</sub> é o índice de refração do meio no qual a lente está imersa, e R<sub>1</sub> e R<sub>2</sub> são os raios de curvatura da lente. Considere que, para n<sub>meio</sub> = 1,00, uma lente convergente de raios R<sub>1</sub> = R<sub>2</sub> = 0,50 m tenha sido construída com o material desenvolvido por esse cientista, e que n<sub>material</sub> tenha sido ajustado inicialmente para 1,50, de modo a corrigir a visão de um olho hipermétrope. Com o passar do tempo, o grau de hipermetropia desse olho aumentou em 1,00 dioptria. Para continuar corrigindo corretamente a visão desse olho, n<sub>material</sub> deve ser ajustado para")
add("P7417-Q035",motivo="lido no recorte: alternativas A (2, −1/2), B (2, −1), C (3/2, −1/2), D (3/2, −1), E (7/4, −1); os parênteses grandes não saíram do PDF",
 alternativas={"A":"\\( \\left(2, -\\dfrac{1}{2}\\right) \\)","B":"\\( (2, -1) \\)","C":"\\( \\left(\\dfrac{3}{2}, -\\dfrac{1}{2}\\right) \\)","D":"\\( \\left(\\dfrac{3}{2}, -1\\right) \\)","E":"\\( \\left(\\dfrac{7}{4}, -1\\right) \\)"})
redacao("P7417-Q040","redação colada na Q40 retirada; enunciado e alternativas conferem","9.",
 stmt="A diferença entre o comprimento x e a largura y de um retângulo, nessa ordem, é igual a 3 m, e a área desse retângulo é menor que 54 m<sup>2</sup>. Nessas condições, a quantidade de valores inteiros e positivos de x, em metros, que podem ser atribuídos ao comprimento do retângulo é")
add("P7409-Q040",alternativas={"A":"\\( \\dfrac{1}{6} \\)","B":"\\( \\dfrac{1}{3} \\)","C":"\\( \\dfrac{1}{2} \\)","D":"\\( \\dfrac{1}{4} \\)","E":"\\( \\dfrac{1}{5} \\)"})   # sobrepõe a alternativa E da redacao()
# texto-base compartilhado (Q5 a Q10 de 2027.1): hífen de quebra de linha em "procria-dor"
for n in (6,7,8,9,10):
    add(f"P7417-Q{n:03d}",motivo="hífen de quebra de linha desfeito (conferido no texto do PDF): procria-dor → procriador",texto_sub=[["procria-dor","procriador"]])

# Fórmulas e frações desenhadas (imagens pequenas) lidas uma a uma no recorte da página; grava em correcoes/humanitas.json (idempotente).
import json
F='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/humanitas.json'; C=json.load(open(F))
fr=lambda a,b:"\\(\\frac{%s}{%s}\\)"%(a,b)
T=lambda s:"\\("+s+"\\)"
ALL=r"(?s)\A.*\Z"
def alts(remove,**kw): return {"remove_imagens":remove,"alternativas":kw}
def add(q,motivo,**kw): C[q]=dict({"motivo":motivo},**kw)
L="lido no recorte da página"
add('P6438-Q051',"alternativas (S, S/2, S/16, S/8, S/4) "+L,**alts([2,3,4,5],A=T("S"),B=fr("S",2),C=fr("S",16),D=fr("S",8),E=fr("S",4)))
add('P6438-Q054',"frações 1/80 e 1/73 no enunciado "+L+"; linhas partidas juntadas",remove_imagens=[1,2],
    statement_sub=[[ALL,"Após o encerramento das inscrições para determinado curso de uma faculdade, a razão entre o número de vagas e o número de candidatos era "+fr(1,80)+". Suponha que, após o encerramento das inscrições, essa faculdade tenha aberto mais 20 vagas para esse curso e que N candidatos não tenham comparecido aos exames, o que fez com que a razão entre o número de vagas e o número de candidatos passasse a ser "+fr(1,73)+". Se o número de vagas oferecidas para esse curso antes do encerramento das inscrições era 240, o valor de N é"]])
add('P6441-Q013',"alternativas 13/27, 4/27, 5/18, 11/18, 8/27 "+L,**alts([1,2,3,4,5],A=fr(13,27),B=fr(4,27),C=fr(5,18),D=fr(11,18),E=fr(8,27)))
add('P6441-Q017',"alternativas com raiz "+L,**alts([2,3,4,5,6],A=T("3\\sqrt{3}-4"),B=T("4\\sqrt{3}-6"),C=T("2\\sqrt{3}-3"),D=T("5\\sqrt{3}-8"),E=T("6\\sqrt{3}-9")))
add('P6444-Q037',"alternativas com raiz e fração "+L,**alts([2,3,4,5,6],
    A=T("\\frac{1}{\\sqrt{L\\cdot g\\cdot\\cos\\theta}}"),B=T("\\sqrt{\\frac{1}{L\\cdot g\\cdot\\operatorname{sen}\\theta\\cdot\\cos\\theta}}"),
    C=T("\\sqrt{L\\cdot g\\cdot\\operatorname{sen}\\theta\\cdot\\operatorname{tg}\\theta}"),D=T("\\sqrt{\\frac{L\\cdot\\operatorname{sen}\\theta\\cdot\\cos\\theta}{g}}"),
    E=T("\\sqrt{L\\cdot g\\cdot\\cos\\theta\\cdot\\operatorname{sen}\\theta}")))
add('P6449-Q014',"alternativas 1/12, 1/10, 1/6, 1/9, 1/3 "+L,**alts([1,2,3,4,5],A=fr(1,12),B=fr(1,10),C=fr(1,6),D=fr(1,9),E=fr(1,3)))
add('P6449-Q017',"conjunto dos reais (ℝ) no enunciado, lido no recorte (a imagem 1 era só o símbolo)",remove_imagens=[1],
    statement_sub=[["(?s)\\A\\{\\{img:1\\}\\}\\n\\n",""],["b ∈ , são","b ∈ \\(\\mathbb{R}\\), são"]])
add('P6452-Q012',"função f(x) = 2^((x−1)/k) lida no recorte (o expoente era uma imagem solta no começo); linhas juntadas",remove_imagens=[1],
    statement_sub=[[ALL,"Considere as funções f(x) = "+T("2^{\\frac{x-1}{k}}")+" e g(x) = x<sup>2</sup> − bx + 3k, com b e k números reais não nulos. Se f(3) = g(f(5)) = 2, o valor de g(5) é igual a"]])
add('P6452-Q014',"alternativas 5/8, 2/5, 3/8, 1/5, 3/16 "+L,**alts([1,2,3,4,5],A=fr(5,8),B=fr(2,5),C=fr(3,8),D=fr(1,5),E=fr(3,16)))
add('P6452-Q015',"alternativas com raiz "+L,**alts([2,3,4,5,6],A=T("3\\sqrt{2}")+" m.",B=T("2\\sqrt{2}")+" m.",C=T("2\\sqrt{3}")+" m.",D=T("\\sqrt{5}")+" m.",E=T("2\\sqrt{5}")+" m."))
add('P6455-Q015',"alternativas −2/3, 5/6, −1/5, 2/7, 1/4 "+L+" (o sinal de menos estava como travessão dentro da fração)",**alts([1,2],A=fr("-2",3),B=fr(5,6),C=fr("-1",5),D=fr(2,7),E=fr(1,4)))
add('P6455-Q019',"relações a/b = 2 e b/c = 3 no enunciado e alternativa B (14/9) "+L+"; 'parelelepípedo' é como está impresso; linhas juntadas",remove_imagens=[1,2],
    statement_sub=[[ALL,"Um paralelepípedo reto-retângulo de dimensões a, b, c, em cm, tem área total igual a 24 cm<sup>2</sup>. Se valem as relações "+T("\\frac{a}{b}=2")+" e "+T("\\frac{b}{c}=3")+", então o volume desse parelelepípedo é igual a"]],
    alternativas={"B":fr(14,9)+" cm<sup>3</sup>"})
add('P6458-Q011',"frações 2/3 e 3/5 no enunciado e nas alternativas "+L,remove_imagens=[1,2,3],
    statement_sub=[[ALL,"Em decisões via voto, vários tipos de maioria podem ser utilizados. Dois tipos comuns são maioria de "+fr(2,3)+" e maioria de "+fr(3,5)+".\\n\\nComparando-se essas duas frações, conclui-se que "+fr(2,3)+" é entre:"]],
    alt_sub={L_:["maior do que$","maior do que "+fr(3,5)] for L_ in "ABCDE"})
add('P6458-Q012',"alternativas 25/12, 23/12, 19/12, 17/12, 13/12 "+L,**alts([1,2,3,4,5],A=fr(25,12),B=fr(23,12),C=fr(19,12),D=fr(17,12),E=fr(13,12)))
IMG="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/humanitas_img/"
add('P6458-Q014',"alternativas 4, 11/2, 9/2, 5, 7/2 "+L,**alts([2,3,4,5,6],A="4",B=fr(11,2),C=fr(9,2),D="5",E=fr(7,2)))
add('P6458-Q017',"alternativas com raiz lidas no recorte; a tabela de arcos e senos (não extraída) foi recortada da página 6 do PDF como imagem; imagens soltas das alternativas saem",remove_imagens=[2,3,4,5],
    statement_sub=[[ALL,"Um octógono regular de lado medindo 2 cm está inscrito em um círculo, conforme a figura.\\n\\n{{img:1}}\\n\\n{{imgx:1}}\\n\\nDe acordo com os dados da tabela, a área do círculo em que o octógono está inscrito é:"]],
    imagens_extra=[IMG+"P6458_Q017_tabela.png"],
    alternativas={"A":T("(4-\\sqrt{2})\\pi")+" cm<sup>2</sup>","B":T("(4+2\\sqrt{2})\\pi")+" cm<sup>2</sup>","C":T("(3+\\sqrt{2})\\pi")+" cm<sup>2</sup>","D":T("(1+3\\sqrt{2})\\pi")+" cm<sup>2</sup>","E":T("(6-2\\sqrt{2})\\pi")+" cm<sup>2</sup>"})
add('P6458-Q018',"segmentos com barra (AC, AB, EC, BC, DE) e alternativas 3/5, 4/9, 2/3, 1/2, 3/4 "+L,remove_imagens=[2,3,4,5,6],
    statement_sub=[["(?s)\\A.*?(?=\\n\\n\\{\\{img:1\\}\\})","Na figura, o ponto D pertence ao segmento "+T("\\overline{AC}")+", e o ponto E é tal que os segmentos "+T("\\overline{AB}")+" e "+T("\\overline{EC}")+" são paralelos e os segmentos "+T("\\overline{BC}")+" e "+T("\\overline{DE}")+" são paralelos."]],
    alternativas=dict(A=fr(3,5),B=fr(4,9),C=fr(2,3),D=fr(1,2),E=fr(3,4)))
add('P6458-Q019',"relação h1/h2 no enunciado e alternativas 2√3, √2, √3, 3√2, √6 "+L+"; linhas juntadas",remove_imagens=[2,3,4,5,6],
    statement_sub=[["(?<=\\{\\{img:1\\}\\}\\n\\n)(?s:.*)\\Z","Sabendo que n = 2m, a relação "+T("\\frac{h_1}{h_2}")+", entre a altura da coluna de água no reservatório 1 e a altura da coluna de água no reservatório 2 é:"]],
    alternativas=dict(A=T("2\\sqrt{3}"),B=T("\\sqrt{2}"),C=T("\\sqrt{3}"),D=T("3\\sqrt{2}"),E=T("\\sqrt{6}")))
add('P6461-Q012',"razão 1/15 no enunciado "+L+"; linhas juntadas",remove_imagens=[1],
    statement_sub=[[ALL,"Quatro amigos, Alex, Breno, Carol e Denise, foram a uma lanchonete e cada um pagou sua própria conta. O valor pago por cada um deles, na ordem alfabética de seus nomes, formava uma progressão aritmética crescente, de razão igual a "+fr(1,15)+" do valor da conta mais alta. Se a soma de todas as contas foi R$ 216,00, o valor da conta de Carol foi"]])
add('P6461-Q014',"função f(x) = (2/3)^(x−k) no enunciado e alternativas 2/3, 4/9, 1, 3/2, 9/4 "+L,remove_imagens=[1,2,3,4,5],
    statement_sub=[[ALL,"O ponto P(2, 1) pertence ao gráfico da função definida por "+T("f(x)=\\left(\\frac{2}{3}\\right)^{x-k}")+", sendo k um número real. O valor de f(3) é igual a"]],
    alternativas=dict(A=fr(2,3),B=fr(4,9),C="1",D=fr(3,2),E=fr(9,4)))
add('P6461-Q015',"alternativas 2/5, 3/10, 1/2, 3/5, 7/10 "+L,**alts([1,2,3,4,5],A=fr(2,5),B=fr(3,10),C=fr(1,2),D=fr(3,5),E=fr(7,10)))
add('P6461-Q036',"velocidade angular 4π/3 rad/h no enunciado "+L+"; linhas juntadas",remove_imagens=[1],
    statement_sub=[[ALL,"Considere que a Estação Espacial chinesa, Tiangong, gira em uma órbita circular ao redor da Terra com velocidade angular constante de "+fr("4\\pi",3)+" rad/h. Essa estação completa uma volta em sua órbita em"]])
add('P6461-Q038',"definição c = Q/(m·Δθ), razão cX/cY e alternativas 2/3, 1/2, 1, 3/2, 2 "+L+"; linhas juntadas",remove_imagens=[2,3,4,5,6,7],
    statement_sub=[["(?s)\\n\\nSabe-se que o calor.*\\Z","\\n\\nSabe-se que o calor específico, c, de um material é dado por "+T("c=\\frac{Q}{m\\cdot\\Delta\\theta}")+", sendo Q a quantidade de calor absorvida, m a massa do objeto e Δθ a variação de temperatura ocorrida devido à absorção de calor. A razão entre os calores específicos dos materiais X e Y, "+T("\\frac{c_X}{c_Y}")+", é igual a"],["(?s)\\A\\{\\{img:2\\}\\}\\n\\n\\{\\{img:3\\}\\}\\n\\n",""]],
    alternativas=dict(A=fr(2,3),B=fr(1,2),C="1",D=fr(3,2),E="2"))
add('P6464-Q013',"tabela de itens da biblioteca montada pelo recorte e alternativas 13/30, 7/30, 7/25, 13/60, 7/20 "+L,remove_imagens=[1,2,3,4,5],
    statement_sub=[["(?s)\\n\\nLivros Revistas Teses.*?(?=\\n\\nTomando-se)","\\n\\n|  | Livros | Revistas | Teses |\\n|---|---|---|---|\\n| Antigos | 3 000 | 1 400 | 1 600 |\\n| Novos | 2 100 | 1 200 | 700 |"]],
    alternativas=dict(A=fr(13,30),B=fr(7,30),C=fr(7,25),D=fr(13,60),E=fr(7,20)))
add('P6464-Q015',"alternativas 43/4, 45/4, 49/4, 41/4, 47/4 "+L,**alts([2,3,4,5,6],A=fr(43,4),B=fr(45,4),C=fr(49,4),D=fr(41,4),E=fr(47,4)))
add('P6464-Q017',"frase do enunciado completada pelo recorte (hexágono regular de centro P, lado PO perpendicular a PJ e NO) e alternativas com raiz "+L,remove_imagens=[2,3,4,5,6],
    statement_sub=[[ALL,"O logotipo de uma empresa é um polígono de vértices J, K, L, M, N, O, P, em que J, K, L, M, N são vértices de um hexágono regular de centro P e o lado "+T("\\overline{PO}")+" é perpendicular aos lados "+T("\\overline{PJ}")+" e "+T("\\overline{NO}")+", como na figura.\\n\\n{{img:1}}\\n\\nSabendo que a distância entre os vértices P e J é 2 cm, a distância entre os vértices P e O é"]],
    alternativas=dict(A=T("\\sqrt{\\frac{3}{2}}")+" cm",B=T("\\sqrt{3}")+" cm",C=T("\\sqrt{2}")+" cm",D=T("\\sqrt{\\frac{5}{2}}")+" cm",E=T("\\sqrt{\\frac{7}{2}}")+" cm"))
add('P6464-Q018',"enunciado completado pelo recorte (retas KL e MN, lados KN e LM com barra); a figura grande é a imagem 1 e a imagem 2 era só o símbolo de reta; linhas juntadas",remove_imagens=[2],
    statement_sub=[[ALL,"Na figura, o trapézio KLMN é isósceles e o ponto P está na interseção das retas "+T("\\overleftrightarrow{KL}")+" e "+T("\\overleftrightarrow{MN}")+".\\n\\n{{img:1}}\\n\\nSabendo que o lado "+T("\\overline{KN}")+" mede 16 cm, que o lado "+T("\\overline{LM}")+" mede 10 cm e que a distância entre esses lados mede 9 cm, a distância entre o ponto P e o lado "+T("\\overline{LM}")+" mede"]])
add('P6469-Q012',"alternativas com raiz "+L,**alts([2,3,4,5,6],A=T("2\\sqrt{6}"),B=T("4\\sqrt{5}"),C=T("4\\sqrt{2}"),D=T("4\\sqrt{6}"),E=T("2\\sqrt{5}")))
add('P6469-Q015',"razão 3/2 da progressão geométrica "+L+" (a imagem 1 era só a fração)",remove_imagens=[1],
    statement_sub=[["(?s)\\A\\{\\{img:1\\}\\}\\n\\n",""],["razão \\. A soma","razão "+fr(3,2)+". A soma"]])
add('P6469-Q017',"fração 1/5 no enunciado "+L+"; linhas juntadas",remove_imagens=[1],
    statement_sub=[[ALL,"As urnas A, B e C possuem 120 bolas no total. Se "+fr(1,5)+" das bolas da urna C fossem retiradas e colocadas na urna B, as três urnas passariam a ter o mesmo número de bolas.\\n\\nO número de bolas que há na urna B é"]])
add('P6469-Q018',"função f(x) = (1/2)^(x−k) (a imagem 1 era só a fórmula) e alternativas −1/2, −2, −5/2, −3/2, −1 "+L+"; a figura é a imagem 2",remove_imagens=[1,3,4,5,6,7],
    statement_sub=[[ALL,"No plano cartesiano, os gráficos das funções "+T("f(x)=\\left(\\frac{1}{2}\\right)^{x-k}")+" e g(x) = –x<sup>2</sup> + 2k, sendo k um número real, intersectam-se nos pontos A(0, y) e B(1, 1), conforme a figura.\\n\\n{{img:2}}\\n\\nO valor de g(2k) + f(2k) é igual a"]],
    alternativas=dict(A=fr("-1",2),B="–2",C=fr("-5",2),D=fr("-3",2),E="–1"))
add('P6469-Q020',"enunciado completado pelo recorte (prolongamento da diagonal AG, lado CD, ângulo BPC = α) e alternativas com raiz "+L,remove_imagens=[2,3,4,5,6],
    statement_sub=[[ALL,"Considere o retângulo ABCD e os quadrados AFGH e BCEF cujas áreas são, respectivamente, iguais a 4 cm<sup>2</sup> e 36 cm<sup>2</sup>. Os pontos E, F e H estão sobre os lados do retângulo ABCD, e o prolongamento da diagonal "+T("\\overline{AG}")+" do quadrado intersecta o lado "+T("\\overline{CD}")+" no ponto P, conforme a figura.\\n\\n{{img:1}}\\n\\nSabendo que "+T("B\\hat{P}C=\\alpha")+", o valor do cos α é igual a"]],
    alternativas=dict(A=fr("\\sqrt{10}",10),B=T("\\sqrt{10}"),C=fr("\\sqrt{10}",2),D=fr("3\\sqrt{10}",10),E=fr("\\sqrt{10}",20)))
add('P6469-Q037',"alternativas E1 = ½E2, E1 = 4E2, E1 = 3E2, E1 = ¼E2, E1 = 2E2 "+L,**alts([1,2,3,4,5],A=T("E_1=\\frac{1}{2}E_2"),B=T("E_1=4E_2"),C=T("E_1=3E_2"),D=T("E_1=\\frac{1}{4}E_2"),E=T("E_1=2E_2")))
add('P6474-Q012',"área 8√3 cm², segmentos DE, EF, BC, AB com barra e alternativas com raiz "+L+"; a figura é a imagem 2",remove_imagens=[1,3,4,5,6,7],
    statement_sub=[[ALL,"A figura representa um triângulo equilátero ABC de área "+T("8\\sqrt{3}")+" cm<sup>2</sup>. Nesse triângulo, os segmentos de reta "+T("\\overline{DE}")+" e "+T("\\overline{EF}")+" são paralelos aos segmentos "+T("\\overline{BC}")+" e "+T("\\overline{AB}")+", respectivamente, e sabe-se que a razão entre a área dos triângulos EFC e ADE é 9.\\n\\n{{img:2}}\\n\\nA área do quadrilátero BDEF é"]],
    alternativas=dict(A=fr("3\\sqrt{3}",2)+" cm<sup>2</sup>",B=fr("\\sqrt{3}",2)+" cm<sup>2</sup>",C=T("4\\sqrt{3}")+" cm<sup>2</sup>",D=fr("4\\sqrt{3}",3)+" cm<sup>2</sup>",E=T("3\\sqrt{3}")+" cm<sup>2</sup>"))
add('P6474-Q014',"alternativas 4/19, 5/19, 2/19, 3/19, 1/19 "+L,**alts([1,2,3,4,5],A=fr(4,19),B=fr(5,19),C=fr(2,19),D=fr(3,19),E=fr(1,19)))
add('P6474-Q019',"alternativas 2π/5, π/5, 13π/75, 3π/25, 14π/75 (cm³) "+L,**alts([2,3,4,5,6],A=fr("2\\pi",5)+" cm<sup>3</sup>",B=fr("\\pi",5)+" cm<sup>3</sup>",C=fr("13\\pi",75)+" cm<sup>3</sup>",D=fr("3\\pi",25)+" cm<sup>3</sup>",E=fr("14\\pi",75)+" cm<sup>3</sup>"))
add('P6482-Q015',"alternativas 1/72, 1/100, 1/121, 1/90, 1/81 "+L,**alts([2,3,4,5,6],A=fr(1,72),B=fr(1,100),C=fr(1,121),D=fr(1,90),E=fr(1,81)))
add('P6486-Q018',"aproximação π = 22/7 no enunciado "+L+" (a imagem 1 era só a fração); linhas juntadas",remove_imagens=[1],
    statement_sub=[[ALL,"Um bolo em formato de cilindro circular reto, com base de 24 cm de diâmetro e 7 cm de altura, é dividido em 10 pedaços iguais. Considerando a aproximação de "+T("\\pi=\\frac{22}{7}")+", o volume de cada pedaço é igual a"]])
add('P6486-Q019',"alternativas 1/12, 1/9, 1/24, 1/27, 1/81 "+L,**alts([1,2,3,4,5],A=fr(1,12),B=fr(1,9),C=fr(1,24),D=fr(1,27),E=fr(1,81)))
add('P6491-Q017',"alternativas 1/5, 3/10, 5/11, 1/2, 7/12 (A e D estavam vazias) "+L,**alts([1,2,3],A=fr(1,5),B=fr(3,10),C=fr(5,11),D=fr(1,2),E=fr(7,12)))
add('P6491-Q039',"razão nAG/nVI e alternativas com senos "+L+"; linhas juntadas; a figura é a imagem 1",remove_imagens=[2,3,4,5,6,7],
    statement_sub=[[ALL,"A figura mostra um raio de luz monocromática que se propaga na água, incide na superfície de uma lâmina de vidro, formando um ângulo θ<sub>AG</sub> com a reta normal a essa superfície, e passa a se propagar no vidro, em uma direção que forma um ângulo θ<sub>VI</sub> com a mesma reta normal.\\n\\n{{img:1}}\\n\\nNessas condições, a razão entre os índices de refração absolutos da água e do vidro, "+T("\\frac{n_{AG}}{n_{VI}}")+", é igual a:"]],
    alternativas=dict(A=T("\\frac{\\theta_{AG}}{\\theta_{VI}}"),B=T("\\frac{\\theta_{VI}}{\\theta_{AG}}"),C=T("\\operatorname{sen}\\theta_{AG}\\cdot\\operatorname{sen}\\theta_{VI}"),D=T("\\frac{\\operatorname{sen}\\theta_{AG}}{\\operatorname{sen}\\theta_{VI}}"),E=T("\\frac{\\operatorname{sen}\\theta_{VI}}{\\operatorname{sen}\\theta_{AG}}")))
#@@FIM@@
json.dump(C,open(F,'w'),ensure_ascii=False,indent=1)

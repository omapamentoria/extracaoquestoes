#!/usr/bin/env python3
# UFLA: correcoes feitas lendo o recorte da pagina (formulas/simbolos desenhados). Refaz correcoes/ufla.json. Depois: roda_lote.py --lote ufla
import json,os
from PIL import Image
R="/home/user/extracaoquestoes"; OUT=R+"/ferramentas_nuvem/fabrica/correcoes/ufla.json"
C={}
ALL=r"(?s)\A.*\Z"
def put(o,motivo,st=None,alts=None,rm=None,extra=None):
    c={"motivo":motivo}
    if st is not None: c["statement_sub"]=[[ALL,st]]
    if alts: c["alternativas"]=alts
    if rm is not None: c["remove_imagens"]=rm if rm!="TODAS" else [1,2]
    if extra: c["imagens_extra"]=extra
    C[o]=c
def crop(pid,ano,q,box,n=1):
    d=f"{R}/_banco/questoes/UFLA/{ano}/{pid}/img"; f=f"{d}/X_Q{q:03d}_{n}.png"
    Image.open(f"{d}/Q{q:03d}_img1.png").crop(box).save(f); return f
# ---- P8800 (2021, dia 1)
put("P8800-Q013","símbolos de vetor e raízes lidos no recorte da página",
 "No contexto científico da física e da matemática, um grupo de estudantes debateu teoria *versus* experimento do movimento vertical de duas bolas. Primeiramente, os estudantes realizaram o experimento de duas bolas juntas, uma bola de basquete e outra bola pula-pula, como mostra a figura. As bolas possuíam massas diferentes, *M* e *m*, e foram soltas juntas de uma altura *h*, saindo do repouso, velocidade inicial nula.\n\nA bola de massa *M* bateu no chão primeiro com velocidade \\(\\vec{v}_{aM}\\) e depois da colisão ela voltou com velocidade \\(\\vec{v}_{dM}\\). Após essa colisão, de *M* com o chão, a bola com maior massa colidiu com a bola de menor massa, *m*, que estava com velocidade \\(\\vec{v}_{am}\\), e a deixou com velocidade \\(\\vec{v}_{Dm}\\), e a bola com maior massa ficou com velocidade \\(\\vec{v}_{DM}\\). Finalmente, as duas bolas se elevaram a alturas máximas de aproximadamente \\(h_m\\) = 7,29 m e \\(h_M\\) = 0,36 m, para menor e maior massa, respectivamente.\n\n{{img:1}}\n\nApós realizar o experimento, alguns estudantes do grupo indicaram que esse experimento demonstrava a violação da lei de conservação da energia e/ou do momento linear, pois a bola de massa *m* não poderia ter atingido uma altura \\(h_m\\) tão superior à qual ela foi solta. Outros estudantes resolveram as equações da lei de conservação da energia mecânica e a lei de conservação do momento linear da partícula, encontrando as alturas \\(h_m\\), \\(h_M\\) e os módulos das velocidades, sendo:\n\n\\(v_{am} = \\sqrt{20}\\) m/s,\n\n\\(v_{Dm} = 2{,}7\\sqrt{20}\\) m/s e\n\n\\(v_{DM} = 0{,}6\\sqrt{20}\\) m/s.\n\nEles consideraram *g* = 10 m/s<sup>2</sup>, o atrito com o ar desprezível, o sentido vertical (para cima positivo e para baixo negativo) e consideraram, ainda, que as colisões foram elásticas, com o chão e entre as bolas.\n\nA equação **CORRETA** para a lei de conservação do momento linear, módulo \\(P\\), utilizada pelos estudantes, antes e depois da colisão **entre as bolas**, é:",
 {"A":"\\(P_{am} + P_{dM} = P_{Dm} - P_{DM}\\)","B":"\\(P_{am} - P_{dM} = P_{Dm} + P_{DM}\\)","C":"\\(-P_{am} + P_{dM} = P_{Dm} + P_{DM}\\)","D":"\\(P_{am} + P_{dM} = -P_{Dm} + P_{DM}\\)"})
put("P8800-Q014","fórmulas da prova e das alternativas (raízes de ħG/c^5 e ħG/c^3) lidas no recorte",
 "A Escala de Planck é a menor escala da física quântica que ainda não é explorada experimentalmente. Teoricamente, na escala de Planck se dá a unificação do mundo microscópico (descrita pela teoria quântica) e a gravidade (descrita pela teoria da relatividade geral de Einstein). Nessa escala, pretende-se entender como foi e como é a formação do universo nos extremos mínimos de tempo, espaço e energia. Essa escala é 10<sup>-43</sup> s, tempo de Planck \\(t_{pl}\\), e espaços da ordem de 10<sup>-35</sup> m, comprimento de Planck \\(l_{pl}\\). Na escala de Planck, as quantidades de espaço, tempo, energia e outras unidades são definidas em termos das constantes universais. A constante gravitacional é *G* = 6.674184 x 10<sup>-11</sup> m<sup>3</sup>/(Kg . s<sup>2</sup>), a velocidade da luz é *c* = 299792458 m/s, e a constante de Planck, que toma conta do mundo microscópico, é dada por \\(\\hbar = \\dfrac{h}{2\\pi} = 1.05457181710^{-34}\\) *Js*. Faça a análise dimensional e marque a alternativa que apresenta a unidade **CORRETA** para o tempo de Planck \\(t_{pl}\\) e o comprimento de Planck \\(l_{pl}\\)",
 {"A":"\\(t_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{5}}}\\) e \\(l_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{3}}}\\)","B":"\\(t_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{3}}}\\) e \\(l_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{5}}}\\)","C":"\\(t_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{5}}}\\) e \\(l_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{5}}}\\)","D":"\\(t_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{3}}}\\) e \\(l_{pl} = \\sqrt{\\dfrac{\\hbar G}{c^{3}}}\\)"},rm=[1])
put("P8800-Q018","alternativas são os 4 gráficos (imagens 1 a 4, em ordem A–D, conferidas no recorte)",None,{"A":"{{img:1}}","B":"{{img:2}}","C":"{{img:3}}","D":"{{img:4}}"})
put("P8800-Q021","afirmativas e fórmulas lidas no recorte",
 "Considere \\(a\\) e \\(b\\) números naturais, isto é, pertencentes ao conjunto {1, 2, 3,...}. Se \\(a\\) e \\(b\\) são primos entre si (\\(a\\) e \\(b\\) não são ambos divisíveis por um mesmo número primo) e se \\(n = a + b\\) e \\(m = ab\\), então, em relação às afirmativas:\n\nI – \\(a\\) e \\(n\\) são primos entre si.\n\nII – \\(\\dfrac{n}{a}\\) não é um número natural.\n\nIII – \\(n\\) e \\(m\\) são primos entre si.\n\nAssinale a alternativa **CORRETA**:",rm=[1,2,3])
f=crop("P8800","2021",22,(590,327,1550,940))
put("P8800-Q022","figura recortada da imagem da página; alternativas lidas no recorte",
 "Em um triângulo retângulo de base \\(b\\) e altura \\(h\\) é sempre possível se inscrever um quadrado de lado \\(\\ell\\), como descrito na figura:\n\n{{imgx:1}}\n\nSe a área deste quadrado é igual à metade da área do triângulo, então se tem a igualdade:",
 {"A":"\\(\\ell = \\dfrac{bh}{2}\\)","B":"\\(\\ell = \\dfrac{\\sqrt{bh}}{2}\\)","C":"\\(\\ell = \\dfrac{\\sqrt{b^{2}+h^{2}}}{2}\\)","D":"\\(\\ell = \\dfrac{\\sqrt{2}}{2}\\sqrt{b^{2}+h^{2}}\\)"},rm=[1,2],extra=[f])
# ---- P8803 (2022 jun)
C["P8803-Q003"]={"motivo":"conferido no recorte: o quadro é a imagem 1 (tabelas) e as alternativas estão certas"}
put("P8803-Q010","frações das alternativas lidas no recorte",None,{"A":"\\(\\dfrac{3}{5}\\) litro","B":"\\(\\dfrac{5}{3}\\) litro","C":"\\(\\dfrac{30}{5}\\) litro","D":"\\(\\dfrac{5}{30}\\) litro"})
f=crop("P8803","2022",28,(654,180,1504,556))
put("P8803-Q028","figura recortada da imagem da página; frações das alternativas lidas no recorte",
 "Na figura a seguir, tem-se que os ângulos \\(A\\widehat{E}D\\) e \\(A\\widehat{C}B\\) são congruentes e \\(B\\widehat{A}C\\) é um ângulo reto.\n\n{{imgx:1}}\n\nO valor do produto \\(xy\\) é:",
 {"A":"\\(\\dfrac{577}{25}\\)","B":"\\(\\dfrac{576}{25}\\)","C":"\\(\\dfrac{156}{9}\\)","D":"\\(\\dfrac{155}{9}\\)"},rm=[1],extra=[f])
put("P8803-Q030","símbolos dos conjuntos numéricos lidos no recorte; título de área que veio colado na alternativa D saiu",
 "Os Conjuntos numéricos são representados por letras como alguns exemplos abaixo:\n\n\\(\\mathbb{N}\\) - Conjunto dos números naturais\n\n\\(\\mathbb{Z}\\) - Conjunto dos números inteiros\n\n\\(\\mathbb{Q}\\) - Conjunto dos números racionais\n\nDos conjuntos numéricos listados abaixo, a alternativa que representa uma igualdade de conjuntos é:",
 {"A":"{..., -8, -7, -6, -5} e {x \\(\\in \\mathbb{Z}\\) | x < -4}","B":"{1, 2, 3, 4} e {x \\(\\in \\mathbb{N}\\) | x > 1}","C":"{-3, -2, -1, 0, 1, 2, 3} e {x \\(\\in \\mathbb{Q}\\) | -3 \\(\\le\\) x < 3}","D":"{10, 11, 12, 13, 14,...} e {x \\(\\in \\mathbb{N}\\) | 10 \\(\\le\\) x \\(\\le\\) 14}"})
# ---- P8805 (2022 nov)
put("P8805-Q022","potência e log lidos no recorte",
 "Uma questão importante é a meia-vida de um fármaco, que corresponde ao tempo necessário para que a concentração máxima se reduza à metade. Após a administração de um fármaco, a concentração é expressa por \\(C(t) = 500 \\cdot 3^{-t/6}\\), em que *t* é o tempo dado em horas. A meia-vida desse fármaco é:\n\nConsidere: \\(\\log_{3} 2 \\cong 0{,}6\\).")
put("P8805-Q024","função e alternativas lidas no recorte; imagem 1 era só um símbolo solto",
 "O gráfico abaixo representa a função real \\(f(x) = |x - k| - p\\)\n\n{{img:2}}\n\nOs valores de \\(k\\) e \\(p\\) são, respectivamente:",
 {"A":"1, 2","B":"1, -2","C":"-1, 2","D":"-1, -2"},rm=[1])
put("P8805-Q025","matrizes e alternativas lidas no recorte (gabarito oficial: anulada)",
 "Considere as matrizes \\(A\\) e \\(B\\) de tamanhos \\(3 \\times 2\\) e \\(2 \\times 3\\), respectivamente,\n\n\\(A = \\begin{bmatrix} 3 & 0 \\\\ -1 & 0 \\\\ 1 & -1 \\end{bmatrix}\\) e \\(B = \\begin{bmatrix} 2 & 1 & -1 \\\\ 0 & -2 & 0 \\end{bmatrix}\\)\n\nAssinale a alternativa **CORRETA**:",
 {"A":"\\(AB = BA\\)","B":"\\(\\det(AB) = 0\\)","C":"\\(\\det(BA) = 0\\)","D":"\\((AB)^{t} = B^{t}A^{t}\\)"},rm=[1,2,3,4,5,6,7])
put("P8805-Q029","enunciado e alternativas lidos no recorte (a imagem 1 era a página inteira)",
 "O número real \\(\\alpha\\) não pertence ao conjunto \\(\\{x \\in \\mathbb{R} \\mid x \\le -2 \\text{ ou } x \\ge 5\\}\\). No entanto, \\(\\alpha \\in [-3,-1] \\cup [1,6]\\).\n\nA alternativa que descreve \\(\\alpha\\) é:",
 {"A":"\\(-2 < \\alpha < 5\\) ou \\(-3 \\le \\alpha \\le -1\\)","B":"\\(-2 < \\alpha < 5\\) ou \\(1 \\le \\alpha \\le 6\\)","C":"\\(-3 \\le \\alpha \\le -2\\) ou \\(5 \\le \\alpha \\le 6\\)","D":"\\(-2 < \\alpha \\le -1\\) ou \\(1 \\le \\alpha < 5\\)"},rm=[1])
put("P8805-Q030","alternativas lidas no recorte",
 "Um cone circular reto de metal foi dividido em três partes para a construção de uma jarra e uma xícara como mostrado na figura. A parte que contém o vértice foi descartada. A proporção entre os volumes da jarra e da xícara é de:\n\n{{img:1}}",
 {"A":"\\(\\dfrac{10}{3}\\)","B":"\\(\\dfrac{7}{2}\\)","C":"6","D":"8"})
# ---- P8809 (2022 nov, grupo XXIV)
put("P8809-Q001","setas (símbolo desenhado) lidas no recorte",
 "Observe o esquema:\n\nPlanta \\(\\rightarrow\\) rato \\(\\rightarrow\\) cobra \\(\\rightarrow\\) gavião\n\nAssinale a ordem **CORRETA** da cadeia alimentar acima:",
 {"A":"Produtor \\(\\rightarrow\\) consumidor \\(\\rightarrow\\) predador \\(\\rightarrow\\) decompositor","B":"Produtor \\(\\rightarrow\\) decompositor \\(\\rightarrow\\) consumidor \\(\\rightarrow\\) predador","C":"Produtor \\(\\rightarrow\\) consumidor primário \\(\\rightarrow\\) consumidor secundário \\(\\rightarrow\\) consumidor terciário","D":"Decompositor \\(\\rightarrow\\) consumidor primário \\(\\rightarrow\\) consumidor secundário \\(\\rightarrow\\) consumidor terciário"})
put("P8809-Q015","símbolos dos números quânticos e alternativas lidos no recorte",
 "Considere o seguinte modelo de Thomson (pudim com passas) para o átomo representado abaixo.\n\n{{img:1}}\n\nDe acordo com o modelo quântico, os números quânticos n, \\(\\ell\\), \\(m_{\\ell}\\) e \\(m_s\\) para o último elétron desse átomo seriam, respectivamente:",
 {"A":"\\(2,\\ 0,\\ 0,\\ -\\dfrac{1}{2}\\)","B":"\\(2,\\ 1,\\ +1,\\ +\\dfrac{1}{2}\\)","C":"\\(3,\\ 0,\\ 0,\\ +\\dfrac{1}{2}\\)","D":"\\(3,\\ 1,\\ +1,\\ -\\dfrac{1}{2}\\)"},rm=[2,3,4,5])
# ---- P8811 (2023 nov)
put("P8811-Q022","fórmula do brilho e alternativas lidas no recorte",
 "O brilho aparente é uma grandeza física utilizada para classificar as estrelas numa escala de magnitude por meio de uma relação logarítmica:\n\n\\(M_B - M_A = -2{,}5\\log_{10}\\left(\\dfrac{F_B}{F_A}\\right)\\)\n\nsendo \\(M_A\\) e \\(F_A\\) a magnitude estelar e o brilho aparente da estrela *A*, respectivamente, e o mesmo vale para os termos \\(M_B\\) e \\(F_B\\) para a estrela *B*. Se a diferença de magnitude entre as estrelas *A* e *B* é de uma unidade, ou seja, se \\(M_B - M_A = 1\\), então é **CORRETO** afirmar que:",
 {"A":"\\(F_A = 10^{5/2}F_B\\)","B":"\\(F_B = 10^{2/5}F_A\\)","C":"\\(F_B = 10^{5/2}F_A\\)","D":"\\(F_A = 10^{2/5}F_B\\)"},rm=[1,2,3,4])
put("P8811-Q023","intervalos e alternativas lidos no recorte",
 "Sejam os intervalos \\(M = \\,]-2,5]\\) e \\(J = \\,]-\\infty,1[\\), calcule o conjunto complementar de \\(M \\cup J\\):",
 {"A":"\\(]5,+\\infty[\\)","B":"\\(]-2,5]\\)","C":"\\(]-2,1[\\)","D":"\\(]-\\infty,5]\\)"},rm=[1])
C["P8811-Q025"]={"motivo":"tabela conferida célula por célula no recorte: está certa"}
put("P8811-Q026","funções trigonométricas lidas no recorte",
 "Na figura a seguir estão representados um arco de circunferência e dois triângulos retângulos.\n\n{{img:1}}\n\nSendo \\(\\operatorname{sen}(30^\\circ) = \\dfrac{1}{2}\\) e \\(\\cos(30^\\circ) = \\dfrac{\\sqrt{3}}{2}\\), o valor de \\(x + y + z\\) é:")
put("P8811-Q029","fórmulas e alternativas lidas no recorte; a imagem 1 era um símbolo solto, a figura é a imagem 2",
 "Um reservatório de água tem o formato de um tronco de cone e um cilindro como na figura a seguir. Sabe-se que o raio maior do tronco do cone é o triplo do raio menor, que por sua vez, é o mesmo do cilindro. Além disso, a altura do tronco de cone é a metade da altura do cilindro. Se \\(h\\) é a altura do reservatório e \\(r\\) é o raio de sua base, calcule o volume total do reservatório.\n\n{{img:2}}",
 {"A":"\\(\\left(\\dfrac{19}{9}\\right)\\pi r^{2}h\\)","B":"\\(\\left(\\dfrac{13}{3}\\right)\\pi r^{2}h\\)","C":"\\(\\left(\\dfrac{10}{9}\\right)\\pi r^{2}h\\)","D":"\\(\\left(\\dfrac{22}{3}\\right)\\pi r^{2}h\\)"},rm=[1])
C["P8811-Q039"]={"motivo":"conferido: a linha 'Fonte: ...' é a legenda da bandeira (imagem 1), no lugar certo"}
C["P8811-Q048-ING"]={"motivo":"conferido: 'Secretary-General' é palavra composta de verdade; hífen certo"}
C["P8811-Q050-ING"]={"motivo":"conferido: a questão não tem imagem (alerta antigo do extrator); texto-base e alternativas certos"}
# ---- P8813 (2023 dez)
put("P8813-Q010","equação de Kepler e alternativas lidas no recorte",
 "Para calcular a massa de um objeto supermassivo como um buraco negro, é preciso identificar algum objeto que se movimente em órbita em torno desse buraco negro. A partir dessa órbita e de observações como o período (T) e o semieixo (a) maior de uma elipse, é possível encontrar a massa do buraco-negro por meio da lei de Kepler representada pela seguinte equação:\n\n\\(T^{2} = \\left(4\\dfrac{\\pi^{2}}{GM}\\right)a^{3}\\)\n\nEm que G é a constante gravitacional e M é a massa do objeto supermassivo.\n\nSabendo que um astrônomo observa a diferença entre dois buracos negros e nota que o buraco negro A tem uma estrela que o orbita com período duas vezes maior do que um outro buraco negro B (mantendo o tamanho de semieixo maior), assinale a alternativa que contém a afirmação **CORRETA** em relação às massas dos buracos negros.",
 {"A":"\\(M_A = 0{,}25\\,M_B\\)","B":"\\(M_A = 0{,}5\\,M_B\\)","C":"\\(M_A = 2\\,M_B\\)","D":"\\(M_A = 4\\,M_B\\)"},rm="TODAS")
C["P8813-Q024"]={"motivo":"tabela conferida célula por célula no recorte: está certa"}
put("P8813-Q029","função e alternativas lidas no recorte",
 "Uma cientista está analisando a ação de um antibacteriano em uma população de bactérias. O número de bactérias dessa população, após *t* horas de observação, é modelado pela função a seguir:\n\n\\(P(t) = P_0 \\cdot 2^{-k \\cdot t}\\),\n\nem que \\(P_0 > 1\\) é a população no início da observação e \\(k\\) é um número real positivo. Sabendo que a cientista observou que, após uma hora da ação do antibacteriano, o número de bactérias foi reduzido a 1/3, calcule o número de bactérias após 6 horas.",
 {"A":"\\(\\dfrac{1}{243}P_0\\)","B":"\\(\\dfrac{1}{81}P_0\\)","C":"\\(\\dfrac{1}{27}P_0\\)","D":"\\(\\dfrac{1}{729}P_0\\)"})
C["P8813-Q050-ESP"]={"motivo":"conferido: o alerta de figura era o recorte de texto duplicado, já removido; texto-base e alternativas certos"}
# ---- P8799 (2021, dia 2)
C["P8799-Q002"]={"motivo":"o infográfico e a tabela (imagens 2 e 3) viraram o texto-base das questões 3 e 4 (01_prepara.py); mapa de Minas Gerais conferido no recorte"}
tab="**NÍVEIS DE ATENDIMENTO DE ÁGUA E ESGOTOS NAS REGIÕES DO BRASIL**\n\n| REGIÃO | ABASTECIMENTO DE ÁGUA | COLETA DE ESGOTO |\n|---|---|---|\n| Norte | 57,1% | 10,5% |\n| Nordeste | 74,2% | 28,0% |\n| Centro-Oeste | 89,0% | 52,9% |\n| Sudeste | 91,0% | 79,2% |\n| Sul | 90,2% | 45,3% |"
C["P8799-Q006"]={"motivo":"tabela (imagem 1) transcrita lendo o recorte","statement_sub":[[r"\{\{img:1\}\}",tab]],"remove_imagens":[1]}
C["P8799-Q007"]={"motivo":"alternativas A–D (nome + desenho) lidas no recorte; desenhos: A=imagem 1, C=imagem 2, B=imagem 3, D=imagem 4 (pela posição na página)",
 "alternativas":{"A":"Movimento Exôgeno\n\n{{img:1}}","B":"Movimento Transformante\n\n{{img:3}}","C":"Movimento Convergente\n\n{{img:2}}","D":"Movimento Divergente\n\n{{img:4}}"}}
C["P8799-Q035"]={"motivo":"alternativas lidas no recorte","alternativas":{"A":"A crise sanitária provocada pela Covid-19 <u>também</u> acelerou a digitalização e a automação – IDEIA DE SEMELHANÇA.","B":"Dos oito setores de empregos analisados, <u>apenas</u> dois alcançaram a paridade de gênero – IDEIA DE RESTRIÇÃO.","C":"A baixa chegada de novos talentos em tais setores é um sinal de que a proporção de mulheres que ingressam aumentou marginalmente, <u>ou mesmo</u> caiu, nos últimos anos – IDEIA DE ADIÇÃO.","D":"Um novo indicador introduzido este ano aponta <u>inclusive</u> que é ainda mais difícil para as mulheres fazerem a transição para campos onde elas já estão sub-representadas – IDEIA DE EXPLICAÇÃO."}}
#@@PARTE8@@
if os.path.exists(OUT): J=json.load(open(OUT))
else: J={}
J.update(C); json.dump(J,open(OUT,"w"),ensure_ascii=False,indent=1); print(len(C),"correções")

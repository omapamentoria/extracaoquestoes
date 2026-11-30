import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *

add('P7053-Q076', motivo='Símbolos ℕ, ℤ lidos do recorte (imagens 1 e 2 eram só pedaços do texto).',
    statement_sub=[[ALL, r"""O símbolo ⊂ denota inclusão entre conjuntos. Por exemplo, \(\mathbb{N} \subset \mathbb{Z}\) quer dizer que o conjunto dos números naturais está contido no conjunto dos números inteiros. Dizemos, ainda, que todo conjunto está contido em si mesmo, por exemplo, \(\mathbb{N} \subset \mathbb{N}\). Sendo X um conjunto, serão listadas todas as possibilidades de X em que \(\{1, 2\} \subset X \subset \{1, 2, 3, 4, 5\}\). Sorteando-se aleatoriamente uma dessas possibilidades, a probabilidade de que ela represente um conjunto que possui o número 3 como um dos seus elementos é igual a"""]],
    remove_imagens=[1,2])

add('P7053-Q078', motivo='Alternativas com raízes e frações lidas do recorte.',
    statement_sub=[[ALL, r"""Em um sistema de eixos ortogonais, a reta r intersecta o eixo das abscissas no ponto de coordenadas (–3, 0) e forma com o eixo um ângulo de 30º. Essa reta intersecta o eixo das ordenadas no ponto T, que também é ponto de tangência de r com a circunferência λ, de centro sobre o eixo das abscissas. Sabe-se, ainda, que P é um dos pontos de intersecção de λ com o eixo das abscissas, como mostra a figura.

{{img:1}}

Nessas condições, a medida de \(\overline{PT}\), na unidade de medida do plano cartesiano, é igual a"""]],
    alternativas={'A':r'\(\dfrac{9\sqrt{3}}{4}\)','B':r'\(2\sqrt{3}\)','C':r'\(3\sqrt{3}\)','D':r'\(\dfrac{5\sqrt{3}}{2}\)','E':r'\(\dfrac{3\sqrt{3}}{2}\)'})

add('P7053-Q080', motivo='Matrizes B e Q transcritas do recorte; alternativas com expoentes.',
    statement_sub=[[ALL, r"""Determinada região da Mata Atlântica foi subdividida em quadrados de 1 m<sup>2</sup> de área. Cada um desses quadrados é chamado de quadrante da região. Contando-se o número de bromélias por quadrante da região, pesquisadores organizaram os dados obtidos em duas matrizes colunas, denotadas por B e Q. A matriz B indica o número de bromélias por quadrante e a matriz Q indica o número de quadrantes com a quantidade de bromélias do campo correspondente na matriz B, por quadrante. Observe as duas matrizes com os dados obtidos e um exemplo explicativo da notação:

\[B = \begin{bmatrix} 0 \\ 1 \\ 2 \\ 3 \\ 4 \\ 5 \end{bmatrix} \quad \text{e} \quad Q = \begin{bmatrix} 17 \\ 12 \\ 8 \\ 5 \\ 5 \\ 3 \end{bmatrix}\]

Exemplo: 8 quadrantes contêm 2 bromélias cada um.

Uma operação com matrizes e escalar que indicará como resultado a média de bromélias por m<sup>2</sup> nesse estudo é"""]],
    alternativas={'A':r'\(50 \cdot B \cdot Q^{-1}\)','B':r'\(0{,}3 \cdot B \cdot Q^{t}\)','C':r'\(0{,}02 \cdot B^{t} \cdot Q\)','D':r'\(0{,}02 \cdot B \cdot Q^{t}\)','E':r'\(50 \cdot B^{-1} \cdot Q\)'},
    remove_imagens=[1])

add('P7057-Q074', motivo='Alternativas com raízes lidas do recorte; figura mantida após o texto.',
    statement_sub=[[ALL, r"""A figura indica o projeto de construção de uma arena de esportes, sendo \(\overline{AB}\) a representação de uma luminária cujo ponto mais próximo do chão está a 5,5 m.

{{img:1}}

O comprimento de \(\overline{AB}\), em metros, é igual a"""]],
    alternativas={'A':r'\(21{,}5 - 2\sqrt{37}\)','B':r'\(2{,}5\sqrt{37}\)','C':r'\(2\sqrt{37}\)','D':r'\(21{,}5 - \sqrt{37}\)','E':r'\(3\sqrt{37}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7057-Q075', motivo='Alternativas com fatoriais lidas do recorte; letra marcada no baralho descrita como A (símbolo estilizado nas figuras).',
    statement_sub=[[ALL, r"""Marca-se com caneta a letra A em um baralho de 52 cartas, conforme indicam as figuras.

{{img:1}}

{{img:2}}

Na posição em que está o baralho, as 52 cartas são embaralhadas aleatoriamente, de forma que as marcas de caneta nas cartas fiquem sempre na mesma face do bloco do baralho. Nesse embaralhamento, a probabilidade de que a face marcada com caneta passe a indicar novamente uma letra A é igual a"""]],
    alternativas={'A':r'\(\dfrac{44! \cdot 8! \cdot 4!}{52!}\)','B':r'\(\dfrac{22! \cdot 22! \cdot 4! \cdot 4!}{52!}\)','C':r'\(\dfrac{44! \cdot 4!}{52!}\)','D':r'\(\dfrac{44! \cdot 4! \cdot 4!}{52!}\)','E':r'\(\dfrac{44! \cdot 8!}{52!}\)'},
    remove_imagens=[3,4,5,6,7])

add('P7057-Q079', motivo='Ângulos com chapéu e ℝ transcritos; imagem 2 era só pedaço do texto.',
    statement_sub=[[ALL, r"""Em relação ao quadrilátero ABCD indicado a seguir, sabe-se que CB = 0,5, CD = 0,3, AD = cos α e os ângulos \(A\hat{B}D\) e \(B\hat{D}C\) são retos.

{{img:1}}

Usando informações do gráfico da função definida por y = sen (2x), de \(\mathbb{R}\) em \(\mathbb{R}\), é correto dizer que a medida de α, em radianos, é igual a"""]],
    alternativas={'A':'s','B':'q','C':'r','D':'t','E':'p'},
    remove_imagens=[2])

add('P7057-Q080', motivo='Funções f e g (log e raízes) e alternativas transcritas do recorte.',
    statement_sub=[[ALL, r"""Considere as funções \(f(x) = \log_{3}\sqrt{-x^{2} + 8x - 7}\) e \(g(x) = \sqrt{\log_{3}\left(-x^{2} + 8x - 7\right)}\), delimitadas a valores reais de x tal que \(2 \leq x \leq 6\). A diferença entre os valores máximos de g(x) e f(x), nessa ordem, é igual a"""]],
    alternativas={'A':r'\(\dfrac{1}{9}\)','B':r'\(\dfrac{1}{3}\)','C':r'\(\sqrt{2} - 1\)','D':r'\(\sqrt{3} - 1\)','E':r'\(\dfrac{9}{41}\)'},
    remove_imagens=[1,2,3,4,5,6])

add('P7062-Q074', motivo='Alternativas em fração lidas do recorte.',
    alternativas={'A':r'\(\dfrac{1}{14\,950}\)','B':r'\(\dfrac{2}{7\,475}\)','C':r'\(\dfrac{6}{7\,475}\)','D':r'\(\dfrac{1}{7\,475}\)','E':r'\(\dfrac{3}{1\,495}\)'},
    remove_imagens=[1,2,3,4,5])

add('P7062-Q075', motivo='Equação da elipse e alternativas transcritas do recorte.',
    statement_sub=[[ALL, r"""O gráfico indica a representação da elipse de equação \(\dfrac{x^{2}}{16} + \dfrac{y^{2}}{25} = 81\) e de duas circunferências, de centros com coordenadas (-20,0) e (20,0), que tangenciam a elipse nos pontos em que ela intersecta o eixo das abscissas. As retas r e s passam pela origem do sistema cartesiano de eixos ortogonais e tangenciam as circunferências nos pontos A, C, B e D, como mostra a figura.

{{img:2}}

Na situação descrita, a área do retângulo ABCD, em unidades de área do plano cartesiano, é igual a"""]],
    alternativas={'A':r'\(\dfrac{13\,829}{50}\)','B':r'\(\dfrac{1\,728}{25}\)','C':r'\(\dfrac{13\,949}{50}\)','D':r'\(\dfrac{6\,912}{25}\)','E':r'\(\dfrac{3\,456}{25}\)'},
    remove_imagens=[1,3,4,5,6,7])

add('P7062-Q076', motivo='Ângulos, soma CB+BD e alternativas transcritos do recorte.',
    statement_sub=[[ALL, r"""A figura indica triângulos retângulos CBA e MBD. Os pontos A, M e B são colineares, assim como também são colineares os pontos C, B e D. Os ângulos \(C\hat{A}B\) e \(M\hat{D}B\) são congruentes. Sabe-se ainda que \(AM = BM = 1\ \text{cm}\) e que \(CB + BD = \dfrac{5\sqrt{3}}{3}\ \text{cm}\), com \(CB < BD\).

{{img:3}}

Nas condições descritas, a mediana \(\overline{CM}\) do triângulo ABC é igual a"""]],
    alternativas={'A':r'\(\dfrac{16\sqrt{3}}{25}\ \text{cm}\)','B':r'\(\sqrt{\dfrac{7}{3}}\ \text{cm}\)','C':r'\(\sqrt{\dfrac{8}{3}}\ \text{cm}\)','D':r'\(\dfrac{\sqrt{6}}{2}\ \text{cm}\)','E':r'\(\dfrac{\sqrt{5}}{2}\ \text{cm}\)'},
    remove_imagens=[1,2,4,5,6,7,8])

add('P7062-Q077', motivo='Matrizes M e M^-1, sistema linear e alternativas transcritos do recorte.',
    statement_sub=[[ALL, r"""Observe a matriz quadrada M e sua inversa M<sup>–1</sup>.

\[M = \begin{bmatrix} -0{,}5 & 1 & -6 \\ 2 & 2 & 4 \\ 3 & -2 & 3 \end{bmatrix} \quad \text{e} \quad M^{-1} = \begin{bmatrix} \dfrac{14}{59} & \dfrac{9}{59} & \dfrac{16}{59} \\ \dfrac{6}{59} & \dfrac{33}{59} & \dfrac{-10}{59} \\ \dfrac{-10}{59} & \dfrac{2}{59} & \dfrac{-3}{59} \end{bmatrix}\]

A soma dos valores de x, y e z que resolvem o sistema linear

\[\begin{cases} -\dfrac{x}{2} + y - 6z = 0 \\ 2x + 2y + 4z = 1 \\ 3x - 2y + 3z = 2 \end{cases}\]

é igual a"""]],
    alternativas={'A':r'\(\dfrac{52}{59}\)','B':r'\(\dfrac{51}{59}\)','C':r'\(\dfrac{49}{59}\)','D':r'\(\dfrac{48}{59}\)','E':r'\(\dfrac{50}{59}\)'},
    remove_imagens=[1,2,3,4,5,6,7])

add('P7062-Q079', motivo='Fórmula com expoente negativo e alternativas em fração lidas do recorte.',
    statement_sub=[[ALL, r"""O decaimento radioativo de uma substância se dá de acordo com a fórmula \(r(t) = C \cdot 3^{-6t}\), com C sendo uma constante diferente de zero e r(t) a quantidade de radioatividade presente na substância após t segundos desde o início do decaimento. O valor de t, em segundos, para que a substância fique com a terça parte da radioatividade que tinha incialmente é igual a"""]],
    alternativas={'A':r'\(\dfrac{1}{5}\)','B':r'\(\dfrac{2}{5}\)','C':r'\(\dfrac{1}{6}\)','D':r'\(\dfrac{1}{4}\)','E':r'\(\dfrac{1}{3}\)'},
    remove_imagens=[1,2,3,4,5])

add('P7062-Q080', motivo='Definição da função (ℝ→ℝ) e alternativas com π lidas do recorte.',
    statement_sub=[[ALL, r"""A figura indica o gráfico da função \(f : \mathbb{R} \to \mathbb{R}\), definida por \(f(x) = x \cdot \text{sen}(x)\), e a abscissa de dois dos seus pontos, cujas ordenadas são P e Q.

{{img:2}}

Nas condições descritas, P + Q é igual a"""]],
    alternativas={'A':r'\(-\dfrac{\pi}{6}\)','B':r'\(-\dfrac{\pi}{18}\)','C':r'\(\dfrac{\pi}{18}\)','D':r'\(-\dfrac{\pi}{12}\)','E':r'\(-\dfrac{\pi}{3}\)'},
    remove_imagens=[1,3,4,5,6,7])

add('P7067-Q052', motivo='Símbolos da partícula beta e radiação gama transcritos do recorte.',
    statement_sub=[[ALL, r"""A radioembolização é um tipo de radioterapia em que a fonte radioativa é inserida no interior do organismo do paciente próxima ao tecido ou órgão que apresenta crescimento tumoral. Para o caso de tumores de fígado, a radioembolização com o radioisótopo hólmio-166, <sup>166</sup>Ho, tem sido uma estratégia empregada. O radioisótopo <sup>166</sup>Ho emite partícula beta, \({}^{\,0}_{-1}\beta\), e radiação gama, \({}^{0}_{0}\gamma\), com energias adequadas para esse emprego.

O isótopo resultante do decaimento radioativo do <sup>166</sup>Ho é o"""]],
    remove_imagens=[1,2])

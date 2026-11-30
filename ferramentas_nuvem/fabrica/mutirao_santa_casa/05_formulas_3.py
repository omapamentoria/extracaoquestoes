import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *

add('P7067-Q058', motivo='Setas de reação perdidas; transcrito do recorte.',
    statement_sub=[[ALL, """O nitreto de magnésio, Mg<sub>3</sub>N<sub>2</sub>, é um composto empregado na fabricação de cerâmicas tecnológicas e semicondutores. Sua síntese pode ser feita, em condições específicas, por meio da reação do magnésio metálico e nitrogênio gasoso, segundo a reação representada pela equação:

3Mg (*s*) + N<sub>2</sub> (*g*) → Mg<sub>3</sub>N<sub>2</sub> (*s*)

O nitreto de magnésio também pode ser obtido a partir da reação entre o magnésio e amônia gasosa, segundo a reação representada pela equação:

3Mg (*s*) + 2NH<sub>3</sub> (*g*) → Mg<sub>3</sub>N<sub>2</sub> (*s*) + 3H<sub>2</sub> (*g*)  ΔH°<sub>reação</sub> = –371 kJ

Com base nas informações fornecidas a respeito dos dois caminhos diferentes de obtenção do Mg<sub>3</sub>N<sub>2</sub>, e sabendo-se que a entalpia padrão de formação da amônia gasosa é ΔH°<sub>formação</sub> NH<sub>3</sub> (*g*) = – 46 kJ/mol, o valor da entalpia padrão de formação do nitreto de magnésio é igual a"""]])

add('P7067-Q071', motivo='Termos a1=7/3 e a2=25/12 e alternativas em fração transcritos.',
    statement_sub=[[ALL, r"Os dois primeiros termos de uma progressão aritmética são \(a_{1} = \dfrac{7}{3}\) e \(a_{2} = \dfrac{25}{12}\). A soma dos 20 primeiros termos dessa progressão aritmética é igual a"]],
    alternativas={'A':r'\(-\dfrac{5}{6}\)','B':r'\(-\dfrac{9}{10}\)','C':r'\(-\dfrac{7}{8}\)','D':r'\(-\dfrac{6}{7}\)','E':r'\(-\dfrac{8}{9}\)'},
    remove_imagens=[1,2,3,4,5,6])

add('P7067-Q073', motivo='Alternativas em fração transcritas.',
    alternativas={'A':r'\(\dfrac{7}{20}\)','B':r'\(\dfrac{3}{8}\)','C':r'\(\dfrac{9}{16}\)','D':r'\(\dfrac{2}{5}\)','E':r'\(\dfrac{17}{40}\)'},
    remove_imagens=[1,2,3,4,5])

add('P7067-Q074', motivo='Faltava o coeficiente 1/4 da parábola.',
    statement_sub=[[ALL, r"""No plano cartesiano, a parábola de equação \(y = \dfrac{1}{4}x^{2} + 3\) e a reta r de equação \(y = x + 3\) se intersectam no ponto Q de coordenadas (0, 3), e no ponto P, como na figura.

{{img:1}}

O triângulo delimitado pela reta r, pela reta horizontal que passa por Q e pela reta vertical que passa por P tem área"""]])

add('P7067-Q076', motivo='Segmentos com barra, ângulo DÊF e alternativas com raízes transcritos.',
    statement_sub=[[ALL, r"""Na figura, o perímetro do polígono ABCDE é 15 cm, os segmentos de reta \(\overline{AF}\) e \(\overline{BC}\) são paralelos e os pontos A, E e F são colineares.

{{img:1}}

*fora de escala*

Considerando os dados contidos na figura e que AB = 1 cm, BC = 2 cm, CD = 3 cm e AE = 4 cm, o seno do ângulo \(D\hat{E}F\) é"""]],
    alternativas={'A':r'\(\dfrac{2\sqrt{2} + 3\sqrt{3}}{10}\)','B':r'\(\dfrac{\sqrt{2} + 2\sqrt{3}}{10}\)','C':r'\(\dfrac{3\sqrt{2} + \sqrt{3}}{10}\)','D':r'\(\dfrac{\sqrt{2} + 3\sqrt{3}}{10}\)','E':r'\(\dfrac{2\sqrt{2} + \sqrt{3}}{10}\)'},
    remove_imagens=[2,3,4,5,6,7])

add('P7067-Q077', motivo='Razão AP/PC=9/5, lado AC e AB com barra transcritos.',
    statement_sub=[[ALL, r"""No triângulo ABC, o ponto P foi tomado sobre o lado \(\overline{AC}\), como na figura, de modo que \(\dfrac{AP}{PC} = \dfrac{9}{5}\).

{{img:1}}

*fora de escala*

Sabendo que a área do triângulo ABC é 7 cm² e que AB = 6 cm, a altura do triângulo ABP em relação ao lado \(\overline{AB}\) é"""]],
    remove_imagens=[2])

add('P7067-Q078', motivo='Alternativas com raiz/2 transcritas.',
    alternativas={'A':r'\(\dfrac{\sqrt{33}}{2}\) cm','B':r'\(\dfrac{\sqrt{34}}{2}\) cm','C':r'\(\dfrac{\sqrt{31}}{2}\) cm','D':r'\(\dfrac{\sqrt{35}}{2}\) cm','E':r'\(\dfrac{\sqrt{30}}{2}\) cm'},
    remove_imagens=[2,3,4,5,6])

add('P7067-Q079', motivo='Ângulo VÂP e alternativas em fração transcritos.',
    statement_sub=[[ALL, r"""A pirâmide da figura tem vértice V e base quadrada ABCD de lado medindo 6 cm. O ponto P é obtido pela projeção ortogonal do vértice V sobre o plano que contém a base ABCD.

{{img:1}}

*fora de escala*

Sabendo que a pirâmide tem volume 120 cm³ e que a distância entre os pontos A e P é de 12 cm, a tangente do ângulo \(V\hat{A}P\) é igual a"""]],
    alternativas={'A':r'\(\dfrac{5}{6}\)','B':r'\(\dfrac{9}{10}\)','C':r'\(\dfrac{8}{9}\)','D':r'\(\dfrac{6}{7}\)','E':r'\(\dfrac{7}{8}\)'},
    remove_imagens=[2,3,4,5,6,7])

add('P7075-Q044', motivo='Alternativas (2X, X, X/2) transcritas.',
    alternativas={'A':'2X, 2X e X','B':r'X, 2X e \(\dfrac{X}{2}\)','C':'2X, X e X','D':r'X, X e \(\dfrac{X}{2}\)','E':'X, X e 2X'},
    remove_imagens=[1,2,3,4,5])

add('P7075-Q055', motivo='Equações termoquímicas reescritas do recorte.',
    statement_sub=[[ALL, r"""O disprósio (Dy) é um elemento do grupo dos lantanídeos, e seus compostos são empregados na fabricação de sondas para laser e ímãs. As informações a seguir referem-se ao estudo termoquímico de algumas reações envolvendo um dos compostos desse elemento:

Dy (*s*) + 3HCl (*aq*) → DyCl<sub>3</sub> (*aq*) + <sup>3</sup>⁄<sub>2</sub> H<sub>2</sub> (*g*)  ΔH°<sub>reação</sub> = –700 kJ/mol

<sup>1</sup>⁄<sub>2</sub> H<sub>2</sub> (*g*) + <sup>1</sup>⁄<sub>2</sub> Cl<sub>2</sub> (*g*) → HCl (*aq*)  ΔH°<sub>reação</sub> = –160 kJ/mol

DyCl<sub>3</sub> (*s*) → DyCl<sub>3</sub> (*aq*)  ΔH°<sub>solução</sub> = –180 kJ/mol

De acordo com os dados apresentados, a entalpia de formação (ΔH°<sub>formação</sub>) do DyCl<sub>3</sub> sólido é igual a"""]])

add('P7075-Q062', motivo='Alternativas com frações F/m transcritas; alternativa E recuperada; vetores da figura mantidos na imagem.',
    alternativas={'A':r'\(\dfrac{F_{X}}{m_{X}} < \dfrac{F_{Y}}{m_{Y}}\)','B':r'\(\dfrac{F_{X}}{m_{X}} = \dfrac{F_{Y}}{m_{Y}}\)','C':r'\(F_{X} \cdot m_{X} < F_{Y} \cdot m_{Y}\)','D':r'\(F_{X} < F_{Y}\)','E':r'\(F_{X} > F_{Y}\)'},
    remove_imagens=[2,3,4,5])

add('P7075-Q073', motivo='Probabilidade 3/8 e alternativas em fração transcritas.',
    statement_sub=[[ALL, r"""Uma pesquisa envolvendo estudantes que concluíram o ensino médio em certo colégio revelou que 20% deles haviam sido aprovados em algum vestibular e 40% deles haviam feito cursinho. A pesquisa também revelou que a probabilidade de que um estudante que fez cursinho tenha sido aprovado em algum vestibular foi de \(\dfrac{3}{8}\). A probabilidade de que um estudante que foi aprovado em algum vestibular tenha feito cursinho é"""]],
    alternativas={'A':r'\(\dfrac{3}{4}\)','B':r'\(\dfrac{2}{3}\)','C':r'\(\dfrac{5}{6}\)','D':r'\(\dfrac{2}{5}\)','E':r'\(\dfrac{4}{7}\)'},
    remove_imagens=[1,2,3,4,5])

add('P7075-Q075', motivo='Alternativas em fração transcritas; C vazia recuperada.',
    alternativas={'A':r'\(\dfrac{5}{2}\)','B':r'\(\dfrac{7}{2}\)','C':'2','D':'3','E':r'\(\dfrac{3}{2}\)'},
    remove_imagens=[2,3,4,5])

add('P7080-Q061', motivo='Velocidade angular pi/30 transcrita; ordem das figuras corrigida (img2 era a fração).',
    statement_sub=[[ALL, r"""A figura mostra o velocímetro de um veículo, em que os valores de velocidade estão indicados em km/h. Considere que, em determinado percurso, esse veículo partiu do repouso e atingiu a velocidade de 90 km/h.

{{img:1}}

Sabendo que, nesse movimento do veículo, o ponteiro do velocímetro girou com velocidade angular constante de \(\dfrac{\pi}{30}\) rad/s, a aceleração escalar média desse veículo foi de"""]],
    remove_imagens=[2])

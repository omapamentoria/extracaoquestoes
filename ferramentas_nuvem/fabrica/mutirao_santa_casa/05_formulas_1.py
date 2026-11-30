import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *

add('P7039-Q062', motivo='vetores F e F_AB lidos no recorte (F_AB era a imagem 2, pequena)',
    statement_sub=[[ALL, r'''Duas caixas, A e B, estão apoiadas, em repouso, sobre uma superfície plana e horizontal. Sobre a caixa A é aplicada uma força \(\overrightarrow{F}\), horizontal e de intensidade constante, conforme a figura.

{{img:1}}

O gráfico representa a variação da intensidade da força \(\overrightarrow{F_{AB}}\), transmitida de A para B, em função da massa de A, m<sub>A</sub>, mantendo a massa de B, m<sub>B</sub>, constante.

{{img:3}}

Desprezando o atrito e a resistência do ar, a aceleração do sistema quando m<sub>A</sub> = 2 kg será''']],
    remove_imagens=[2])

add('P7039-Q063', motivo='alternativas transcritas do recorte',
    alternativas={'A':r'\(\dfrac{(A_2)^{2}}{(t_2)^{3}} = \dfrac{(A_1)^{2}}{(t_1)^{3}}\)',
                  'B':r'\(A_2 \cdot t_2 = A_1 \cdot t_1\)',
                  'C':r'\(\dfrac{A_2}{t_2} > \dfrac{A_1}{t_1}\)',
                  'D':r'\(\dfrac{A_2}{t_2} < \dfrac{A_1}{t_1}\)',
                  'E':r'\(A_2 \cdot t_2 > A_1 \cdot t_1\)'},
    remove_imagens=[2,3,4,5,6])

add('P7039-Q064', motivo='alternativas transcritas do recorte',
    alternativas={'A':r"\(v' = \sqrt{5} \cdot v\)",
                  'B':r"\(v' = \sqrt{\dfrac{5}{2}} \cdot v\)",
                  'C':r"\(v' = \dfrac{3 \cdot v}{2}\)",
                  'D':r"\(v' = \dfrac{\sqrt{5} \cdot v}{2}\)",
                  'E':r"\(v' = \dfrac{\sqrt{3} \cdot v}{2}\)"},
    remove_imagens=[2,3,4,5,6])

add('P7039-Q068', motivo='fração 1/7 e expressão v = raiz(g.d) lidas no recorte (imagens 1 e 2)',
    statement_sub=[[ALL, r'''No mar, quando a amplitude das ondas aumenta, elas perdem seu formato senoidal, suas cristas tornam-se pontudas e seus vales adquirem forma de calha. Quando a amplitude cresce muito, as ondas quebram. Avalia-se, empiricamente, que a onda se quebra quando sua altura (h) atinge \(\dfrac{1}{7}\) do comprimento de onda (λ).

{{fonte:1}}

A velocidade de propagação de uma onda no mar pode, com boa aproximação, ser calculada pela expressão \(v = \sqrt{g \cdot d}\), em que g é a aceleração da gravidade e d é a profundidade do mar no local da propagação.

Considere que, em uma região onde a profundidade do mar é de 4,9 m, as ondas se quebrem quando sua altura atinge 2 m, conforme a figura.

{{img:3}}

Adotando g = 10 m/s<sup>2</sup>, a frequência com que as ondas estão oscilando, nessa região, é de''']],
    remove_imagens=[1,2])

add('P7039-Q070', motivo='vetores v e B lidos no recorte (imagem 1 era o vetor B)',
    statement_sub=[[ALL, r'''Uma espira metálica quadrada de lado L move-se com velocidade constante \(\overrightarrow{v}\) e atravessa uma região de comprimento 3L onde atua um campo magnético constante \(\overrightarrow{B}\), perpendicular ao plano da figura e com sentido para dentro dela.

{{img:2}}

Considerando o sentido positivo para a corrente e o eixo x indicados na figura, o gráfico que representa a intensidade da corrente elétrica induzida na espira em função da posição (x) de seu lado vermelho é o indicado em''']],
    remove_imagens=[1])

add('P7043-Q052', motivo='símbolo ℓ do cloro lido no recorte (CCℓ4); alternativas são figuras de moléculas e ficam como imagens',
    statement_sub=[[ALL, '''O tetracloreto de carbono (CCℓ<sub>4</sub>), a amônia (NH<sub>3</sub>) e o sulfeto de hidrogênio (H<sub>2</sub>S) são substâncias moleculares que apresentam, respectivamente, as seguintes formas geométricas:''']])

add('P7043-Q064', motivo='alternativas transcritas do recorte',
    alternativas={'A':r'\(m \cdot (v_1 - v_2)^{2}\)',
                  'B':r'\(\dfrac{m}{2} \cdot (v_1 - v_2)^{2}\)',
                  'C':r'\(\dfrac{m}{2} \cdot (v_1^{2} - v_2^{2})\)',
                  'D':r'\(m \cdot (v_1^{2} - v_2^{2})\)',
                  'E':r'\(2 \cdot m \cdot (v_1^{2} - v_2^{2})\)'},
    remove_imagens=[2,3,4,5,6])

add('P7043-Q069', motivo='razão mA/mB e alternativas (1/2, 1/4, 1/8, 2, 4) lidas no recorte',
    statement_sub=[[ALL, r'''Dois aquecedores elétricos, A e B, que contêm massas diferentes de água, m<sub>A</sub> e m<sub>B</sub>, à mesma temperatura inicial, foram montados com quatro resistores idênticos. No aquecedor A, dois desses resistores estão ligados em série. No aquecedor B, os outros dois resistores estão ligados em paralelo. Nos dois casos, os aparelhos são ligados à mesma diferença de potencial, U, constante.

{{img:1}}

Considerando que toda energia térmica dissipada pelos resistores é integralmente absorvida pelas massas de água e sabendo que, uma vez acionados os aquecedores, as respectivas massas de água sofrem a mesma variação de temperatura no mesmo intervalo de tempo, pode-se afirmar que a razão \(\dfrac{m_A}{m_B}\) é igual a''']],
    alternativas={'A':r'\(\dfrac{1}{2}\)','B':r'\(\dfrac{1}{4}\)','C':r'\(\dfrac{1}{8}\)','D':'2','E':'4'},
    remove_imagens=[2,3,4,5])

add('P7048-Q068', motivo='fórmula do nível de intensidade (β = 10 log I/I0) lida no recorte; expoentes das alternativas limpos',
    statement_sub=[[ALL, r'''O gráfico mostra o nível mínimo de intensidade sonora (limiar auditivo) que uma onda sonora deve ter para sensibilizar o sistema auditivo de uma pessoa de 90 anos ao atingi-lo, em função da frequência da onda sonora. Note que os valores no eixo das ordenadas são decrescentes.

{{img:1}}

{{fonte:1}}

O nível de intensidade sonora, quando medido em decibéis, é dado por \(\beta = 10 \, \log \dfrac{I}{I_0}\), sendo β o nível de intensidade sonora, I a intensidade da onda sonora e I<sub>0</sub> um valor constante e igual a 1,0 × 10<sup>–12</sup> W/m<sup>2</sup>. Sabendo que as ondas sonoras se propagam no ar com velocidade de 330 m/s, a intensidade mínima que uma onda sonora de comprimento 0,10 m deve ter para sensibilizar o sistema auditivo de uma pessoa de 90 anos ao atingi-lo é, aproximadamente,''']],
    alternativas={'A':'1,0 × 10<sup>–5</sup> W/m<sup>2</sup>.','B':'3,8 × 10<sup>–3</sup> W/m<sup>2</sup>.',
                  'C':'3,8 × 10<sup>–9</sup> W/m<sup>2</sup>.','D':'3,0 × 10<sup>–5</sup> W/m<sup>2</sup>.',
                  'E':'1,0 × 10<sup>–9</sup> W/m<sup>2</sup>.'},
    remove_imagens=[2])

add('P7048-Q074', motivo='segmentos PQ e QM e velocidade raiz de 3 lidos no recorte (imagens 2 e 3)',
    statement_sub=[[ALL, r'''Partindo do ponto P, no solo, Renato sobe um aclive retilíneo com inclinação constante de 30º até atingir a altitude de 900 metros em relação ao solo, no ponto Q. A partir desse ponto, o aclive, ainda retilíneo, passa a ter inclinação constante de 60º até o ponto M, onde localiza-se um mirante com altitude de 1 260 metros em relação ao solo.

{{img:1}}

Sabendo que Renato subiu o trecho \(\overline{PQ}\) com velocidade constante de 2 metros por segundo e o trecho \(\overline{QM}\) com velocidade constante de \(\sqrt{3}\) metro por segundo, seu tempo total de caminhada de P até M foi igual a''']],
    remove_imagens=[2,3])

add('P7048-Q077', motivo='ℝ, segmento PQ e alternativas lidos no recorte',
    statement_sub=[[ALL, r'''Observe o gráfico de duas funções trigonométricas, de \(\mathbb{R}\) em \(\mathbb{R}\), cujas duas primeiras intersecções positivas estão indicadas pelos pontos P e Q.

{{img:1}}

A medida de \(\overline{PQ}\), na unidade dos eixos do plano cartesiano, é igual a''']],
    alternativas={'A':r'\(2\pi\)','B':r'\(\dfrac{4\pi}{3}\)','C':r'\(\dfrac{5\pi}{3}\)','D':r'\(\dfrac{5\pi}{6}\)','E':r'\(\dfrac{2\pi}{3}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7048-Q080', motivo='equações e alternativas (3/4, 7/8, 2/3, 4/5, 5/6) lidas no recorte',
    statement_sub=[[ALL, r'''A reta r, de equação \(4y + 21 = 0\), será rotacionada em sentido anti-horário por P, que é o seu intersecto com o eixo y, até que r intersecte a circunferência λ, de equação \(x^{2} + (y - 1)^{2} = 25\), pela primeira vez. Esse ponto de intersecção está indicado na figura por Q.

{{img:1}}

Sendo α o ângulo de giro de r em torno de P até atingir λ em Q, tg α é igual a''']],
    alternativas={'A':r'\(\dfrac{3}{4}\)','B':r'\(\dfrac{7}{8}\)','C':r'\(\dfrac{2}{3}\)','D':r'\(\dfrac{4}{5}\)','E':r'\(\dfrac{5}{6}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7053-Q055', motivo='símbolo ℓ do alumínio (Aℓ) lido no recorte, na fórmula e na equação',
    statement_sub=[[ALL, '''O carbeto de alumínio (Aℓ<sub>4</sub>C<sub>3</sub>) pode ser preparado empregando-se o carbono na forma de grafeno e o alumínio em pó. A reação ocorre de acordo com a equação:

4Aℓ (*s*) + 3C (*s*) → Aℓ<sub>4</sub>C<sub>3</sub> (*s*)

Em um processo de produção de carbeto de alumínio, foram misturados, em condições adequadas, 9 mol de alumínio e 9 mol de carbono.

O reagente limitante e a quantidade máxima de carbeto de alumínio que pode ser formada nesse processo de produção são:''']])

add('P7053-Q071', motivo='alternativas A e E refeitas conforme o recorte (E era "A + C" com símbolo perdido)',
    alternativas={'A':r'\(\dfrac{C}{1000 \cdot A \cdot B}\) %','B':r'\(\dfrac{B \cdot C}{1000 \cdot A}\) %',
                  'C':r'\(\dfrac{A \cdot B \cdot C}{100000}\) %','D':r'\(\dfrac{A \cdot B \cdot C}{1000}\) %',
                  'E':r'\(\dfrac{A + C}{1000 \cdot A \cdot B}\) %'})

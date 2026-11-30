import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *

add('P7080-Q064', motivo='Razao T_B/T_C e alternativas (fracoes) transcritas do recorte',
    statement_sub=[[ALL, r'''Determinada massa constante de gás ideal sofre a transformação ABC mostrada no diagrama pressão × volume, em que a transformação AB é isotérmica e a transformação BC é isobárica.

{{img:1}}

Sendo T<sub>B</sub> e T<sub>C</sub> as temperaturas, medidas na escala kelvin, dos estados B e C, a razão \(\dfrac{T_{B}}{T_{C}}\) é igual a:''']],
    alternativas={'A':r'\(\dfrac{5}{2}\)','B':r'\(3\)','C':r'\(\dfrac{3}{2}\)','D':r'\(\dfrac{4}{3}\)','E':r'\(2\)'},
    remove_imagens=[2,3,4,5])

add('P7080-Q067', motivo='Alternativas com raizes transcritas do recorte',
    alternativas={'A':r'\(\sqrt{2}\ \text{m/s}\)','B':r'\(2\sqrt{5}\ \text{m/s}\)','C':r'\(2\sqrt{2}\ \text{m/s}\)','D':r'\(\sqrt{3}\ \text{m/s}\)','E':r'\(\sqrt{5}\ \text{m/s}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7080-Q068', motivo='Equacao de Taylor v=sqrt(T/mu) e alternativas transcritas; figura da onda mantida',
    statement_sub=[[ALL, r'''A figura mostra uma onda estacionária estabelecida em uma corda de massa m e comprimento L, submetida a uma tração de intensidade constante T. De acordo com a equação de Taylor, a velocidade de propagação de uma onda por uma corda tracionada pode ser calculada por \(v = \sqrt{\dfrac{T}{\mu}}\), em que µ representa a densidade linear de massa dessa corda.

{{img:2}}

Sendo f a frequência dessa onda, a intensidade da tração T à qual a corda está submetida é:''']],
    alternativas={'A':r'\(\dfrac{3 \cdot m \cdot L \cdot f^{2}}{2}\)','B':r'\(\dfrac{2 \cdot m \cdot L \cdot f^{2}}{3}\)','C':r'\(\dfrac{m \cdot L \cdot f^{2}}{3}\)','D':r'\(\dfrac{4 \cdot m \cdot L \cdot f^{2}}{9}\)','E':r'\(\dfrac{9 \cdot m \cdot L \cdot f^{2}}{4}\)'},
    remove_imagens=[1,3,4,5,6,7])

add('P7080-Q070', motivo='Alternativas (B, 4B, B/2, 2B, B/4) transcritas; figura do solenoide mantida',
    alternativas={'A':r'\(B\)','B':r'\(4B\)','C':r'\(\dfrac{B}{2}\)','D':r'\(2B\)','E':r'\(\dfrac{B}{4}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7080-Q071', motivo='Fracao 3/8 perdida no enunciado',
    statement_sub=[[ALL, r'''Em certo sábado, um salão de cabeleireiro fez o corte de cabelo de 47 crianças e 144 adultos. No dia seguinte, o salão fez mais 128 cortes de cabelo, entre cortes em crianças e cortes em adultos. Se, nesses dois dias, a razão entre o número de cortes feitos em crianças e o número de cortes feitos em adultos foi igual a \(\dfrac{3}{8}\), o número de crianças que tiveram o cabelo cortado no domingo foi''']])

add('P7080-Q075', motivo='Alternativas (fracoes) e tg alfa transcritas',
    statement_sub=[[ALL, r'''No plano, o ponto D pertence ao lado CE do triângulo BCE e o lado BE desse triângulo intersecta o retângulo ABCD no ponto F, conforme mostra a figura.

{{img:1}}

Sabendo que a área do trapézio BCDF é 38,4 cm<sup>2</sup>, o valor da tg α é igual a:''']],
    alternativas={'A':r'\(\dfrac{3}{4}\)','B':r'\(\dfrac{6}{7}\)','C':r'\(\dfrac{2}{3}\)','D':r'\(\dfrac{7}{8}\)','E':r'\(\dfrac{5}{6}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7080-Q077', motivo='Alternativas (probabilidades) transcritas',
    alternativas={'A':r'\(\dfrac{1}{31}\)','B':r'\(\dfrac{1}{21}\)','C':r'\(\dfrac{1}{63}\)','D':r'\(\dfrac{1}{119}\)','E':r'\(\dfrac{1}{215}\)'},
    remove_imagens=[1,2,3,4,5])

add('P7080-Q079', motivo='Relacao trigonometrica e equacoes das retas transcritas; figura do triangulo mantida',
    statement_sub=[[ALL, r'''Considere o plano coordenado representado pela figura, em que são dadas as medidas dos lados do triângulo ABC, tal que A = (8, 5).

{{img:1}}

Sabendo que, para \(\cos\alpha \neq 0\), vale a relação \(\dfrac{1}{\cos^{2}\alpha} = 1 + \operatorname{tg}^{2}\alpha\) e considerando que a inclinação da reta AC é positiva e que o lado AB do triângulo é paralelo ao eixo x, a equação da reta AC é:''']],
    alternativas={'A':r'\(y = x - 3\)','B':r'\(y = 2x - 11\)','C':r'\(y = \dfrac{2x - 1}{3}\)','D':r'\(y = \dfrac{x + 2}{2}\)','E':r'\(y = \dfrac{x + 7}{3}\)'},
    remove_imagens=[2,3,4,5,6])

add('P7080-Q080', motivo='Trechos de codigo (imagens de uma linha) transcritos em texto; bloco de codigo (img 5) mantido',
    statement_sub=[[ALL, r'''Em um código de programação escrito em linguagem natural, uma lista é uma sequência de valores numéricos entre colchetes; por exemplo, [5 –1 3 10] é uma lista contendo 4 valores: 5, –1, 3 e 10.

O comando <code>map [? * m3] varlista</code> recebe uma variável *varlista* que contém uma lista e modifica cada elemento da lista que não é múltiplo de 3 para o múltiplo de 3 mais próximo, guardando o resultado na mesma variável *varlista*. Por exemplo, suponha que *varlista* contenha [5 –1 3 10]; ao executar o comando <code>map [? * m3] varlista</code>, a variável *varlista* passa a conter [6 0 3 9]. O comando <code>map [? + n] varlista</code> recebe uma variável *varlista* e uma variável *n* e soma o valor da variável *n* a cada elemento da lista, guardando o resultado na mesma variável *varlista*. Por exemplo, suponha que *varlista* contenha [5 –1 3 10] e que a variável *n* contenha o valor 9; ao executar o comando <code>map [? + n] varlista</code>, a variável *varlista* passa a conter [14 8 12 19]. O comando <code>x = menor varlista</code> atribui à variável *x* o menor elemento da lista *varlista*. Por exemplo, suponha que *varlista* contenha [5 –1 3 10]; ao executar o comando <code>x = menor varlista</code>, a variável *x* passa a armazenar o valor –1.

Considere o seguinte código de programação, escrito em linguagem natural:

{{img:5}}

Após a execução desse código, o valor armazenado na variável n é''']],
    remove_imagens=[1,2,3,4])

add('P7086-Q059', motivo='Equacoes quimicas com setas e Cl (ℓ) transcritas do recorte',
    statement_sub=[[ALL, r'''O processo Leblanc, desenvolvido no século 17, foi a primeira rota industrial para a fabricação de barrilha (Na<sub>2</sub>CO<sub>3</sub>), insumo indispensável para a fabricação de vidro, sabão, detergente, papel e para o tratamento de água. A partir de cloreto de sódio (NaCℓ), ácido sulfúrico (H<sub>2</sub>SO<sub>4</sub>), carbono (C) e carbonato de cálcio (CaCO<sub>3</sub>), a síntese da barrilha se consolidava por meio da seguinte sequência de reações representadas nas equações não balanceadas:

NaCℓ (s) + H<sub>2</sub>SO<sub>4</sub> (ℓ) → Na<sub>2</sub>SO<sub>4</sub> (s) + HCℓ (g)

Na<sub>2</sub>SO<sub>4</sub> (s) + CaCO<sub>3</sub> (s) + C (s) → Na<sub>2</sub>CO<sub>3</sub> (s) + CaS (s) + CO<sub>2</sub> (g)

Para a produção de 50 mol de barrilha, a quantidade mínima, em mol, de H<sub>2</sub>SO<sub>4</sub> que reage e a massa, em quilogramas, de CO<sub>2</sub> formada são, respectivamente,''']])

add('P7086-Q068', motivo='Vetor v0 e campo E transcritos; figura mantida',
    statement_sub=[[ALL, r'''Uma partícula eletrizada com carga elétrica q < 0 é lançada com velocidade \(\overrightarrow{v_{0}}\) na região entre duas placas metálicas, A e B, paralelas entre si. Nessa região, atua um campo elétrico uniforme \(\overrightarrow{E}\), representado por suas linhas de força, como mostra a figura.

{{img:2}}

Considerando os vetores numerados de 1 a 5, a força elétrica devida à interação entre a partícula e o campo elétrico, na região entre as placas, é indicada pelo vetor de número''']],
    remove_imagens=[1])

add('P7086-Q077', motivo='Simbolos R, funcao e conjuntos das alternativas transcritos',
    statement_sub=[[ALL, r'''Dada a constante real k, considere a função quadrática \(f: \mathbb{R} \to \mathbb{R}\) definida por \(f(x) = (3 - k) \cdot x^{2} + (3k - 5) \cdot x + 11\).

Sabendo que o menor valor assumido por essa função ocorre para x = 1,3, a imagem de f é''']],
    alternativas={'A':r'\(\{y \in \mathbb{R} \mid y \leq 5{,}5\}\).','B':r'\(\{y \in \mathbb{R} \mid y \geq -4{,}3\}\).','C':r'\(\{y \in \mathbb{R} \mid y \geq -5{,}1\}\).','D':r'\(\{y \in \mathbb{R} \mid y \leq 4{,}7\}\).','E':r'\(\{y \in \mathbb{R} \mid y \geq -5{,}9\}\).'},
    remove_imagens=[1,2,3,4,5])

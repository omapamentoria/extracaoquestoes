# USCS (lote uscs), provas P7336/P7339/P7345/P7350: 30 pendentes conferidas no recorte da pagina. Grava em correcoes/uscs_a.json
import sys,os
R="/home/user/extracaoquestoes"
os.environ["CORR_FILE"]=R+"/ferramentas_nuvem/fabrica/correcoes/uscs_a.json"
sys.path.insert(0,R+"/ferramentas_nuvem/fabrica")
from mutirao_util import *
L="uscs"; IMG=R+"/ferramentas_nuvem/fabrica/mutirao_uscs/img/"
ENC="(conferido no recorte)"
# ---- P7336
subs(L,"P7336-Q009",[("fran-cesismo","francesismo"),("france-sismo","francesismo")],"hifen de quebra de linha (fran-cesismo/france-sismo) tirado: a palavra e francesismo")
full(L,"P7336-Q014",r"Considere a equação matricial \(\begin{bmatrix} x & -1 \\ 0 & w \end{bmatrix}+\begin{bmatrix} 2 & 4 \\ 4-z & 9 \end{bmatrix}=\begin{bmatrix} 3 & y \\ z & 7 \end{bmatrix}\), em que x, y, z e w são números reais. Sendo M a matriz \(\begin{bmatrix} w & x \\ y & z \end{bmatrix}\), o determinante da matriz M é igual a",motivo="matrizes (símbolos sem tradução no PDF) lidas no recorte e escritas em KaTeX")
marca(L,"P7336-Q029","charge conferida no recorte; '(www.todamateria.com.br)' é a fonte da figura (fica)")
marca(L,"P7336-Q035","tirinha conferida no recorte; '(www.greenhumour.com)' é a fonte da figura (fica)")
# ---- P7339
subs(L,"P7339-Q003",[("judi-ciosa","judiciosa"),("des-moralizadora","desmoralizadora"),("exa-cerba","exacerba")],"hifens de quebra de linha tirados (conferido no recorte)")
subs(L,"P7339-Q004",[("judi-ciosa","judiciosa"),("des-moralizadora","desmoralizadora"),("conde-nasse","condenasse")],"hifens de quebra de linha tirados (conferido no recorte)")
subs(L,"P7339-Q006",[("judi-ciosa","judiciosa"),("des-moralizadora","desmoralizadora")],"hifens de quebra de linha tirados (conferido no recorte)")
move_base(L,"P7339-Q006")
alts14=[r"\(m_{ij}=\begin{cases} 1+2j, & \text{se } j=1 \\ i-2j, & \text{se } j=2 \end{cases}\)",
 r"\(m_{ij}=\begin{cases} i+j, & \text{se } i=1 \\ 2i+2j, & \text{se } i=2 \end{cases}\)",
 r"\(m_{ij}=\begin{cases} 4-3i, & \text{se } i=1 \\ 3j-2i, & \text{se } i=2 \end{cases}\)",
 r"\(m_{ij}=\begin{cases} i^2-2j, & \text{se } j=1 \\ 2j-i^2, & \text{se } j=2 \end{cases}\)",
 r"\(m_{ij}=\begin{cases} 3i-2j, & \text{se } i=1 \\ 3j-i^2, & \text{se } i=2 \end{cases}\)"]
full(L,"P7339-Q014",r"Considere a matriz \(M=\begin{bmatrix} 1 & -1 & -3 \\ -1 & 2 & 5 \end{bmatrix}\), cuja lei de formação foi dada em partes, com uma lei para a primeira linha e uma lei para a segunda linha. A alternativa que corresponde à lei de formação da matriz M, dada em partes, é",alts14,motivo="matriz e leis de formação (símbolos desenhados no PDF) lidas no recorte e escritas em KaTeX")
full(L,"P7339-Q019",r"A base de uma pirâmide reta é um quadrado de lado medindo 8 cm. Sabendo que o volume da pirâmide é igual a \(64\sqrt{17}\) cm<sup>3</sup>, a sua área lateral é",motivo="raiz quadrada lida no recorte: o PDF trazia \\overline{17} (sem o sinal de raiz)")
subs(L,"P7339-Q028",[("declara-vam","declaravam")],"hífen de quebra de linha tirado (declaravam)")
marca(L,"P7339-Q035","imagem conferida no recorte; '(www.br.pinterest.com)' é a fonte da figura (fica)")
marca(L,"P7339-Q037","foto conferida no recorte; '(http://rencontrezone.com)' é a fonte da figura (fica)")
# ---- P7345
full(L,"P7345-Q011",r"Em um grupo de 1 308 espectadores de esporte, quem assiste basquetebol, não assiste a outros esportes e quem não assiste basquetebol, assiste voleibol ou handebol. A razão entre o número de pessoas que assiste basquetebol e o número de pessoas que assiste voleibol é igual a \(\frac{4}{9}\) e a razão entre o número de pessoas que assiste handebol e o número de pessoas que assiste basquetebol é igual a \(\frac{3}{5}\). Sabendo que 1 235 pessoas assistem basquetebol ou voleibol e que 73 pessoas assistem apenas a handebol, o número de pessoas que assistem apenas voleibol é",remove=[1],motivo="frações (que viraram imagem solta) lidas no recorte: 4/9 e 3/5")
full(L,"P7345-Q013",r"Em um grupo de 80 pessoas, 20 nasceram na região Sul, 25 na região Norte e os demais na região Sudeste. Todas as pessoas que nasceram na região Sul são mulheres, \(\frac{2}{5}\) dos que nasceram na região Norte são homens e \(\frac{4}{7}\) das que nasceram na região Sudeste são mulheres. Selecionando ao acaso uma mulher desse grupo, a probabilidade que ela tenha nascido na região Sul é",[r"\(\frac{1}{3}\)",r"\(\frac{1}{4}\)","1",r"\(\frac{4}{11}\)",r"\(\frac{3}{11}\)"],remove=[1,2,3,4,5,6],motivo="frações lidas no recorte e escritas em KaTeX; alternativa C é '1'")
full(L,"P7345-Q015",r"Considere as funções \(f(x)=3^{x}+p\) e \(g(x)=\log_{2}(x+q)\), em que p e q são constantes reais, e o esboço do gráfico dessas funções.\n\n{{img:1}}\n\nA imagem das funções f e g são, respectivamente,".replace(r"\n","\n"),[r"\(\mathbb{R}\) e \(\mathbb{R}\).",r"\((-6,+\infty)\) e \(\mathbb{R}\).",r"\((-\infty,3)\) e \((-6,+\infty)\).",r"\((-6,+\infty)\) e \((-\infty,3)\).",r"\(\mathbb{R}\) e \((-\infty,3)\)."],remove=[2,3,4],motivo="alternativas (símbolos ℝ e intervalos) lidas no recorte e escritas em KaTeX; gráfico (img 1) conferido")
subs(L,"P7345-Q016",[("pentágono ABCDE é",r"Sabendo que \(\cos\alpha=\frac{4}{5}\) e que \(\cos\beta=\frac{7}{8}\), o perímetro do pentágono ABCDE é")],"frase 'Sabendo que cos α = 4/5 e cos β = 7/8, o perímetro do' (fórmulas) estava perdida; recuperada do recorte. Figura conferida")
ed(L,"P7345-Q018",alts=[r"2 cm",r"\(\sqrt{3}\) cm",r"\(\sqrt{2}\) cm","3 cm","1 cm"],remove=[2,3,4,5,6],motivo="alternativas (texto/raiz desenhados) lidas no recorte; figura (img 1) conferida; '*fora de escola*' é a fonte da figura (fica)")
full(L,"P7345-Q019","""Determinado código, escrito em linguagem de programação natural, tem o objetivo de contar todos os múltiplos de 2 ou de 3 compreendidos entre 1 e 100 usando um algoritmo do tipo força bruta. Os comandos desse código estão descritos a seguir.

| 1 | resposta = 0 |
|---|---|
| 2 | contador = 0 |
| 3 | repita 100 vezes as instruções entre chaves |
| 4 | { |
| 5 | aumente o valor da variável contador em 1 |
| 6 | se contador for múltiplo de 2, então aumente o valor da variável resposta em 1 |
| 7 | se contador for múltiplo de 3, então aumente o valor da variável resposta em 1 |
| 8 | se contador for múltiplo de 6, então aumente o valor da variável resposta em 1 |
| 9 | } |
| 10 | imprima o valor da variável resposta |

Após a execução do código, foi constatado que o valor da variável resposta, impresso pelo programa, estava errado, pois havia um erro na lógica da programação. Uma das possíveis soluções para corrigir esse erro é""",remove=[1,2],motivo="tabela do código refeita linha a linha no recorte (faltavam as linhas 4 e 6); imagens 1 e 2 eram só pedaços da tabela")
marca(L,"P7345-Q035","pôster conferido no recorte; '(https://doe.sd.gov)' é a fonte da figura (fica)")
marca(L,"P7345-Q036","foto conferida no recorte; '(https://knowledge.insead.edu)' é a fonte da figura (fica)")
full(L,"P7345-Q040",r"Em uma malha quadriculada, cujo lado de cada quadrícula vale \(1\times10^{-2}\) m, foram distribuídas as cargas elétricas \(Q_1\), \(Q_2\) e \(Q_3\), cada uma de valor respectivamente igual a \(2\times10^{-6}\) C, \(-6\times10^{-6}\) C e \(3\times10^{-6}\) C, conforme mostrado na figura."+"\n\n{{imgx:1}}\n\n"+r"Sendo k o valor da constante eletrostática do meio em que as cargas se encontram, o potencial elétrico no ponto P, devido a essas três cargas, vale",
 ["0 V.",r"\(-1\times k\times10^{-4}\) V.",r"\(-2\times k\times10^{-4}\) V.",r"\(2\times k\times10^{-4}\) V.",r"\(4\times k\times10^{-4}\) V."],extra=[IMG+"P7345-Q040_fig.png"],motivo="a malha com as cargas e o ponto P (desenho) virou tabela vazia: trocada pelo recorte da figura; fórmulas em KaTeX")
# ---- P7350
subs(L,"P7350-Q003",[("re-construída","reconstruída")],"hífen de quebra de linha tirado (reconstruída)")
move_base(L,"P7350-Q002")
subs(L,"P7350-Q008",[("incon-ciliável","inconciliável"),("exibicio-nista","exibicionista")],"hífens de quebra de linha tirados (conferido no recorte)")
move_base(L,"P7350-Q008")
ed(L,"P7350-Q014",alts=[r"\(\frac{3}{16}\)",r"\(\frac{13}{80}\)",r"\(\frac{3}{13}\)",r"\(\frac{1}{6}\)",r"\(\frac{1}{40}\)"],remove=[1,2,3,4,5],motivo="alternativas (frações) lidas no recorte e escritas em KaTeX")
subs(L,"P7350-Q021",[("países- -membros","países-membros"),("compe-tividade","competitividade")],"hífen duplicado/quebra de linha arrumados (países-membros; competitividade)")
marca(L,"P7350-Q027","gravura conferida no recorte; '(https://rosanapaulino.com.br)' é a fonte da figura (fica)")
marca(L,"P7350-Q035","tirinha conferida no recorte; '(www.gocomics.com)' é a fonte da figura (fica)")
full(L,"P7350-Q038","Um observador posicionado no ponto P atenta-se para o que é possível ser visto por reflexão no espelho plano E, que se encontra posicionado sobre uma malha quadriculada na qual existem dois obstáculos opacos à luz, conforme indica a figura.\n\n{{imgx:1}}\n\nTendo em vista a posição do espelho, do observador e dos obstáculos, esse observador é capaz de ver, por reflexão no espelho, apenas os pontos",extra=[IMG+"P7350-Q038_fig.png"],motivo="a malha com espelho, obstáculos e pontos (desenho) virou tabela vazia: trocada pelo recorte da figura")
ed(L,"P7350-Q040",alts=[r"\(\frac{5}{3}R\)",r"\(\frac{15}{8}R\)",r"\(\frac{3}{5}R\)","4R","8R"],remove=[2,3,4,5,6],motivo="alternativas (frações) lidas no recorte; circuito (img 1) conferido")

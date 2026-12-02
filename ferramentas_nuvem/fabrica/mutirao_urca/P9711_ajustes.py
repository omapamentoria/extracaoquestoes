# Correções das pendentes da P9711 (URCA 2020.2 dia 1), lidas nos recortes. Idempotente: regrava o JSON do zero.
import os,sys,json
R='/home/user/extracaoquestoes'
OUT=R+'/ferramentas_nuvem/fabrica/correcoes_parciais_urca/P9711.json'
json.dump({},open(OUT,'w'))
os.environ['CORR_FILE']=OUT
sys.path.insert(0,R+'/ferramentas_nuvem/fabrica')
from mutirao_util import full,marca,fora,_carrega,_grava
L='urca'
def F(n,st,alts=None,rem=None,mot=None):
    full(L,'P9711-Q%03d'%n,st,alts,rem,mot or "enunciado e alternativas (fórmulas/símbolos desenhados) lidos no recorte e transcritos em KaTeX")
F(3,"(URCA/2020.2) Uma criança e seu pai resolvem brincar lançando bolinhas de borracha o mais longe possível, como mostra a figura abaixo. No lançamento feito pelo pai, a bolinha sai com velocidade de \\(v_o = 2,5\\) m/s num ângulo de \\(\\theta_o = 30^{\\circ}\\), em relação a horizontal, e alcança uma distância D, mas a bolinha lançada pela criança quica duas vezes no chão antes de atingir o mesmo ponto 1,5s depois da primeira bolinha. Sabendo que os dois lançamentos foram simultâneos e que em cada quicada o módulo da velocidade da bolinha é reduzido à metade, mas não o ângulo, então a direção do lançamento realizado pela criança é caracterizada por:\n\n{{img:1}}",
  ["\\(\\tan\\theta_1 = %d\\sqrt{3}\\)"%k for k in (3,4,5,6,7)],[2,3,4,5,6])
F(7,"(URCA/2020.2) Um fino cilindro de vidro com a extremidade direita fechada é mantido na horizontal, a outra extremidade possui um êmbolo e em seu interior há duas porções de gases ideais A e B separados entre si por uma pequena gota de mercúrio, como mostra a figura abaixo. Na configuração “a”, o volume do cilindro é \\(V_0 = 180\\ cm^{3}\\) e a posição da gota de mercúrio é \\(1/3\\) do comprimento do cilindro. A seguir, na configuração “b”, o êmbolo é pressionado reduzindo o volume do cilindro em 10%. Nessa situação, considerando uma seção transversal de \\(4\\ cm^{2}\\), segue-se que o deslocamento da gota de mercúrio é de:\n\n{{imgx:1}}",
  ["0,0 cm","0,5 cm","1,0 cm","1,5 cm","2,0 cm"],[1,2])
F(8,"(URCA/2020.2) A junção de diversas peças idênticas formando um padrão xadrez é mostrada na figura abaixo. Nela, se vê que o padrão alterna entre peças de latão e de aço. Sabe-se que essa estrutura tem sua extremidade esquerda mantida à \\(100\\,^{\\circ}\\mathrm{C}\\), ao passo em que a extremidade direita é mantida à \\(0\\,^{\\circ}\\mathrm{C}\\). Ao atingir o regime estacionário, determine o fluxo de calor total. Dados: as condutibilidades térmicas do latão e do aço valem respectivamente \\(0,2\\ cal/cm.s.^{\\circ}\\mathrm{C}\\) e \\(0,1\\ cal/cm.s.^{\\circ}\\mathrm{C}\\), a área das peças é de \\(13\\ cm^{2}\\) e a espessura de \\(2\\ cm\\).\n\n{{img:3}}",
  ["%d cal/s"%k for k in (65,70,75,80,85)],[1,2,4])
F(10,"(URCA/2020.2) Um experimento conduzido por estudantes, no laboratório, visava obter a força com a qual as armaduras planas de um capacitor carregado são atraídas entre si. O setup do experimento consiste num capacitor carregado com sua armadura plana erguida por intermédio de uma massa, \\(m = 90\\ g\\), suspensa por polias, que está descendo com velocidade constante, conforme mostrado na figura abaixo. O capacitor possui área superfícial de \\(A = 2\\pi\\ cm^{2}\\) em cada armadura e está desconectado de qualquer fonte. Nessa condição, qual a carga armazenada na placa positiva do capacitor?\n\n{{img:3}}",
  ["5,0 \\(\\mu C\\)","10 \\(\\mu C\\)","15 \\(\\mu C\\)","20 \\(\\mu C\\)","25 \\(\\mu C\\)"],[1,2,4])
F(12,"(URCA/2020.2) O circuito de uma lâmpada piscante, bastante utilizado como sinalização nas obras de estrada, é apresentado na figura abaixo. Nele, um capacitor \\(C = 0,3\\ \\mu F\\), inicialmente descarregado, é ligado em paralelo com uma pequena lâmpada fluorescente \\(L\\) (de capacitância desprezível). O funcionamento do circuito se dá a partir de ciclos de carregamento e descarregamento do capacitor, durante o qual a lâmpada pisca uma vez por ciclo. Há passagem de corrente através da lâmpada sempre que seus terminais atingem a tensão de ruptura \\(V_L = 86,0\\ V\\). Qual deve ser a força eletromotriz (fem) da fonte para que, durante a etapa de carregamento, a corrente final seja \\(60\\,\\%\\) da corrente inicial que atinge o capacitor?\n\n{{imgx:1}}",
  ["175 \\(V\\)","200 \\(V\\)","215 \\(V\\)","245 \\(V\\)","275 \\(V\\)"],[1,2,3,4])
F(13,"(URCA/2020.2) Dois longos fios A e B, retos e paralelos, situados no vácuo, separados um do outro por \\(l = 2\\ cm\\), são percorridos por correntes contrárias, ambas de intensidade \\(i = 0,4\\ A\\), como mostra a figura. Considere que a permeabilidade magnética do vácuo é: \\(\\mu_0 = 4\\pi \\times 10^{-7}\\ Tm/A\\). A respeito disso, marque a alternativa correta:",
  ["Os fios devem se repelir com uma força de módulo \\(F = 1,6\\ \\mu N\\) para cada metro de fio;","Os fios devem se atrair com uma força de módulo \\(F = 1,6\\ \\mu N\\) para cada metro de fio;","As correntes, em sentido contrário, devem se neutralizar, de modo que, a força anula-se;","Os fios devem se repelir com uma força de módulo \\(F = 3,2\\ \\mu N\\) para cada metro de fio;","Os fios devem se atrair com uma força de módulo \\(F = 3,2\\ \\mu N\\) para cada metro de fio;"],[1,2,3,4,5],
  "enunciado e alternativas lidos no recorte (as imagens eram só o texto desenhado); o PDF cita 'como mostra a figura' mas não há figura no recorte (gabarito oficial: anulada)")
F(16,"(URCA/2020.2) Sabendo que \\(A = \\begin{pmatrix} a & 1 \\\\ 1 & 0 \\end{pmatrix}\\), o valor real de \\(a\\) para que o determinante da matriz \\(A^{2} + 2A\\) seja igual a zero é:",
  ["1","\\(\\frac{-3}{2}\\)","\\(\\frac{1+\\sqrt{2}}{2}\\)","\\(-2\\)","\\(-1\\)"],[1,2,3,4],
  "enunciado, matriz e alternativas lidos no recorte; cabeçalho 'PROVA DE MATEMÁTICA' (de outra questão/seção) tirado do começo")
F(17,"(URCA/2020.2) Sabendo que um terço da área total de um cubo é \\(32\\ cm^{2}\\), a medida da sua diagonal e volume são dados, respectivamente, por:",
  ["\\(4\\sqrt{3}\\ cm\\) e \\(64\\ cm^{3}\\)","\\(4\\ cm\\) e \\(32\\ cm^{3}\\)","\\(4\\sqrt{3}\\ cm\\) e \\(32\\ cm^{3}\\)","\\(2\\ cm\\) e \\(64\\ cm^{3}\\)","\\(4\\ cm\\) e \\(64\\ cm^{3}\\)"],[1,2,3,4,5])
F(18,"(URCA/2020.2) A equação da reta r que passa pelo ponto (1,1) e tangencia a circunferência \\(x^{2} - 2x + y^{2} = 0\\) é:",None,[1])
F(19,"(URCA/2020.2) Denotando por \\(\\binom{n}{p}\\) como sendo o número de combinações de n elementos tomados p a p, qual o valor de x que satisfaz a equação abaixo\n\n\\(\\binom{2020}{x+1} = \\binom{2020}{x+3}\\) ?",None,[1])
F(20,"(URCA/2020.2) No lançamento simultâneo de n dados não viciados com seis faces (numerados de um até seis), a probabilidade de obtermos todas as faces voltadas para cima iguais é:",
  ["\\(\\frac{1}{\\binom{n}{6}}\\)","\\((6n)^{-1}\\)","\\(\\frac{6}{n!}\\)","\\(6^{-n}\\)","\\(6^{1-n}\\)"],[1,2])
F(21,"(URCA/2020.2) Considerando S como sendo o conjunto solução real da equação \\(x|x| - 2x + 1 = 0\\), é CORRETO afirmar que:",
  ["\\(1 \\notin S\\)","\\(\\sqrt{2} - 1 \\in S\\)","\\(-\\sqrt{2} - 1 \\in S\\)","S não contém nenhum número irracional","S é um conjunto vazio"],[1,2])
F(22,"(URCA/2020.2) Na sequência finita abaixo\n\n(2,5,4,-5,8,-15,16,-25, . . ., 512),\n\nos termos de ordem impar formam uma progressão geométrica e os termos de ordem par formam uma progressão aritmética. Qual é o valor da soma de todos os termos dessa sequência?",
  ["745","782","807","1022","1097"],[1])
F(23,"(URCA/2020.2) Se \\(\\cos x = \\frac{1}{3}\\), então \\(|\\mathrm{sen}\\,2x| + |\\cos 2x|\\) vale:",
  ["1","\\(\\frac{17}{81}\\)","\\(\\frac{4\\sqrt{2}+7}{9}\\)","\\(\\frac{4\\sqrt{2}-7}{9}\\)","\\(\\frac{2\\sqrt{2}}{9}\\)"])
F(24,"(URCA/2020.2) O valor real de \\(x\\) que satisfaz a equação \\(20^{2x} - 2^{2x+1} = 40^{x}\\) é:",
  ["\\(x = \\log_{2} 10\\)","\\(x = \\log_{10} 2\\)","\\(x = \\log_{20} 4\\)","\\(x = \\log_{4} 20\\)","\\(x = \\log_{40} 2\\)"],[1])
F(25,"(URCA/2020.2) O conjunto solução da inequação \\(2\\,\\mathrm{sen}^{2}x + \\cos x > 2\\) para \\(0 \\le x \\le \\frac{\\pi}{2}\\) é:",
  ["\\(S = \\{x \\in \\mathbb{R} \\mid \\frac{\\pi}{4} < x < \\frac{\\pi}{2}\\}\\)","\\(S = \\{x \\in \\mathbb{R} \\mid \\frac{\\pi}{3} < x < \\frac{\\pi}{4}\\}\\)","\\(S = \\{x \\in \\mathbb{R} \\mid \\frac{\\pi}{6} < x < \\frac{\\pi}{3}\\}\\)","\\(S = \\{x \\in \\mathbb{R} \\mid \\frac{\\pi}{6} < x < \\frac{\\pi}{2}\\}\\)","\\(S = \\{x \\in \\mathbb{R} \\mid \\frac{\\pi}{3} < x < \\frac{\\pi}{2}\\}\\)"],[1])
F(26,"(URCA/2020.2) Qual a medida da diagonal do quadrado circunscrito à circunferência \\(x^{2} + y^{2} - 2x - 2y = 23\\)?",
  ["\\(5\\sqrt{5}\\)","10","\\(\\sqrt{2}\\)","\\(10\\sqrt{2}\\)","\\(\\frac{\\sqrt{5}}{5}\\)"],[1,2,3])
F(27,"(URCA/2020.2) O valor da expressão \\(E = \\dfrac{\\mathrm{sen}\\,240^{\\circ} + \\cos 120^{\\circ}}{\\mathrm{sen}\\,120^{\\circ} - \\cos 240^{\\circ}}\\) é:",
  ["-1","\\(\\frac{\\sqrt{3}}{3}\\)","\\(\\frac{\\sqrt{3}}{2}\\)","\\(\\sqrt{3}\\)","1"],[1,2,3,4])
F(28,"(URCA/2020.2) Dada a função \\(f(x) = \\log_{10}\\left(\\frac{x}{10}\\right) + 2020\\), qual o valor de \\(f^{-1}(2020)\\)?",
  ["\\(\\frac{1}{10}\\)","1","10","100","1000"],[1,2])
F(29,"(URCA/2020.2) Seja C uma circunferência e \\(p_1, p_2, \\ldots, p_{20} \\in C\\) pontos distintos. Quantos triângulos ficam determinados por esses pontos?",
  ["1120","1140","4540","6840","7820"],[1,2])
F(30,"(URCA/2020.2) Em um cilindro circular reto de altura 1 m, sabe-se que a razão entre a área lateral e a área total é \\(\\frac{1}{3}\\). Qual o valor do raio da base?",
  ["1 m","2 m","3 m","4 m","5 m"])
# Q031: só tira o cabeçalho de seção; C e D idênticas no PDF (gabarito oficial: anulada)
marca(L,'P9711-Q031',"conferido no recorte: alternativas C e D realmente idênticas no PDF (C6H8N4O2), gabarito oficial anulada; nada a mudar nas alternativas; cabeçalho 'PROVA DE QUÍMICA' tirado do começo")
c=_carrega(L); c['P9711-Q031']['statement_sub']=[[r"\A<u>\*\*PROVA DE QUÍMICA \(QUESTÕES - 31 A 45\)\*\*</u>\n\n",""]]; _grava(L,c)
c=_carrega(L)
c['P9711-Q044']={"motivo":"alternativa E: reação nuclear desenhada transcrita em KaTeX (imagem 1 removida)","alternativas":{"E":"Quando um núcleo de \\({}^{235}\\mathrm{U}\\) emite uma partícula alfa, seu número atômico diminui duas unidades, dando o átomo de tório: \\({}^{235}_{92}\\mathrm{U} \\rightarrow {}^{231}_{90}\\mathrm{Th} + {}^{4}_{2}\\alpha\\)"},"remove_imagens":[1]}
c['P9711-Q056']={"motivo":"sublinhado (convenção do nome científico) refeito conforme o recorte: A sem sublinhado; B, C, D e E sublinhadas","alternativas":{
 "A":"Aratasaurus museunacionali, Ubirajara jubatus, Santantaraptor placidus, Angaturama limai",
 "B":"<u>Aratasaurus Museunacionali, Ubirajara Jubatus, Santantaraptor Placidus, Angaturama Limai</u>",
 "C":"<u>Aratasaurus museunacionali, Ubirajara jubatus, Santantaraptor placidus, Angaturama limai</u>",
 "D":"<u>Aratasaurus museunacionali, ubirajara jubatus, santantaraptor placidus, angaturama limai</u>",
 "E":"<u>aratasaurus Museunacionali, ubirajara Jubatus, santantaraptor Placidus, angaturama Limai</u>"}}
_grava(L,c)

c=_carrega(L)
c['P9711-Q007']['imagens_extra']=[R+'/ferramentas_nuvem/fabrica/correcoes_parciais_urca/P9711_img/P9711_Q007_fig.png']
c['P9711-Q007']['motivo']+="; figura (configurações a e b) estava na página seguinte e foi recortada da página 3 do PDF"
c['P9711-Q012']['imagens_extra']=[R+'/ferramentas_nuvem/fabrica/correcoes_parciais_urca/P9711_img/P9711_Q012_fig.png']
c['P9711-Q012']['motivo']+="; figura do circuito recortada sem as linhas de texto que vinham coladas na imagem original"
_grava(L,c)

# ---- conferências gerais (questões que NÃO eram pendentes) ----
c=_carrega(L)
c['P9711-Q004']={"motivo":"o extrator colou no começo do enunciado a alternativa E da questão 3 ('tan ... = 7 3'): tirada","statement_sub":[[r"\Atan\*\*\(URCA/2020\.2\)\*\*<sup>1</sup> = 7 3 \*\*Uma","(URCA/2020.2) Uma"]]}
c['P9711-Q015']={"motivo":"alternativa A: expoente da constante de Planck (10^-34) arrumado; alternativa B: fórmula do efeito fotoelétrico transcrita (texto da alternativa estava embaralhado com a fórmula); imagem 1 removida","alternativas":{
 "A":"O físico Mas Karl Ernst Plank (1858 – 1947) evidenciou que a radiação eletromagnética com a frequência “f” era constituída de uma forma perfeitamente contínua com valor energético calculado pela expressão “ E = h. f”, onde “h” é a denominada constante de Plank, cujo valor é igual a 6,63 x 10<sup>-34</sup> J.s.",
 "B":"O físico Albert Einstein (1879-1955) interpretando o efeito fotoelétrico afirmou que a energia é conservada, que a energia do fóton deve ser igual à soma da função trabalho “W<sub>o</sub>” com a energia cinética do elétron emitida, ou seja, “\\(hf = \\mathrm{Wo} + \\left(\\frac{mv^{2}}{2}\\right)\\)”. Enfatizou que o número de elétrons emitidos é proporcional à intensidade da luz incidente e a velocidade estava relacionada com a intensidade."},"remove_imagens":[1]}
c['P9711-Q034']={"motivo":"alternativas: expoentes de 10 (superescritos) tinham virado '1025' etc.; conferido no PDF","alternativas":{"A":"4,8 x· 10<sup>25</sup>","B":"4,0 x· 10<sup>26</sup>","C":"18,8 x. 10<sup>19</sup>","D":"12 . 10<sup>27</sup>","E":"24. 10<sup>19</sup>"}}
c['P9711-Q045']={"motivo":"alternativas A e B: expoentes embaralhados ('10-4. -8'); conferido no PDF","alternativas":{"A":"2,25 . 10<sup>-4</sup>.","B":"2,25 . 10<sup>-8</sup>"}}
_grava(L,c)

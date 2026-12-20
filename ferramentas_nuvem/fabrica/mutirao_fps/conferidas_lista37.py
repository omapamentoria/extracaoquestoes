import re
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
def rawm(o,motivo,pares,**kw):
    c=_carrega(L); e=c.get(o,{}); e.setdefault("statement_sub",[]).extend(pares); e.update(kw); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo; c[o]=e; _grava(L,c)
def h(s): return " ".join(w[0::2] for w in s.split(" "))
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13625 (FPS Outros Cursos 2019.1 - Grupo I)
ok("P13625-Q015",motivo="texto-base (O mulato) conferido na página; o sinal solto da extração não está no texto impresso")
ok("P13625-Q019-ING",motivo="conferido na página; o hífen é de palavra composta")
rawm("P13625-Q025","tabela HbA1c × GME: letras duplicadas na extração (HHbbAA11cc, 9977 mmgg//ddll): lida na página",[[re.escape(c),h(c)] for c in ("HHbbAA11cc","9977 mmgg//ddll","112266 mmgg//ddll")])
ok("P13625-Q027",motivo="tabela dos três médicos conferida na página (horas, valor investido, anos)")
full(L,"P13625-Q030","As funções horárias que descrevem as posições de dois corpos, *A* e *B*, que se movem em linhas paralelas, são: \\(s_A(t) = c_A + 40t\\) e \\(s_B(t) = c_B + 50t\\). O espaço *s* está expresso em metros, o tempo *t* está expresso em segundos, e \\(c_A\\) e \\(c_B\\) são constantes expressas em metros. Sabe-se que em \\(t = 0\\), \\(s_A - s_B = 50\\ m\\). Determine o instante de tempo em que as posições dos dois corpos coincidem, isto é, \\(s_A - s_B = 0\\). Dê sua resposta em **segundos**.",
     motivo="as funções s_A(t) e s_B(t), as constantes c_A, c_B e t = 0 estavam quase todas sumidas: lidas na página e transcritas em KaTeX (50 − 10t = 0 → 5 s)")
full(L,"P13625-Q031","Um bloco de massa 1,0 kg está pendurado na extremidade de uma mola de constante elástica *k*, presa ao teto de um elevador. Quando o elevador está em repouso (figura (A)), um estudante mede que a deformação da mola é de 5,0 cm. Calcule a deformação **adicional** da mola quando o elevador está subindo (figura (B)) com uma aceleração \\(a = g/5\\), onde \\(g = 10\\ m/s^2\\) é a aceleração da gravidade no local.\n\n{{img:1}}",
     alts=["0,0 cm","1,0 cm","2,0 cm","3,0 cm","4,0 cm"],
     motivo="a = g/5, g = 10 m/s² e a unidade cm das alternativas estavam sumidas: lidas na página (deformação adicional = 5,0 cm × 1/5 = 1,0 cm)")
full(L,"P13625-Q032","Uma bola de tênis é abandonada de uma altura de 4 metros e, ao atingir o solo, retorna verticalmente para cima, chegando a uma altura de 1 m. Considere que a energia dissipada no processo de retorno da bola é totalmente utilizada para aumentar a temperatura da bola. Calcule a variação aproximada da temperatura da bola, em kelvins. Suponha que o calor específico da borracha de que é feita a bola é \\(2 \\times 10^{3}\\ J/kg \\cdot K\\).\n\n{{img:1}}",
     motivo="o calor específico (2 × 10³ J/kg·K) estava sumido e a figura no meio da frase: lido na página (m·g·3 = m·c·ΔT → 0,015 K)")
full(L,"P13625-Q033","O submarino nuclear que a marinha brasileira está produzindo deve ter uma massa \\(m = 6 \\times 10^{3}\\) toneladas e um volume aproximado de \\(V = 9 \\times 10^{3}\\ m^{3}\\). Suponha que quando o submarino está sendo testado na plataforma de testes, encontra-se parcialmente submerso. Determine a fração do volume do submarino que está submersa. Considere que a densidade da água no local é igual a 10<sup>3</sup> kg/m<sup>3</sup>.",
     motivo="m = 6 × 10³ toneladas e V = 9 × 10³ m³ estavam com os símbolos e expoentes sumidos: lidos na página (6 × 10⁶ kg ÷ 9 × 10⁶ kg = 2/3)")
full(L,"P13625-Q036","Duas partículas A e B, eletrizadas com cargas elétricas \\(q_A = +e\\) e \\(q_B = +3e\\), possuem massas \\(m_A = m\\) e \\(m_B = 4m\\). As partículas penetram numa região onde existe um campo magnético uniforme **B**, que aponta para dentro do papel, com velocidades uniformes iguais, \\(\\mathbf{v}_A = \\mathbf{v}_B = \\mathbf{v}\\), perpendiculares ao campo, como mostrado na figura. Devido à interação com o campo **B**, as partículas descrevem movimentos circulares uniformes de raios \\(r_A\\) e \\(r_B\\). Calcule a razão \\(r_A/r_B\\).\n\n{{img:1}}",
     motivo="cargas, massas, velocidades e a pergunta final ('Calcule a razão r_A/r_B') estavam sumidas: lidas na página e transcritas (r = mv/(qB) → (m/e) ÷ (4m/3e) = 0,75)")
full(L,"P13625-Q037","Três lâmpadas incandescentes \\(L_1\\), \\(L_2\\) e \\(L_3\\) são ligadas como indicado no circuito abaixo. Cada lâmpada é especificada pelo fabricante como: \\(L_1\\) (6 W − 6 V), \\(L_2\\) (2 W − 6 V) e \\(L_3\\) (4 W − 6 V). Entre os pontos A e B, liga-se uma bateria ideal cuja d.d.p. é V = 3,0 volts. Calcule o valor da corrente que flui através da lâmpada \\(L_1\\).\n\n{{img:1}}",
     alts=["0,10 A","0,15 A","0,20 A","0,25 A","0,30 A"],
     motivo="nomes das lâmpadas, potências, tensões e a unidade A das alternativas estavam sumidos: lidos na página; sobra de texto-base vazio ('7') tirada")
full(L,"P13625-Q038","Determine qual deve ser o menor tamanho *h* que um espelho plano deve ter, para que um homem de 1,80 m de altura, em frente a esse espelho, possa ver sua imagem completa. Dê sua resposta em cm, supondo que o espelho foi posicionado corretamente para que essa situação fosse possível.\n\n{{img:1}}",
     motivo="figura que estava no meio da frase movida para depois do enunciado; h conferido na página")
full(L,"P13625-Q039","Um feixe de luz monocromática verde, de comprimento de onda igual a 550 nm, se propaga no vácuo, com velocidade igual a *c*. O feixe incide sobre uma superfície de vidro onde sua velocidade passa a ser 0,8 *c*. Calcule o comprimento de onda deste feixe de luz dentro do vidro. Dê sua reposta em nm. Dado: \\(1\\ nm = 10^{-9}\\ m\\).",
     motivo="'c', '0,8 c' e '1 nm = 10⁻⁹ m' estavam sumidos: lidos na página (a palavra 'reposta' é como está impressa) (λ = 550 × 0,8 = 440 nm)")
full(L,"P13625-Q042","500 mL de uma solução alcoólica 0,02 mol/L foi preparada utilizando-se 0,74 g de soluto. Este soluto (dados: H=1 g/mol; C = 12 g/mol; O = 16 g/mol) pode ser:",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4,5,6,7,8,9],extra=[FG+"P13625_Q042_%s.png"%x for x in "ABCDE"],
     motivo="as 5 estruturas das alternativas (A propan-1-ol, B butano-2,3-diol, C fenol, D 2-metilpropan-1-ol, E ciclo-hexanol) eram 9 imagens soltas misturadas com letras: recortadas uma a uma da página 16 (M = 0,74 ÷ (0,5 × 0,02) = 74 g/mol → D)")
full(L,"P13625-Q043","As soluções são corriqueiramente preparadas num laboratório de química. Para utilizações que exigem maior precisão é necessário utilizar a vidraria adequada. Indique a alternativa que mostra a representação de um balão volumétrico, utilizado para o preparo de soluções.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=list(range(1,11)),extra=[FG+"P13625_Q043_%s.png"%x for x in "ABCDE"],
     motivo="as 5 vidrarias (A erlenmeyer, B condensador, C balão volumétrico, D funil de separação, E balão de fundo redondo de duas bocas) eram 10 imagens soltas com letras no texto: recortadas uma a uma da página 16")
ok("P13625-Q044",motivo="folha de grafeno e nanotubo conferidos")
ok("P13625-Q045",motivo="esquema do ciclo da água conferido (I e II legíveis); 'Adaptado de' é o crédito")
ok("P13625-Q046",motivo="esquema da blástula conferido")
ok("P13625-Q050",motivo="cartaz de vacinação conferido; o endereço é o crédito")
ok("P13625-Q052",motivo="esquema da célula vegetal (1 a 5) conferido")
ok("P13625-Q054",motivo="ilustração do anu e do boi conferida")
# (Q015: a seta → do item 2 foi corrigida direto em correcoes/fps.json: statement_sub "\uf0e0" -> "→")

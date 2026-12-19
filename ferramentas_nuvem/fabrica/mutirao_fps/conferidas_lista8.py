def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
# ---- P13641 (Medicina 2020.1 dia 2): fórmulas desenhadas que sumiram sem alerta (lidas na página)
raw("P13641-Q020","a fórmula do IFCBS (fração) não saiu do PDF: lida na página 11 e transcrita em KaTeX",statement_sub=[[r"dado por\n\n,\n\ncom","dado por\n\n\\(IFCBS = \\dfrac{(H)^2 \\times (CC)}{(ASC) \\times (CVT)}\\),\n\ncom"]])
full(L,"P13641-Q026","Uma bola de tênis colide com o chão e sobe verticalmente de uma distância de 1,25 m. Determine o intervalo de tempo que a bola permanece no ar antes de colidir novamente com o chão, ou seja, o tempo entre duas colisões subsequentes. Desconsidere o atrito da bola com o ar e considere que a aceleração da gravidade no local é de \\(10\\ m/s^2\\). Dê sua resposta em *segundos*.",
     remove=[1],motivo="o valor da gravidade (10 m/s²) era uma imagem solta no começo e a frase estava cortada: reescrita lendo a página 12")
full(L,"P13641-Q029","Determine, <u>aproximadamente,</u> a altura da atmosfera da Terra, medida a partir do nível do mar. Para isto suponha que a densidade do ar é constante e igual a \\(1{,}3\\ kg/m^3\\), a pressão no nível do mar é \\(P = 10^5\\ N/m^2\\) e \\(g = 10\\ m/s^2\\).",
     motivo="os valores (densidade, pressão, g) não saíram do PDF: lidos na página 13 e transcritos em KaTeX")
# ---- cabeçalhos de página colados no começo de questões já publicadas
raw("P13653-Q011","cabeçalho da página ('Português/Literatura Questões de 11 a 24 / Inglês Questões de 25 a 32' e a faixa) tirado do enunciado",statement_sub=[[r"\A\{\{img:1\}\}\n\n\(Português/Literatura\) Questões de 11 a 24\n\n\(Inglês\) Questões de 25 a 32\n\n",""]],remove_imagens=[1])
raw("P13655-Q001","cabeçalho da página ('Questões de 01 a 40' e a faixa) tirado do enunciado",statement_sub=[[r"\A\{\{img:1\}\}\n\nQuestões de 01 a 40\n\n",""]],remove_imagens=[1])

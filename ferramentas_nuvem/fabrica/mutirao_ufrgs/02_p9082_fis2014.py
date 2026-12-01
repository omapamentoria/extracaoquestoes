# UFRGS 2014 Fisica (P9082): Q10 alternativas = 5 graficos (recortados da imagem unica da pag. 4); Q20 simbolos "kΩ"; Q23 tabela das reacoes nucleares; Q24 texto separado da Q23.
import sys,fitz; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
PDF="DRIVE NOVO/Públicas/UFRGS/2014/UFRGS_2014_FIS.pdf"
qf,qs,por=prova("P9082")
q=por[10]; q["imagens"]=[i for i in q["imagens"] if i["id"]==1]; q["alternativas"]=[{"letra":L,"texto":""} for L in "ABCDE"]
bandas=[(278,309-0),(309,551),(583,826),(858,1098),(1129,1370)]   # faixas (px a 3x, a partir de y=270 pt) das 5 graficos, ver gaps na imagem unica
faixas=[(35,278),(309,551),(583,826),(858,1098),(1129,1370)]
for L,(a,b) in zip("ABCDE",faixas):
    y0=270+(a-8)/3; y1=270+(b+8)/3
    recorta("P9082",PDF,4,(380,y0,500,y1),f"Q010_alt{L}.png"); n=add_img(q,f"Q010_alt{L}.png",4,(380,y0,500,y1)); alts(q,{L:"{{img:%d}}"%n})
q["enunciado"]=q["enunciado"].replace("{{img:2}}\n\n","")
motivo("P9082",10,"alternativas A–E são 5 gráficos: recortados da imagem da pág. 4 (UFRGS/02)")
q=por[20]; q["imagens"]=[i for i in q["imagens"] if i["id"]==1]
q["enunciado"]=("Observe o segmento de circuito.\n\n{{img:1}}\n\nNo circuito, V<sub>A</sub>=-20 V e V<sub>B</sub>=10 V são os potenciais nas extremidades **A** e **B**; e ***R<sub>1</sub>***=2 kΩ, ***R<sub>2</sub>***=8 kΩ e ***R<sub>3</sub>***=5 kΩ são os valores das resistências elétricas presentes. Nessa situação, os potenciais nos pontos **a** e **b** são, respectivamente,")
motivo("P9082",20,"as 3 imagens pequenas eram o símbolo Ω de kΩ; conferido no recorte da pág. 7 (UFRGS/02)")
S=lambda a,z,s:f"<sup>{a}</sup><sub>{z}</sub>{s}"
q=por[23]; q["imagens"]=[]
q["enunciado"]=("Escolha a opção que associa as colunas da tabela abaixo, de modo a completar corretamente as lacunas pontilhadas nas reações nucleares indicadas na coluna da esquerda.\n\n"
"| Reação | Complemento |\n|---|---|\n"
f"| I- {S(222,88,'Ra')} → {S(218,86,'Rn')} + ..... | (a) {S(23,12,'Mg')} |\n| | (b) {S(14,7,'N')} |\n"
f"| II- {S(143,61,'Pm')} → {S(143,61,'Pm')} + ..... | (c) 2β<sup>+</sup> |\n| | (d) β<sup>–</sup> + β<sup>+</sup> |\n"
f"| III- {S(14,6,'C')} → β<sup>–</sup> + ῡ + ...... | (e) {S(12,6,'C')} |\n| | (f) γ |\n"
f"| IV- ..... → {S(23,11,'Na')} + β<sup>+</sup> + υ | (g) {S(24,11,'Na')} |\n| | (h) {S(4,2,'α')} |")
alts(q,{"A":"(h) – (d) – (b) – (g)","B":"(c) – (d) – (e) – (g)","C":"(h) – (f) – (b) – (a)","D":"(c) – (f) – (e) – (a)","E":"(h) – (d) – (b) – (a)"}); q["apos_alternativas"]=""
motivo("P9082",23,"tabela das reações nucleares transcrita dos recortes das págs. 8; conferida com o gabarito (C) (UFRGS/02)")
q=por[24]; q["imagens"]=[]
q["enunciado"]=("No texto abaixo, Richard Feynman, Prêmio Nobel de Física de 1965, ilustra os conhecimentos sobre a luz no início do século XX.\n\n“Naquela época, a luz era uma onda nas segundas, quartas e sextas-feiras, e um conjunto de partículas nas terças, quintas e sábados. Sobrava o domingo para refletir sobre a questão!”\n\n{{fonte:1}}\n\nAssinale com **V** (verdadeiro) ou **F** (falso) as afirmações abaixo.\n\n"
"( ) As “partículas” que Feynman menciona são os fótons.\n\n( ) A grandeza característica da onda que permite calcular a energia dessas “partículas” é sua frequência ν, através da relação E=hν.\n\n( ) Uma experiência que coloca em evidência o comportamento ondulatório da luz é o efeito fotoelétrico.\n\n( ) O caráter corpuscular da luz é evidenciado por experiências de interferência e de difração.\n\nA sequência correta de preenchimento dos parênteses, de cima para baixo, é")
motivo("P9082",24,"texto separado da Q23 e símbolos ν conferidos no recorte da pág. 9 (UFRGS/02)")
salva(qf,qs)

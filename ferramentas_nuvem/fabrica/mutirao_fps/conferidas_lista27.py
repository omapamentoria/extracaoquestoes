FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
# ---- P13665 (Medicina 2025.1 dia 1) -- páginas de UMA coluna: sem divisão (NAO_DIVIDE em divide_colunas_fps.py)
full(L,"P13665-Q001","No ano passado, o salário de um médico era 80% do valor do salário do diretor do hospital. No começo deste ano, o salário do médico aumentou 15% enquanto o salário do diretor aumentou 38%. Qual percentual do novo salário do diretor representa o novo salário do médico?",
     alts=["\\(66\\,\\tfrac{2}{3}\\,\\%\\)","\\(65\\,\\tfrac{1}{3}\\,\\%\\)","65 %","\\(64\\,\\tfrac{1}{3}\\,\\%\\)","\\(64\\,\\tfrac{2}{3}\\,\\%\\)"],
     motivo="as frações mistas das alternativas (66 2/3 %, 65 1/3 %, 64 1/3 %, 64 2/3 %) saíram erradas na extração: lidas no recorte e transcritas em KaTeX (80%·1,15/1,38 = 66 2/3 %)")
ok("P13665-Q002",motivo="gráfico, texto-base e tabela das 5 colunas conferidos contra a página")
full(L,"P13665-Q005","A temperatura, \\(T(t)\\), em graus Celsius, de um paciente com uma doença de 6 dias, é dada, aproximadamente, por\n\n\\(T(t) = 38{,}7^\\circ + 1{,}6^\\circ \\cdot \\cos\\left(\\dfrac{\\pi t}{3}\\right)\\),\n\nonde \\(t\\) é o número de dias passados desde o início da doença. Qual a temperatura do paciente ao final do segundo dia?",
     motivo="o π e a fração da fórmula (cos(πt/3)) estavam fora do lugar: lidos no recorte e transcritos em KaTeX")
full(L,"P13665-Q008","O tálio-201 é frequentemente usado em testes de estresse cardíaco. O tálio-201 deixa o organismo do paciente a uma taxa exponencial, que obedece à fórmula \\(P(t) = P(0) \\cdot 2^{-t/72}\\), onde o tempo \\(t\\) está em horas e \\(P(t)\\) é a quantidade de unidades de tálio-201 presente no organismo do paciente, após \\(t\\) horas. Se, a um paciente com doença arterial coronariana, são administradas 100 unidades de tálio-201, quanto ainda permanece no sistema desse paciente, após 24 horas? Indique o valor inteiro mais próximo do valor obtido. Dado: use a aproximação \\(\\sqrt[3]{2} \\approx 1{,}26\\).",
     motivo="a raiz cúbica (∛2 ≈ 1,26) saiu com código de fonte quebrado ((cid:3119)) e a frase partida: relida no recorte e transcrita em KaTeX")
full(L,"P13665-Q010","A entropia da informação \\(H\\), em bits, de uma senha gerada aleatoriamente, que contém \\(L\\) caracteres, é dada por \\(H = L \\cdot \\log_2 N\\), onde \\(N\\) é o número de símbolos que podem ser utilizados na senha. Quantos símbolos precisamos para produzir uma senha de 8 caracteres com entropia de 48 bits?",
     motivo="a fórmula saiu com letras matemáticas especiais: relida no recorte e transcrita em KaTeX (48 = 8·log₂N → N = 64)")
ok("P13665-Q016",motivo="conferido no recorte; é a mesma questão do banco antigo (8135), alternativas na mesma ordem e gabarito A")
ok("P13665-Q021",motivo="conferido; o registro antigo parecido (8144) é de OUTRA questão: não casar")
ok("P13665-Q030",motivo="conferido; a figura 'Text 3' abaixo das alternativas é das Q31/Q32 (descartada daqui); o Text 2 (ômega-3) é ligado à questão")
ok("P13665-Q043",motivo="quadro das metrópoles conferido; mesma questão do banco antigo (8207), alternativas na mesma ordem, gabarito A")
ok("P13665-Q047",motivo="conferido; os hífens do endereço são da própria URL")
full(L,"P13665-Q031","**Text 3**\n\n{{imgx:1}}\n\nThe balance. Disponível em: https://www.thebalancemoney.com/universal-health-care-4156211. Acesso em: 22 set. 2024.\n\nThe main purpose of Text 3 is to",
     alts=["present different universal health care systems.","show the best national health care service.","defend the British system is the best model.","show that private services are of better quality.","detail the health care systems of three countries."],remove=[1],extra=[FG+"P13665_Q031_infografico.png"],
     motivo="a Q31 estava com a figura errada (a do 'Texto 3' em português, da Q15) e o título em português: colocado o infográfico 'How Universal Health Care Works' recortado da página 10")
full(L,"P13665-Q032","**Text 3**\n\n{{imgx:1}}\n\nThe balance. Disponível em: https://www.thebalancemoney.com/universal-health-care-4156211. Acesso em: 22 set. 2024.\n\nBased on the infographic, which of the following statements about the different types of universal health care systems is true?",
     extra=[FG+"P13665_Q031_infografico.png"],
     motivo="a Q32 usa o infográfico (Text 3), que não estava no enunciado: figura recortada da página 10 colocada aqui também")
_c=_carrega(L); _c.setdefault("_casa",{}).update({"P13665-Q016":[8135,"mesma questão do banco antigo (alternativas na mesma ordem, gabarito A); conferido"],"P13665-Q043":[8207,"mesma questão do banco antigo (alternativas na mesma ordem, gabarito A); conferido"]}); _c.setdefault("_nao_casa",{}).update({"P13665-Q021":[8144]}); _grava(L,_c)

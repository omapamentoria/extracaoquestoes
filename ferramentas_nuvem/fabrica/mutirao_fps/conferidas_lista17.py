def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
# ---- P13649 (Medicina 2022.2 dia 1)
raw("P13649-Q001","faixa 'MEDICINA' e título 'Questões de 01 a 10' tirados do enunciado; tabela conferida no recorte (as células vazias são vazias na prova: Arginina sem quantidade, Glicina e Leucina sem percentual)",statement_sub=[[r"\A\{\{img:1\}\}\n\nQuestões de 01 a 10\n\n",""]],remove_imagens=[1])
full(L,"P13649-Q003","As massas corporais, em kg, de 5 bebês, ao nascerem, foram registradas e as medidas obtidas estão na lista abaixo:\n\n3,9; 3,7; 4,0; 3,2; 3,7\n\nAdmitindo esta lista de dados, qual das alternativas a seguir é incorreta? Dado: use a aproximação \\(\\sqrt{7{,}6} \\approx 2{,}76\\)",remove=[1],
     motivo="a raiz quadrada da aproximação (√7,6 ≈ 2,76) era uma imagem pequena solta: lida no recorte e transcrita em KaTeX (média = 3,7 kg, logo 'C' é a incorreta)")
ok("P13649-Q018",motivo="conferido; a tirinha abaixo das alternativas é da questão seguinte (descartada daqui)")
ok("P13649-Q025",motivo="anúncio da escada conferido; 'Disponível em' é o crédito")
ok("P13649-Q026",motivo="cartum conferido; 'Disponível em' é o crédito")
raw("P13649-Q027","anúncio conferido; o crédito 'Acessado em 27 de abril de 2022' estava partido em dois parágrafos",statement_sub=[[r"abril de\n\n2022\.","abril de 2022."]])
ok("P13649-Q043",motivo="conferido; a foto abaixo das alternativas é ilustração da próxima seção, descartada daqui")
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# prontas com defeito (não apareciam como pendentes)
full(L,"P13649-Q007","O efeito de drogas anticâncer nas células de mamíferos pode ser medido observando o crescimento das células em uma placa e medindo seu tamanho após um determinado intervalo de tempo. Uma célula, com formato esférico, após um intervalo de tempo na placa, terá raio medindo 4 μm. Se a droga anticâncer doxorrubicina também for colocada na placa, o volume da célula diminuirá em 35%. Qual é o diâmetro final da célula, se a doxorrubicina for colocada na placa? Observação: 1 μm = 10<sup>-6</sup> m. Dado: use a aproximação\n\n\\(\\sqrt[3]{0{,}65} \\approx 0{,}87\\)",
     motivo="o índice 3 da raiz cúbica ficou solto e o radical sumiu: lido no recorte e transcrito em KaTeX (∛0,65 ≈ 0,87)")
full(L,"P13649-Q008","A altura de um bebê era de 42 cm e, uma segunda medida, tirada dois meses depois, foi de 48 cm. Admita que a altura do bebê aumenta segundo uma função de tipo exponencial, ou seja, que a altura h(t) do bebê, com t meses de vida, é dada por uma função da forma h(t) = h<sub>0</sub>.a<sup>t</sup>, para algumas constantes reais h<sub>0</sub> e a. Qual era a altura do bebê, em cm, um mês após a primeira medição? Dado: use a aproximação\n\n\\(\\sqrt{\\dfrac{8}{7}} \\approx 1{,}07\\). Indique o valor inteiro mais próximo do valor obtido.",
     motivo="a raiz quadrada de 8/7 estava com o radical e a fração embaralhados: lida no recorte e transcrita em KaTeX")
raw("P13649-Q011","faixa 'LINGUAGENS, CÓDIGOS E SUAS TECNOLOGIAS / Questões de 11 a 24' tirada do enunciado (é cabeçalho de seção)",statement_sub=[[r"\A\{\{img:1\}\}\n\n",""]],remove_imagens=[1])
full(L,"P13649-Q019","**TEXTO 9**\n\n{{imgx:1}}\n\nhttps://arteemanhasdalingua.blogspot.com/2019/11/atividade-sobre-tirinha-da-turma-da.html. Acesso em 18/05/22.\n\nA compreensão do **Texto 9** nos permite afirmar que:",extra=[FG+"P13649_Q019_tirinha.png"],
     motivo="a tirinha do Texto 9 não estava na questão (a extração a deixou depois das alternativas da Q18): recortada da página 7 e colocada no lugar")
full(L,"P13649-Q035","{{imgx:1}}\n\n*Orbis Terrarum Tabula Recens Emendata et in Lucem Edita Per N. Visscher.*\n\nAs mudanças culturais trazidas pelo Renascimento inquietaram as instituições e os valores culturais do final da Idade Média e do início dos tempos modernos. Houve renovações na filosofia, na estética, na literatura e na produção de conhecimentos. Nesse contexto, merece destaque a atuação de um intelectual que produziu em diferentes áreas do saber e da arte. Estamos nos referindo a:",extra=[FG+"P13649_Q035_mapa.png"],
     motivo="o mapa-múndi (Visscher) estava faltando e 'Questões de 35 a 50' (cabeçalho de seção) estava no enunciado: mapa recortado da página 11, cabeçalho tirado")

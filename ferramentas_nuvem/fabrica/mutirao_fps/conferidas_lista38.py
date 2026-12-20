import re
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
def rawm(o,motivo,pares,**kw):
    c=_carrega(L); e=c.get(o,{}); e.setdefault("statement_sub",[]).extend(pares); e.update(kw); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo; c[o]=e; _grava(L,c)
def h(s): return " ".join(w[0::2] for w in s.split(" "))
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13631 (FPS Outros Cursos 2019.2 - dia 1)
raw("P13631-Q005","asteriscos soltos no fim da alternativa D ('positiva*.*'): tirados; o resto confere com a página",alt_sub={"D":[re.escape("positiva*.*"),"positiva."]})
ok("P13631-Q008",motivo="as alternativas C e E são mesmo iguais ('1, 2 e 4, apenas') na prova impressa; gabarito é B, então não atrapalha")
raw("P13631-Q013","o item 3) estava colado no fim do item 2): separado como na página",statement_sub=[[r"autoridade\. 3\) O teor","autoridade.\n\n3) O teor"]])
ok("P13631-Q016",motivo="a imagem descartada era só a faixa 'INGLÊS/FPS' do cabeçalho da página seguinte; poema e itens conferidos na página")
ok("P13631-Q021-ING",motivo="a imagem descartada era só a faixa 'ESPANHOL/FPS' do cabeçalho da página seguinte; o cartum está no texto-base e confere")
ok("P13631-Q023",motivo="a imagem tem as duas tabelas (calorias por atividade e os cinco amigos); conferidas na página, nada a mudar")
raw("P13631-Q027","uma quebra de linha no meio da frase ('quais / doenças'): frase ligada; gráfico conferido na página",statement_sub=[[r"quais\n\ndoenças","quais doenças"]])
ok("P13631-Q029",motivo="a imagem descartada era só a faixa 'FÍSICA/FPS' do cabeçalho da página seguinte; enunciado (três itens de porcentagem) e alternativas conferidos na página")
full(L,"P13631-Q030","Em 2009, no Campeonato Mundial de Atletismo de Berlim, o atleta jamaicano Usain Bolt estabeleceu o recorde de tempo da corrida de 100 m rasos, em 9 s e 58 centésimos. A velocidade média do homem mais rápido do planeta é de, aproximadamente:",
     alts=["31,6 km/h","37,6 km/h","29,6 km/h","35,6 km/h","33,6 km/h"],
     motivo="unidade km/h estava em letras matemáticas soltas ('𝑘𝑚⁄ℎ'): reescrita como texto comum, conforme a página (100 ÷ 9,58 = 10,44 m/s = 37,6 km/h)")
full(L,"P13631-Q031","A torre de atracação do Zeppelin do Parque do Jiquiá, no Recife, é uma das únicas que ainda restam de pé no mundo. Para estimar sua altura, um aluno de Física sobe na torre e deixa cair, a partir do repouso, uma pedra, exatamente do topo da torre. O tempo que a pedra levou para atingir a base da torre foi estimado em 2,0 s. Determine a altura média da torre, em metros. Considere que a aceleração da gravidade no local é de 10 m/s<sup>2</sup>.",
     motivo="unidade m/s² estava em letras matemáticas soltas ('𝑚⁄𝑠²'): reescrita conforme a página (h = ½·10·2² = 20 m)")
full(L,"P13631-Q032","Admita que certa pessoa que precisa de 12 × 10<sup>3</sup> kJ de energia por dia, obtida por meio da alimentação diária, passe a consumir 13 × 10<sup>3</sup> kJ por dia. Para evitar o ganho de peso, esta pessoa passa a praticar natação, que consome, em média, 400 W de potência. Determine o tempo mínimo necessário por dia que esta pessoa terá que nadar para consumir os 10<sup>3</sup> kJ extras de energia. Dê sua resposta em **minutos**.",
     motivo="potências de 10 e unidade kJ estavam em letras matemáticas soltas: reescritas conforme a página (10⁶ J ÷ 400 W = 2500 s ≈ 42 min)")
full(L,"P13631-Q033","Um objeto de 2,0 kg é amarrado em um cordão fino e colocado para girar numa trajetória circular horizontal de raio R = 1,0 m, com velocidade tangencial constante *v* = 5,0 m/s, como ilustrado na Figura F1. Determine a força exercida pelo atleta. Dê sua resposta em **newtons**.\n\n{{img:1}}",
     motivo="figura F1 estava antes do enunciado (na página fica no topo da coluna seguinte): movida para depois; 'v = 5,0 m/s' reescrito como texto comum (F = m·v²/R = 50 N)")
full(L,"P13631-Q034","Considere a onda harmônica mostrada na Figura F2. Determine o período (T) e a frequência (f) desta oscilação. Dê suas respostas em segundos e em hertz, respectivamente.\n\n{{img:1}}",
     motivo="figura F2 estava antes do enunciado, mas na página vem depois da pergunta: movida (5 ciclos em 0,2 s → T = 0,04 s; f = 25 Hz)")
full(L,"P13631-Q035","A Figura F3 mostra um cubo de madeira de 4,0 cm de aresta colocado dentro de um recipiente com água à temperatura ambiente. Verifica-se que um comprimento *l* = 1,0 cm fica para fora da superfície de água. Determine a densidade média (ou massa específica) da madeira. Dê sua resposta em g/cm<sup>3</sup>. Considere que a densidade da água é 1,0 g/cm<sup>3</sup>.\n\n{{img:1}}",
     alts=["0,25 g/cm<sup>3</sup>","0,85 g/cm<sup>3</sup>","0,45 g/cm<sup>3</sup>","0,75 g/cm<sup>3</sup>","0,55 g/cm<sup>3</sup>"],
     motivo="unidades g/cm³ e 'l = 1,0 cm' em letras matemáticas soltas (e '0, 55' com espaço): reescritos conforme a página; figura F3 depois do enunciado (3 ÷ 4 = 0,75)")
full(L,"P13631-Q037","O gráfico da Figura F4 mostra a dependência do campo elétrico ***E*** criado por uma carga pontual q, em função da distância ***r***. Determine o valor desta carga em unidades de 10<sup>−6</sup> C. Suponha a seguinte constante: \\(k = \\dfrac{1}{4\\pi\\varepsilon_0} = 9 \\times 10^{9}\\ \\mathrm{N \\cdot m^2/C^2}\\)\n\n{{img:1}}",
     alts=["2,5 × 10<sup>−6</sup> C","1,0 × 10<sup>−6</sup> C","3,0 × 10<sup>−6</sup> C","1,5 × 10<sup>−6</sup> C","2,0 × 10<sup>−6</sup> C"],
     motivo="a constante pedida (k = 1/4πε₀ = 9 × 10⁹ N·m²/C²) tinha sumido do enunciado: lida na página e transcrita; figura F4 depois do enunciado; unidades C reescritas (E = 2,5×10³ V/m em r = 3,0 m dá q = 2,5 × 10⁻⁶ C)")
full(L,"P13631-Q038","No circuito mostrado na Figura F5, a bateria e o amperímetro são ideais. Sabe-se que, quando a chave C está aberta, a corrente medida pelo amperímetro é de 1,0 A. Determine a corrente medida pelo amperímetro quando a chave C estiver fechada, sabendo-se que *R*<sub>2</sub> = 2*R*<sub>1</sub>. Dê sua resposta em ampere.\n\n{{img:1}}",
     alts=["2,0 A","0,8 A","1,5 A","1,0 A","1,2 A"],
     motivo="R₂ = 2R₁ e unidade A em letras matemáticas soltas: reescritos conforme a página; figura F5 depois do enunciado (1 + 1/2 = 1,5 A)")
full(L,"P13631-Q039","À temperatura ambiente, o índice de refração do óleo de terebintina e da água são, respectivamente, 1,46 e 1,33 (para o comprimento de onda de 580 nm). A Figura F6 mostra um recipiente com uma camada de terebintina boiando na superfície da água. Escolha qual dos cinco caminhos mostrados melhor representa a propagação de um raio de luz através das camadas.\n\n{{img:1}}",
     motivo="a imagem descartada era só a faixa 'QUÍMICA/FPS' da página seguinte; figura F6 movida para depois do enunciado; texto conferido")
full(L,"P13631-Q044","Um aparato foi montado para verificação experimental da condutividade elétrica de algumas soluções aquosas. Indique a única alternativa em que todas as substâncias formariam soluções aquosas que, colocadas no béquer, acenderiam a lâmpada do aparato.\n\n{{img:1}}",
     motivo="a imagem descartada era só a faixa 'BIOLOGIA/FPS' da página seguinte; figura do aparato (que estava antes do enunciado) movida para depois; fórmulas das alternativas conferidas (NaCl, H₂SO₄ e LiOH)")
ok("P13631-Q047",motivo="figura do joelho conferida; o endereço da internet é o crédito impresso embaixo da figura")
ok("P13631-Q049",motivo="figura da teia alimentar conferida; 'Adaptado de...' é o crédito impresso embaixo da figura")
full(L,"P13631-Q050","Os tecidos musculares estão relacionados com a locomoção e outros movimentos do corpo, como a contração dos órgãos do tubo digestório, do coração e das artérias. Em relação ao tipo de tecido muscular, a sua ocorrência no corpo humano e ao tipo contração, assinale a alternativa correta do quadro abaixo.\n\n| | Tecido muscular | Ocorrência | Contração |\n|---|---|---|---|\n| A) | Liso | músculos esqueléticos | voluntária |\n| B) | Estriado cardíaco | coração | involuntária |\n| C) | Estriado esquelético | músculos esqueléticos | involuntária |\n| D) | Estriado esquelético | artérias | voluntária |\n| E) | Liso | coração | involuntária |",
     alts=["Liso; músculos esqueléticos; voluntária","Estriado cardíaco; coração; involuntária","Estriado esquelético; músculos esqueléticos; involuntária","Estriado esquelético; artérias; voluntária","Liso; coração; involuntária"],
     motivo="o quadro com as linhas A–E tinha sido partido em 5 mini-tabelas repetindo o cabeçalho: quadro lido na página e montado uma vez no enunciado, com as 5 alternativas em texto (tecido; ocorrência; contração)")
ok("P13631-Q052",motivo="figuras I e II (óvulos com vitelo) conferidas; o endereço é o crédito impresso embaixo da figura")
ok("P13631-Q054",motivo="esquema da planta (1, 2, 3) conferido; 'Adaptado de...' é o crédito; 'fotoperioidismo' está assim impresso na prova")

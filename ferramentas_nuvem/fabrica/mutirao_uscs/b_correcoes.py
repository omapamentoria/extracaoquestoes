# USCS (lote "uscs"), pendentes das provas P7354, P7359, P7361, P7367, P7372, P7375. Grava em correcoes/uscs_b.json (CORR_FILE).
import sys,os,json
R="/home/user/extracaoquestoes"
os.environ["CORR_FILE"]=R+"/ferramentas_nuvem/fabrica/correcoes/uscs_b.json"
sys.path.insert(0,R+"/ferramentas_nuvem/fabrica")
json.dump({},open(os.environ["CORR_FILE"],"w"))
from mutirao_util import *
import mutirao_util as U
L="uscs"; IMG=R+"/ferramentas_nuvem/fabrica/mutirao_uscs/img_b/"
F=lambda a,b:"\\(\\frac{%s}{%s}\\)"%(a,b)
def pend(o): return json.load(open(f"{R}/_banco/pendentes/{L}/{o}.json"))
def set_(o,**kw):
    c=U._carrega(L); e=c.setdefault(o,{}); e.update(kw); U._grava(L,c)
def mot(o,m):
    c=U._carrega(L); e=c.setdefault(o,{}); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+m; U._grava(L,c)
def prefixo(o,txt,extra,motivo):
    c=U._carrega(L); e=c.setdefault(o,{}); e.setdefault("statement_sub",[]).insert(0,[r"\A",txt.replace("\\","\\\\")]); e["imagens_extra"]=extra; U._grava(L,c); mot(o,motivo)
def troca(t,pares):
    for a,b in pares:
        assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    return t

# ================= P7354 (2024)
HDR2=("Leia a tirinha *robertinho idealista*, publicada pelo cartunista André Dahmer em seu perfil no Instagram em 19.10.2023, para responder às questões **01** e **02**.\n\n{{img:1}}\n\n")
full(L,"P7354-Q002",HDR2+"“Não tenho sanduíche de queijo, <u>mas</u> tenho ética.” (2<sup>o</sup> quadrinho)\n\nO termo sublinhado inicia uma oração que estabelece",
     motivo="cabeçalho da tirinha (\"Leia a tirinha robertinho idealista… André Dahmer… 19.10.2023\") que faltava recolocado; a fonte \"(AvóDezanove…, 2009.)\" que veio colada aqui é do romance das Q3–6 e saiu; romance (texto-base das Q3–6, que veio depois da alternativa E) levado para as Q3–6")
set_("P7354-Q002",fontes=[])
rom=pend("P7354-Q002")["apos_alternativas"]
rom=troca(rom,[("mais- -velhos","mais-velhos")])+"\n\n(*AvóDezanove e o segredo do soviético*, 2009.)"
set_("P7354-Q002",apos_alternativas=rom)
fx=move_base(L,"P7354-Q002",manual_E="um fato que representa a finalidade para a informação que o precede.",
  cab="Leia o trecho do romance *AvóDezanove e o segredo do soviético*, do escritor angolano Ondjaki, para responder às questões de **03** a **06**.")
print(fx)
full(L,"P7354-Q012","A soma das soluções possíveis da equação \\(\\operatorname{sen}(x\\pi)=\\frac{1}{2}\\), com \\(0\\le x\\le 4\\), é igual a",
     [F(9,2),"6",F(7,6),"1","3"],[1,2,3],"fração do enunciado e alternativas (desenhadas no PDF) lidas no recorte; gabarito B conferido pela conta (x=1/6, 5/6, 13/6, 17/6; soma 6)")
ed(L,"P7354-Q013",alts=[F(7,13),F(10,13),F(9,13),F(8,13),F(11,13)],remove=[1,2,3,4,5],motivo="alternativas (frações desenhadas no PDF) lidas no recorte; gabarito C conferido (1−28/91=9/13)")
full(L,"P7354-Q016","Certa plataforma de música estimou que o número de reproduções por dia de determinada faixa musical é dado pela fórmula \\(N(t)=200\\,000\\left(\\frac{9}{10}\\right)^{t}\\), em que t denota o número de dias após o lançamento da faixa musical. Segundo essa estimativa, usando \\(\\log_{10}2=\\frac{3}{10}\\) e \\(\\log_{10}3=\\frac{477}{1000}\\), o primeiro dia após o lançamento dessa faixa musical em que ela será reproduzida menos do que 1000 vezes será o",
     None,[1,2,3],"fórmula N(t) e valores dos logaritmos (desenhados no PDF) lidos no recorte; gabarito C conferido pela conta (t>50, 51º dia)")
full(L,"P7354-Q017","No triângulo ABC, o ponto P está sobre o lado \\(\\overline{AB}\\) e o ponto Q está sobre o lado \\(\\overline{AC}\\), de forma que os segmentos \\(\\overline{PQ}\\) e \\(\\overline{BC}\\) sejam paralelos, como na figura:\n\n{{imgx:1}}\n\nSabendo que AQ = 3 cm, AC = 5 cm e que a área do triângulo ABC é 20 cm<sup>2</sup>, a área do triângulo QPC é:",
     [F(23,4)+" cm<sup>2</sup>",F(21,8)+" cm<sup>2</sup>",F(22,7)+" cm<sup>2</sup>",F(24,5)+" cm<sup>2</sup>",F(20,9)+" cm<sup>2</sup>"],[1,2,3,4,5,6],
     "o começo do enunciado que o extrator deixou dentro da imagem foi passado para o texto, a figura foi recortada limpa da página (inclui \"fora de escala\") e as alternativas foram lidas no recorte; gabarito D conferido pela conta (24/5)",
     extra=[IMG+"P7354_Q017_figura.png"])
ed(L,"P7354-Q018",alts=["\\(3\\sqrt{5}\\) cm","\\(\\sqrt{15}\\) cm","\\(\\sqrt{5}\\) cm","\\(5\\sqrt{3}\\) cm","\\(5\\sqrt{5}\\) cm"],remove=[2,3,4,5,6],
   motivo="alternativas (raízes desenhadas no PDF) lidas no recorte; figura conferida; gabarito B conferido (15π → r=√15)")
full(L,"P7354-Q019","A aresta \\(\\overline{AB}\\) do tetraedro ABCD é perpendicular ao plano que contém a base BCD. As arestas \\(\\overline{AB}\\), \\(\\overline{BC}\\) e \\(\\overline{BD}\\) medem 3 cm e o ângulo \\(C\\hat{B}D\\) mede \\(\\theta\\), como na figura:\n\n{{imgx:1}}\n\nSabendo que \\(\\operatorname{sen}\\theta=\\frac{5}{6}\\), o volume do tetraedro é:",
     [F(14,5)+" cm<sup>3</sup>",F(12,7)+" cm<sup>3</sup>",F(15,4)+" cm<sup>3</sup>",F(13,6)+" cm<sup>3</sup>",F(16,3)+" cm<sup>3</sup>"],[1,2,3,4,5,6],
     "o enunciado que o extrator deixou dentro da imagem foi passado para o texto e a figura recortada limpa; fração sen θ=5/6 e alternativas lidas no recorte; \"(C)\" solto na alternativa E era da questão 20 (saiu); gabarito C conferido (V=15/4)",
     extra=[IMG+"P7354_Q019_figura.png"])
full(L,"P7354-Q020","Analise a tabela que apresenta os gastos mensais de determinada família com alguns produtos da cesta básica nos meses de dezembro de 2022 e dezembro de 2023.\n\n{{img:1}}\n\nO gráfico que melhor representa a variação percentual dos preços no período de dezembro de 2022 a dezembro de 2023 é:",
     ["{{imgx:%d}}"%i for i in range(1,6)],[2,3],"alternativas são 5 gráficos de barras (A a E), recortados um a um da página; o \"(D)\" solto no enunciado era rótulo do gráfico D (saiu); tabela conferida célula por célula. O extrator não leu o gabarito: o oficial (GABARITO.pdf) diz E, que bate com as variações calculadas (15,8%; 10,9%; 4,5%; 18,6%; 8,5%)",
     extra=[IMG+"P7354_Q020_%s.png"%k for k in "ABCDE"])
marca(L,"P7354-Q024","conferido no recorte: pirâmide etária (imagem) e \"(www.populationpyramid.net)\" é a fonte dela; alternativas conferidas; nada a mudar")
marca(L,"P7354-Q029","conferido no recorte: aquarela (imagem) e \"(https://catalogue.nla.gov.au)\" é a fonte dela; alternativas conferidas; nada a mudar")

# ================= P7359 (2025)
full(L,"P7359-Q012","A soma das soluções possíveis da equação \\(\\operatorname{sen}(x\\pi)=\\frac{1}{2}\\), com \\(0\\le x\\le 4\\), é igual a",
     [F(9,2),"6",F(7,6),"1","3"],[1,2,3],"fração do enunciado e alternativas (desenhadas no PDF) lidas no recorte; gabarito B conferido pela conta (soma = 6)")
full(L,"P7359-Q013","Num parque ecológico, há três pontos de interesse: um mirante, uma cachoeira e um lago, de coordenadas cartesianas (2, 0), (4, 4) e (0, 6), respectivamente.\n\nNo ponto médio do caminho entre o mirante e a cachoeira encontra-se um banheiro. Há trilhas em linha reta ligando todos esses quatro pontos entre si.\n\nA distância aproximada percorrida por alguém que inicia uma caminhada no lago, vai até o banheiro, visita a cachoeira, e depois termina seu trajeto indo até o mirante, utilizando-se \\(\\sqrt{5}\\cong 2{,}2\\), é de",
     None,[1],"a imagem 1 era só o trecho \"√5 ≅ 2,2\" do fim do enunciado (não há figura na questão); passado para o texto; gabarito D conferido (5+2,2+4,4=11,6)")
ed(L,"P7359-Q015",alts=["1",F(5,8),F(9,8),F(3,8),"0"],remove=[1,2,3,4],motivo="alternativas (frações desenhadas no PDF) lidas no recorte; gabarito C conferido (9−8k=0)")
marca(L,"P7359-Q024","conferido no recorte: figura (projeção) e \"((https://atlasescolar.ibge.gov.br.)\" é a fonte dela (parêntese duplo como no PDF); nada a mudar")
full(L,"P7359-Q035","Leia a tirinha do cartunista Bob Scott.\n\n{{img:1}}\n\n(www.gocomics.com)\n\nNo trecho do segundo quadrinho “Think of everything we <u>could</u> do if we weren’t posting all day”, o termo sublinhado pode ser substituído, sem alteração de sentido, por:",
     None,None,"o termo sublinhado \"could\" tinha virado fração e a palavra \"pode\" sumido; texto refeito conforme o recorte; \"(www.gocomics.com)\" é a fonte da tirinha")
full(L,"P7359-Q039","Na Medicina, espelhos esféricos são utilizados no auxílio de diagnósticos ou em procedimentos cirúrgicos. Considere um objeto, representado pelo ponto O, posicionado à frente de um espelho esférico côncavo E que obedece às leis de nitidez de Gauss e que possui um foco F e um centro de curvatura C, como mostra a figura.\n\n{{imgx:1}}\n\nA imagem do objeto O conjugada pelo espelho E é representada, na figura, pelo ponto",
     None,None,"a figura (quadriculado com espelho, pontos O, F, C, V, W, X, Y, Z) tinha virado uma tabela vazia; tabela tirada e figura recortada da página",extra=[IMG+"P7359_Q039_figura.png"])

# ================= P7361 (2025)
full(L,"P7361-Q012","Em certo parque que estava vazio entraram 7 cachorros de raça (R) às 6 h. Desse momento até as 7h, entraram mais 7 cachorros R a cada minuto. Nesse período, entraram 2 cachorros sem raça definida (SRD) às 6h, depois mais 5 cachorros SRD às 6h01, depois mais 8 cachorros SRD às 6h02 e assim sucessivamente, entrando no parque, a cada minuto, 3 cachorros SRD a mais do que entraram no minuto anterior. Considerando que, nesse período, os cachorros que entraram no parque não saíram, a razão entre o número de cachorros R e o número de cachorros SRD será igual a \\(\\frac{1}{5}\\) às",
     None,[1],"a fração 1/5 (imagem solta no começo) foi posta no lugar certo do enunciado; gabarito A conferido (14/(3t+4)=1/5 → t=22, 6h22)")
ed(L,"P7361-Q014",alts=[F(1,5),F(1,6),F(2,5),F(7,13),F(10,13)],remove=[1,2,3,4,5],motivo="alternativas (frações desenhadas no PDF) lidas no recorte; gabarito A conferido (30/150)")
ed(L,"P7361-Q017",alts=[F("2\\sqrt{3}",3)+" cm",F("4\\sqrt{3}",3)+" cm","\\(3\\sqrt{3}\\) cm","\\(\\sqrt{3}\\) cm",F("\\sqrt{3}",3)+" cm"],remove=[2,3,4,5,6],
   motivo="alternativas (raízes/frações desenhadas no PDF) lidas no recorte; figura do trapézio mantida e \"fora de escala\" é a legenda dela; gabarito D conferido (h=√3)")
marca(L,"P7361-Q024","conferido no recorte: gráfico de pizza (imagem) e \"(www.epe.gov.br)\" é a fonte dele; alternativas conferidas; nada a mudar")
subs(L,"P7361-Q027",[("empenhas-sem","empenhassem")],"hífen de quebra de linha (empenhassem), conferido no recorte; fonte conferida")
subs(L,"P7361-Q033",[("rela-xarem","relaxarem")],"hífen de quebra de linha (relaxarem), conferido no recorte")
subs(L,"P7361-Q038",[("com uma velocidade de","com uma velocidade \\(\\vec{v}\\) de")],"símbolo desenhado (vetor v) entre \"velocidade\" e \"de\" lido no recorte")

# ================= P7367 (2026)
full(L,"P7367-Q011","Um trem partiu da estação de certa cidade com 720 passageiros, entre crianças e adultos, sendo a razão entre o número de crianças e o número de adultos igual a \\(\\frac{4}{11}\\). Na primeira parada desse trem, embarcaram mais 30 crianças e 20 adultos e desembarcaram um mesmo número n de crianças e adultos, o que fez a razão indicada passar a ser igual a \\(\\frac{1}{3}\\).\n\nO número de passageiros que desembarcaram na primeira parada foi",
     None,[1],"frações 4/11 e 1/3 do enunciado lidas no recorte e postas no texto; hífens de quebra de linha tirados; gabarito A conferido (n=59, 2n=118)")
full(L,"P7367-Q019","Em um abrigo para cachorros, 150 são filhotes e 120 são adultos. Entre os cachorros filhotes, 76% estão com a vacinação em dia e, entre os cachorros adultos, 80% estão com a vacinação em dia.\n\nUm dos cachorros com a vacinação em dia será escolhido aleatoriamente. A probabilidade de esse cachorro ser filhote é",
     [F(25,27),F(21,40),F(20,27),F(18,35),F(19,35)],[1,2,3,4,5],"alternativas (frações desenhadas no PDF) lidas no recorte; hífens de quebra de linha tirados; gabarito E conferido (114/210=19/35)")
marca(L,"P7367-Q024","conferido no recorte: dois gráficos (bioma 1 e bioma 2) em uma imagem e \"(https://brasil.mapbiomas.org)\" é a fonte; alternativas conferidas; nada a mudar")

# ================= P7372 (2026)
TIR="Leia a tirinha da cartunista Clara Gomes para responder às questões de **01** a **03**.\n\n{{imgx:1}}\n\n(https://bichinhosdejardim.com)\n\n"
TM="tirinha (3 quadrinhos) e cabeçalho \"Leia a tirinha da cartunista Clara Gomes… questões de 01 a 03\" que o extrator não ligou a nenhuma questão (ficavam no alto da página 3), recortados da página; \"(https://bichinhosdejardim.com)\" é a fonte da tirinha"
prefixo("P7372-Q001",TIR,[IMG+"P7372_tirinha.png"],TM)
prefixo("P7372-Q002",TIR,[IMG+"P7372_tirinha.png"],TM)
full(L,"P7372-Q003",TIR+"Na primeira fala da joaninha, a expressão “um pouco” equivale, em sentido, a",
     ["gentilmente.","urgentemente.","raramente.","temporariamente.","inicialmente."],None,TM+"; a fonte da canção \"Pivete\" que estava colada no começo foi para o texto da canção",extra=[IMG+"P7372_tirinha.png"])
set_("P7372-Q003",fontes=[])
letra=("1 No sinal fechado  \nEle vende chiclete  \nCapricha na flanela  \nE se chama Pelé  \nPinta na janela  \nBatalha algum trocado  \nAponta um canivete  \nE até  \nDobra a Carioca, olerê  \n"
"10 Desce a Frei Caneca, olará  \nSe manda pra Tijuca  \nSobe o Borel  \nMeio se maloca  \nAgita numa boca  \nDescola uma mutuca  \nE um papel  \nSonha aquela mina, olerê  \nPrancha, parafina, olará  \nDorme gente fina  \n"
"20 Acorda pinel  \nZanza na sarjeta  \nFatura uma besteira  \nE tem as pernas tortas  \nE se chama Mané<sup>1</sup>  \nArromba uma porta  \nFaz ligação direta  \nEngata uma primeira  \nE até  \nDobra a Carioca, olerê  \n"
"30 Desce a Frei Caneca, olará  \nSe manda pra Tijuca  \nNa contramão  \nDança para-lama  \nJá era para-choque  \nAgora ele se chama  \nEmersão  \nSobe no passeio, olerê  \nPega no Recreio, olará  \nNão se liga em freio  \n"
"40 Nem direção  \nNo sinal fechado  \nEle transa chiclete  \nE se chama pivete  \nE pinta na janela  \nCapricha na flanela  \nDescola uma bereta<sup>2</sup>  \nBatalha na sarjeta  \nE tem as pernas tortas\n\n"
"(Chico Buarque de Hollanda. *Tantas palavras*, 2006.)\n\n<sup>1</sup> Mané: apelido para Mané Garrincha, importante jogador de futebol brasileiro das décadas de 1950, 60 e 70, assim como Pelé.  \n<sup>2</sup> bereta: pistola portátil da marca Beretta.")
set_("P7372-Q003",apos_alternativas=letra)
print(move_base(L,"P7372-Q003"))
mot("P7372-Q003","letra da canção \"Pivete\" refeita lendo o recorte (o extrator a embaralhou: as duas colunas misturadas), com a numeração das linhas (1, 10, 20, 30, 40), fonte e notas 1 e 2")
# Q006: fonte da crônica sai do começo; crônica vai para Q7-10
c=U._carrega(L); e=c["P7372-Q006"]; e.setdefault("statement_sub",[]).append([r"\{\{fonte:1\}\}\n\n",""]); e["fontes"]=[]; U._grava(L,c)
cro=pend("P7372-Q006")["apos_alternativas"]
cro=troca(cro,[("insi-nuou","insinuou"),("atrope-laram","atropelaram"),("em meu\n\napartamento","em meu apartamento"),("reti-\n\nficou","retificou")])+"\n\n(Carlos Drummond de Andrade. *70 historinhas*, 2016.)"
set_("P7372-Q006",apos_alternativas=cro)
print(move_base(L,"P7372-Q006"))
mot("P7372-Q006","a fonte da crônica (Drummond) que estava no começo da questão saiu (a Q6 é da canção); hífens de quebra de linha da crônica conferidos no recorte (insinuou, atropelaram, retificou)")
subs(L,"P7372-Q008",[("co-memorassem","comemorassem")],"hífen de quebra de linha (comemorassem), conferido no recorte")
# Q030/31/32: anúncio Nescafé
c=U._carrega(L); e=c.setdefault("P7372-Q030",{}); e.setdefault("statement_sub",[]).append([r"\n\n\{\{fonte:2\}\}",""])
e["fontes"]=["(Kauê Lopes dos Santos. *Africano: uma introdução ao continente*, 2022.)"]
e["alternativas"]={"E":"constituído pela adoção de políticas determinadas por organismos internacionais de preservação de recursos ambientais."}
e["motivo"]="a figura depois da alternativa E é o anúncio Nescafé das questões 31 e 32 (não é desta questão): saiu, junto com o cabeçalho \"Analise o anúncio…\" que estava grudado na alternativa E e com a fonte \"(www.adsoftheworld.com…)\", levados para Q31 e Q32"
U._grava(L,c)
AD="Analise o anúncio criado por estudantes de um curso de publicidade para responder às questões **31** e **32**.\n\n{{imgx:1}}\n\n(www.adsoftheworld.com, 2019. Adaptado.)\n\n"
prefixo("P7372-Q031",AD,[IMG+"P7372_anuncio.png"],"anúncio Nescafé (recortado da página) com cabeçalho e fonte, que estavam fora de qualquer questão")
full(L,"P7372-Q032",AD+"In the excerpt “We know that teens change their choices everyday. <u>So,</u> Nescafé has solved this problem”, the underlined word can be replaced, with no change in meaning, by:",
     None,[1],"anúncio Nescafé (recortado da página) com cabeçalho e fonte posto no começo; a fonte \"(Lucy Mangan…)\" que estava colada aqui é da resenha das Q33–35; resenha (que veio depois da alternativa E) levada para Q33–35",extra=[IMG+"P7372_anuncio.png"])
set_("P7372-Q032",fontes=[])
res=pend("P7372-Q032")["apos_alternativas"].replace("{{img:1}}","{{imgx:1}}")+"\n\n(Lucy Mangan. www.theguardian.com, 13.03.2025. Adaptado.)"
set_("P7372-Q032",apos_alternativas=res)
print(move_base(L,"P7372-Q032"))
for q in ("033","034","035"):
    set_("P7372-Q"+q,imagens_extra=[IMG+"P7372_resenha_foto.png"])

# ================= P7375
subs(L,"P7375-Q022",[("descon-gelando","descongelando")],"hífen de quebra de linha (descongelando), conferido no recorte; fonte conferida")
print("ok")

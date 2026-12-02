#!/usr/bin/env python3
# Grava ferramentas_nuvem/fabrica/correcoes/insper.json (Insper, parte 114). Rodar depois do 01_textos_base.py. Lido nos recortes das paginas.
import json,re
W=r"(?s)\A.*\Z"; C={"_junta_linhas_global":True,"_remove_banner_imgs":True}
IMG="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/insper_img/"
def ok(k,m,**kw): C[k]=dict(motivo=m,**kw)
def F(a,b): return "\\( \\dfrac{%s}{%s} \\)"%(a,b)
def alts(*t): return dict(zip("ABCDE",t))
TB="texto-base (e a frase 'Leia ... para responder às questões') conferido na página e posto no texto-base certo (01_textos_base.py)"
ok("P6505-Q003",TB); ok("P6505-Q008",TB); ok("P6505-Q010",TB); ok("P6508-Q010",TB)
LAC="lido no recorte: lacunas (linhas em branco) restituídas como ____________"
# ---- P6505
ok("P6505-Q019","lido no recorte (p.7): probabilidades 3/4 e 3/5; alternativas 9/20, 11/20, 9/50, 21/50, 27/50 (frações desenhadas)",
 statement_sub=[[W,"Letícia e Natália são as principais batedoras de pênaltis de certo time. As probabilidades de Letícia e Natália converterem em gol um pênalti cobrado são, respectivamente, "+F(3,4)+" e "+F(3,5)+".\n\nEssas duas jogadoras cobrarão, cada uma, dois pênaltis.\n\nA probabilidade de Letícia converter mais gols do que Natália é:"]],
 alternativas=alts(F(9,20),F(11,20),F(9,50),F(21,50),F(27,50)),remove_imagens=[1,2,3,4,5,6])
ok("P6505-Q022","lido no recorte (p.7): alternativas 4, 4√2, 4√3, 16/3, 8√2/3 cm (desenhadas); figura mantida",
 alternativas=alts("4 cm","\\( 4\\sqrt{2} \\) cm","\\( 4\\sqrt{3} \\) cm",F(16,3)+" cm",F("8\\sqrt{2}",3)+" cm"),remove_imagens=[2,3,4,5,6])
ok("P6505-Q028","lido no recorte (p.9): alternativas 64·(15–8√3), 48·(15–4√3), 48·(10–2√3), 32·(15–4√3), 32·(10–2√3) cm³; figura mantida",
 alternativas=alts(*["\\( %s \\cdot (%s - %s\\sqrt{3}) \\) cm<sup>3</sup>"%x for x in [(64,15,8),(48,15,4),(48,10,2),(32,15,4),(32,10,2)]]),remove_imagens=[2,3,4,5,6])
ok("P6505-Q030","lido no recorte (p.9): alternativas 4, 5, 16/3, 24/5, 35/9 cm; figura mantida",
 texto_sub=[["∠ B","∠B"],["∠ E","∠E"]],alternativas=alts("4 cm","5 cm",F(16,3)+" cm",F(24,5)+" cm",F(35,9)+" cm"),remove_imagens=[2,3,4,5,6])
N="{}^{13}_{7}\\mathrm{N}"
ok("P6505-Q054","lido no recorte (p.16): nitrogênio-13 e equação de decaimento transcritos; alternativas C-13/O-13 com 85, 680, 1 360 MBq",
 statement_sub=[[W,"Radiofármacos contendo o isótopo nitrogênio-13 ( \\( %s \\) ) são utilizados em exames de imagem do músculo cardíaco. O \\( %s \\) decai por emissão de pósitron (partícula beta positiva) e apresenta tempo de meia-vida de 10 minutos. A atividade radioativa do radiofármaco, medida na unidade megabecquerel (MBq), decai linearmente com o decaimento radioativo desse elemento. A equação simplificada de decaimento do \\( %s \\) está representada a seguir.\n\n\\( %s \\longrightarrow {}^{0}_{+1}\\beta + \\mathrm{X} \\)\n\nConsidere uma situação em que a atividade radioativa necessária, no momento da aplicação a um paciente em exame, seja de 340 MBq, e que esse radiofármaco tenha sido produzido 20 minutos antes de seu uso. O elemento X formado na equação de decaimento e a atividade radioativa no momento da produção do fármaco são, respectivamente:"%(N,N,N,N)]],
 alternativas=alts(*["\\( {}^{13}_{%d}\\mathrm{%s} \\) e %s MBq"%x for x in [(6,"C","85"),(6,"C","680"),(6,"C","1 360"),(8,"O","680"),(8,"O","1 360")]]),remove_imagens=[1,2,3,4,5,6,7,8])
ok("P6505-Q031","conferido: 'desestimu-laram' é hífen de fim de linha",texto_sub=[["desestimu-laram","desestimularam"]])
ok("P6505-Q036","conferido: 'beduí-nas' é hífen de fim de linha",texto_sub=[["beduí-nas","beduínas"]])
ok("P6505-Q038","conferido: 'fisionômi-cos' é hífen de fim de linha",texto_sub=[["fisionômi-cos","fisionômicos"]])
ok("P6505-Q039","conferido: 'Centro- -Oeste' é o hífen de Centro-Oeste repetido na quebra de linha",texto_sub=[["Centro- -Oeste","Centro-Oeste"]])
ok("P6505-Q048",LAC,statement_sub=[[re.escape("pertencem ao filo dos\n\n. Esses animais realizam ."),"pertencem ao filo dos ____________. Esses animais realizam ____________."]])
ok("P6505-Q051",LAC+"; 'polie-tilenotereftalato' é hífen de fim de linha",texto_sub=[["polie-tilenotereftalato","polietilenotereftalato"]],
 statement_sub=[[re.escape("produzir um sistema de\n\nadequada, permitindo separar os materiais por ."),"produzir um sistema de ____________ adequada, permitindo separar os materiais por ____________."]])
ok("P6505-Q057","conferido na página 17: '(https://f1saopaulo.com.br)' é a fonte impressa da figura (mantida)")
ok("P6505-Q059","conferido: 'vi-brarmos' é hífen de fim de linha",texto_sub=[["vi-brarmos","vibrarmos"]])
# ---- P6508
ok("P6508-Q018","lido no recorte (p.7): razão 3/7 (fração desenhada, estava solta no início)",
 statement_sub=[[r"\A\{\{img:1\}\}\n\n",""],["igual a às\\Z","igual a "+F(3,7)+" às"]],remove_imagens=[1])
ok("P6508-Q019","lido no recorte (p.7): sequência, a1 = 2·10⁻³, soma finita (q·ai − a1)/(q − 1); alternativas conferidas",
 statement_sub=[[W,"Seja \\( (a_1, a_2, a_3, \\ldots, a_i, \\ldots, a_n, \\ldots) \\) uma progressão geométrica (PG) infinita de razão q. Seja \\( a_1 = 2 \\cdot 10^{-3} \\) o primeiro termo de uma PG infinita em que q = 1,2. Seja \\( a_i \\) o menor termo dessa PG, tal que a soma finita \\( a_1 + a_2 + a_3 + \\cdots + a_i = \\dfrac{q \\cdot a_i - a_1}{q - 1} \\) é maior do que 5.\n\nNessas condições, \\( a_i \\) é tal que:"]],remove_imagens=[1])
ok("P6508-Q020","lido no recorte (p.7): R(t) = 1/2 + 1/2 · sen(π·t/2 − π/2)",
 statement_sub=[[re.escape("pela função\n\n{{img:1}}\n\n. Um dia de trabalho se iniciou\n\nàs 9h."),"pela função \\( R(t) = \\dfrac{1}{2} + \\dfrac{1}{2} \\cdot \\operatorname{sen}\\left(\\dfrac{\\pi \\cdot t}{2} - \\dfrac{\\pi}{2}\\right) \\). Um dia de trabalho se iniciou às 9h."]],remove_imagens=[1])
ok("P6508-Q022","lido no recorte (p.8): alternativas 55/7, 58/3, 61/7, 64/7, 68/7; figura mantida",
 alternativas=alts(F(55,7),F(58,3),F(61,7),F(64,7),F(68,7)),remove_imagens=[2,3,4,5,6])
ok("P6508-Q025","lido no recorte (p.9): f(x) = (15 − 2x − x²)/2 e g(x) = (x² − 2x − 3)/2; figura mantida",
 statement_sub=[[W,"Considere as funções reais \\( f(x) = \\dfrac{15 - 2x - x^2}{2} \\) e \\( g(x) = \\dfrac{x^2 - 2x - 3}{2} \\). No plano cartesiano, um quadrilátero tem vértices nas intersecções das parábolas que representam f e g e nos vértices dessas parábolas.\n\n{{img:2}}\n\nA área desse quadrilátero é"]],remove_imagens=[1])
ok("P6508-Q027","lido no recorte (p.9): alternativas 1/6, 5/12, 1/14, 3/16, 1/84",alternativas=alts(F(1,6),F(5,12),F(1,14),F(3,16),F(1,84)),remove_imagens=[1,2,3,4,5])
ok("P6508-Q029","lido no recorte (p.10): alternativas √2/2, 2/3, √3/2, 1/2, 3/4; figura mantida",
 alternativas=alts(F("\\sqrt{2}",2),F(2,3),F("\\sqrt{3}",2),F(1,2),F(3,4)),remove_imagens=[2,3,4,5,6])
ok("P6508-Q030","lido no recorte (p.10): trechos de código inline transcritos; bloco de código mantido como imagem",
 statement_sub=[[W,"Em um programa escrito em linguagem natural, o operador &= é usado para concatenar o valor de uma variável ao fim de outra. O comando `parte3 &= palavra` concatena o valor armazenado na variável *palavra* ao fim do valor armazenado na variável *parte3*. Por exemplo, se *parte3* = \"PA–\" e *palavra* = \"TO\", após a execução de `parte3 &= palavra` a variável *parte3* passará a conter \"PA–TO\".\n\nO comando `letra = mid(palavra, pos)` atribui à variável *letra* o caractere que está na posição *pos* do valor armazenado em *palavra*. Por exemplo, se *palavra* = \"PA–TO\" e *pos* = 4, após a execução do comando `letra = mid(palavra, pos)` a variável *letra* passará a conter \"T\", pois “T” é o caractere que está na posição 4 de \"PA–TO\". Observe, nesse exemplo, que \"PA–TO\" contém 5 caracteres. O comando `aux = mid(parte1, pos)` funciona de maneira idêntica, atribuindo à variável *aux* o caractere que está na posição *pos* do valor armazenado em *parte1*.\n\nAvalie o seguinte código escrito em linguagem natural.\n\n{{img:4}}\n\nApós a execução desse código, as variáveis *parte1* e *parte2* conterão, respectivamente,"]],remove_imagens=[1,2,3])
ok("P6508-Q033","conferido: 'cristiani-zando' é hífen de fim de linha",texto_sub=[["cristiani-zando","cristianizando"]])
ok("P6508-Q039","conferido: '(https://sgbeduca.sgb.gov.br)' é a fonte impressa da figura (mantida)")
ok("P6508-Q044","conferido: 'supervisio-nados' é hífen de fim de linha",texto_sub=[["supervisio-nados","supervisionados"]])
ok("P6508-Q045","conferido: '(www.acaricatura.com.br)' é a fonte impressa da charge (mantida)")
ok("P6508-Q050","lido no recorte (p.15): alternativas 1/2, 1/4, 1/6, 1/8, 3/4",alternativas=alts(F(1,2),F(1,4),F(1,6),F(1,8),F(3,4)),remove_imagens=[1,2,3,4,5])
ok("P6508-Q053",LAC,statement_sub=[[re.escape("em meio ácido,\n\na energia de ativação da quebra da sacarose, o que torna a reação mais\n\n,\n\nda energia liberada na reação."),"em meio ácido, ____________ a energia de ativação da quebra da sacarose, o que torna a reação mais ____________, ____________ da energia liberada na reação."]])
ok("P6508-Q054","conferido: 'ácido- -base' é o hífen de ácido-base repetido na quebra de linha",texto_sub=[["ácido- -base","ácido-base"]])
ok("P6508-Q057","conferido: '(https://ge.globo.com)' é a fonte impressa da figura (mantida)")
ok("P6508-Q058","conferido: '*fora de escala*' é a legenda impressa da figura (mantida)")
ok("P6508-Q060","lido no recorte (p.18): alternativas i₁/8, i₁/4, i₁/2, i₁, 2i₁; circuitos mantidos como imagem",
 alternativas=alts(F("i_1",8),F("i_1",4),F("i_1",2),"i<sub>1</sub>","2i<sub>1</sub>"),remove_imagens=[2,3,4,5])
# ---- P6511
ok("P6511-Q018","lido no recorte (p.6): alternativas 1/8, 1/4, 1/3, 3/7, 3/4",alternativas=alts(F(1,8),F(1,4),F(1,3),F(3,7),F(3,4)),remove_imagens=[1,2,3,4,5])
for q_ in ("Q021","Q028","Q056"): ok("P6511-"+q_,"conferido: '*fora de escala*' é a legenda impressa da figura (mantida)")
ok("P6511-Q023","lido no recorte (p.7): retas y = (x+6)/6 e y = (30−5x)/6; figura mantida",
 statement_sub=[[W,"No plano cartesiano, as retas de equação \\( y = \\dfrac{x+6}{6} \\) e \\( y = \\dfrac{30-5x}{6} \\) se intersectam determinando, juntamente com os eixos coordenados, um quadrilátero Q.\n\n{{img:2}}\n\nA área desse quadrilátero é"]],remove_imagens=[1])
ok("P6511-Q026","lido no recorte (p.8): lado de medida 3√5 cm; figura mantida",
 statement_sub=[[W,"No plano, o triângulo T, que tem 12 cm<sup>2</sup> de área, e o trapézio Q têm o lado de medida \\( 3\\sqrt{5} \\) cm em comum e têm um de seus lados sobre a reta r, conforme mostra a figura.\n\n{{img:2}}\n\nSabendo que tg α = 1,2, a área do trapézio Q é"]],remove_imagens=[1])
for q_,u in (("Q038","(www.geologyin.com)"),("Q040","(www.ecodebate.com.br)"),("Q045","(www.acaricatura.com.br)")): ok("P6511-"+q_,"conferido: '%s' é a fonte impressa da figura (mantida)"%u)
ok("P6511-Q046","conferido: 'semifosso-riais' é hífen de fim de linha",texto_sub=[["semifosso-riais","semifossoriais"]])
ok("P6511-Q049",LAC,statement_sub=[[r"determinada por um alelo\n\n\. Isso é reconhecido devido ao fato de que\s*\n\.","determinada por um alelo ____________. Isso é reconhecido devido ao fato de que ____________."]])
ok("P6511-Q055","conferido no recorte (p.17): alternativas são fórmulas estruturais desenhadas, mantidas como imagem (A–E completas)")
# ---- P6514
ok("P6514-Q005","conferido: 'afer-rolhado' é hífen de fim de linha",texto_sub=[["afer-rolhado","aferrolhado"]])
ok("P6514-Q007","conferido: 'explica- -se' é o hífen de explica-se repetido na quebra de linha",texto_sub=[["explica- -se","explica-se"]])
ok("P6514-Q022","lido no recorte (p.7): retas r e s com setas nos dois lados (↔); alternativas y = (x+k)/9",
 texto_sub=[[r"overrightarrow",r"overleftrightarrow"]],alternativas=alts(*["\\( y = \\dfrac{x+%d}{9} \\)"%k for k in (1,9,3,6,7)]))
ok("P6514-Q024","lido no recorte (p.7): AB ⊥ EF com setas nos dois lados (retas); tg β = 8/9",
 statement_sub=[[W,"Sobre a reta que contém a diagonal AC de um retângulo ABCD está o ponto F, e sobre a reta que contém o lado AB desse retângulo está o ponto E, de maneira que \\( \\overleftrightarrow{AB} \\perp \\overleftrightarrow{EF} \\), conforme mostra a figura.\n\n{{img:1}}\n\nSabendo que tg β = "+F(8,9)+", a área do triângulo BCF é"]])
ok("P6514-Q028","lido no recorte (p.8): trechos de código inline transcritos (v += i, v -= i); bloco de código mantido como imagem",
 statement_sub=[[W,"Em uma linguagem de programação natural, a função NumTriang(n) recebe um inteiro positivo n e retorna a soma de todos os inteiros positivos menores ou iguais a n. Por exemplo, NumTriang(4) = 4 + 3 + 2 + 1 = 10. Nessa linguagem, para aumentar o valor já armazenado em uma variável v de um valor i, usa-se o código `v += i`, em que v e i são quaisquer variáveis que já contenham algum valor. Por exemplo, se v = 2 e i = 5, após a execução do código `v += i`, o valor armazenado na variável v passará a ser 7, pois é o resultado da soma 2 + 5. De maneira análoga, para diminuir o valor já armazenado em uma variável v de um valor i, usa-se o código `v -= i`. Considere o seguinte código escrito nessa linguagem:\n\n{{img:4}}\n\nO valor da subtração z – x impresso por esse programa foi"]],remove_imagens=[1,2,3])
ok("P6514-Q030","lido no recorte (p.9): f: ℝ → ℝ",
 statement_sub=[[W,"A forma canônica de uma função quadrática f pode ser expressa por: f(x) = a⋅(x – h)<sup>2</sup> + k, em que a é o coeficiente do termo de segundo grau e V = (h, k) é o vértice da parábola que representa f.\n\nSeja \\( f: \\mathbb{R} \\to \\mathbb{R} \\) uma função quadrática. O vértice da parábola que representa a função f coincide com a intersecção das retas r: y = x + 2 e s: y = –2x + 5. Sabendo que f(6) = –7, o valor de f(0) é"]],remove_imagens=[1])
ok("P6514-Q034","conferido: 'apresen-* *tar' é hífen de fim de linha dentro da citação em itálico",texto_sub=[[r"apresen-\* \*tar","apresentar"],[r"\* \*"," "]])
ok("P6514-Q035","conferido: '(www.acaricatura.com.br)' é a fonte impressa da charge (mantida)")
ok("P6514-Q046","tirinha que o extrator não pegou (alto da página 14) recortada do PDF; enunciado e fonte lidos no recorte",
 imagens_extra=[IMG+"P6514_Q046_tirinha.png"],
 statement_sub=[[W,"Leia a tirinha “Frank & Ernest”, do cartunista Bob Thaves.\n\n{{imgx:1}}\n\n{{fonte:1}}\n\nO bipedalismo é uma característica adaptativa importante para muitos animais. Todos os integrantes são bípedes no grupo"]])
ok("P6514-Q060","conferido no recorte (p.17): a proposta de REDAÇÃO que vem depois da questão não faz parte dela (fica fora); tabela e fonte mantidas",
 statement_sub=[[W,"A tabela mostra a estimativa do consumo mensal de energia elétrica por alguns equipamentos.\n\n{{img:1}}\n\n{{fonte:1}}\n\nA potência da geladeira é menor que a potência do microcomputador, mas o consumo de energia da geladeira é maior, o que não acontece com os demais equipamentos. Isso ocorre porque"]],fontes=["(www.cooperalianca.com.br. Adaptado.)"])
json.dump(C,open("/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/insper.json","w"),ensure_ascii=False,indent=1)
print(len(C))

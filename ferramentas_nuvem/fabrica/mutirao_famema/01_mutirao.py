# Famema: correcoes do mutirao (formulas lidas nos recortes das paginas; conferidas com o gabarito oficial resolvendo a questao).
# Grava em ferramentas_nuvem/fabrica/correcoes/famema.json (junta ao que ja existe). Idempotente.
import json,os
F="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/famema.json"
C=json.load(open(F)) if os.path.exists(F) else {}
ALL=r"(?s)\A.*\Z"
def M(o,motivo,stmt=None,alts=None,rem=None,**k):
    d={"motivo":motivo}
    if stmt is not None: d["statement_sub"]=[[ALL,stmt]]
    if alts: d["alternativas"]=alts
    if rem: d["remove_imagens"]=rem
    d.update(k); C[o]=d
F_="fração/fórmula desenhada, lida no recorte da página"
# ---- 2022 (P7771)
M("P7771-Q012",F_+"; o recorte corta o fim da linha ('x −' e '4' na linha de baixo): o texto do PDF confirma 'por x − 4'; D confere com o gabarito (resto −x+2)",
  r"Os restos das divisões de um polinômio \(D(x)\) por \(x+2\) e por \(x-4\) são, respectivamente, 4 e −2."+"\n\n"+r"O resto da divisão de \(D(x)\) por \(x^2-2x-8\) é",
  {"A":"2.","B":r"\(x+2\).","C":r"\(x-2\).","D":r"\(-x+2\).","E":r"\(-x-2\)."},[1])
M("P7771-Q013",F_+": sistema linear e itens A–E; conferido resolvendo o sistema (gabarito D)",
  r"Considere o sistema linear \(\begin{cases}x+2y-z=4\\-x+y+2z=3\\x-y+az=b\end{cases}\), onde \(a\) e \(b\) são constantes reais."+"\n\nSobre esse sistema, assinale a afirmativa correta.",
  {"A":r"Se \(a=-3\) e \(b=-2\), então o sistema é impossível.","B":r"Se \(a=-2\) e \(b=-2\), então o sistema é possível indeterminado.","C":r"Se \(a=-2\) e \(b=-3\), então o sistema é impossível.","D":r"Se \(a=-3\) e \(b=-3\), então o sistema é possível determinado.","E":r"Se \(a\neq-3\) e \(b=-2\), então o sistema é possível determinado."},[1,2,3,4])
M("P7771-Q014",F_+"; resolvida (corda = 8, gabarito A)",
  r"A reta de equação \(x+2y+1=0\) determina na circunferência \((x-4)^2+y^2=21\) uma corda de comprimento igual a",
  {"A":"8.","B":"7.","C":r"\(6\sqrt{3}\).","D":r"\(6\sqrt{2}\).","E":r"\(4\sqrt{5}\)."},[1,2])
M("P7771-Q017",F_+"; resolvida (0,944, gabarito E)",
  r"Sendo \(x\) um número real sabe-se que \(\sin x+\cos x=0{,}8\)."+"\n\n"+r"O valor de \(\sin^3 x+\cos^3 x\) é:"+"\n\n"+r"[Obs: \(\sin x\) é o seno do número \(x\) e \(\cos x\) é o cosseno do número \(x\).]",
  {"A":"0,848.","B":"0,866.","C":"0,896.","D":"0,912.","E":"0,944."},[1])
M("P7771-Q019",F_+" (√2 = 1,41); resolvida (≈127 g, gabarito B)",
  "Uma pirâmide quadrangular regular, de vidro maciço, tem todas as arestas de 6 cm de comprimento. Sabe-se que a densidade do vidro é de 2,5 g/cm<sup>3</sup>. Considere \\(\\sqrt{2}=1{,}41\\).\n\nA massa, em gramas, dessa pirâmide de vidro é, aproximadamente,",rem=[1])
M("P7771-Q020",F_+": raízes das alternativas; texto depois da E é o título da área seguinte (Geografia); resolvida (√50, gabarito C)",
  alts={"A":r"\(\sqrt{42}\).","B":r"\(\sqrt{46}\).","C":r"\(\sqrt{50}\).","D":r"\(\sqrt{54}\).","E":r"\(\sqrt{58}\)."},apos_alternativas="")
M("P7771-Q038",F_+": alternativas A–E; a imagem 4 é um resto de legenda; resolvida (média geométrica, gabarito E)",
  alts={"A":r"\(\dfrac{m_1+m_2}{2}\).","B":r"\(\sqrt{m_1+m_2}\).","C":r"\(\sqrt{m_1^2+m_2^2}\).","D":r"\(\sqrt{\dfrac{m_1^2+m_2^2}{2}}\).","E":r"\(\sqrt{m_1\cdot m_2}\)."},rem=[4,5,6,7])
# ---- 2021 (P7769)
M("P7769-Q019",F_+"; resolvida (3/4, gabarito B)",alts={"A":r"\(\dfrac{1}{2}\)","B":r"\(\dfrac{3}{4}\)","C":r"\(\dfrac{3}{5}\)","D":r"\(\dfrac{5}{8}\)","E":r"\(\dfrac{2}{3}\)"},rem=[2,3,4,5,6])
M("P7769-Q020",F_+": frase fora de ordem refeita conforme o recorte",
  "A figura indica, em azul, um reservatório em forma de prisma construído a partir de um paralelepípedo reto-retangular, também indicado na figura.\n\n{{img:1}}\n\n*fora de escala*\n\nRelembrando que seno, cosseno e tangente de 30° são iguais a \\(\\dfrac{1}{2}\\), \\(\\dfrac{\\sqrt{3}}{2}\\) e \\(\\dfrac{\\sqrt{3}}{3}\\), respectivamente, o volume do reservatório, em m<sup>3</sup>, é igual a",
  {"A":r"\(180+60\sqrt{3}\)","B":"60","C":r"\(60+90\sqrt{3}\)","D":r"\(30+90\sqrt{3}\)","E":r"\(90+90\sqrt{3}\)"},[2,3,4,5,6,7])
# ---- 2023 (P7774)
M("P7774-Q011",F_+"; resolvida (2/3, gabarito D)",
  r"A figura indica a posição dos pontos A e B sobre a reta dos números reais e a mediatriz de \(\overline{AB}\), que intersecta a reta real no ponto M. Assim, temos que \(\dfrac{8}{15}\) e \(\dfrac{4}{5}\) são coordenadas, na reta real, dos pontos A e B, respectivamente."+"\n\n{{img:2}}\n\nNessas condições, a coordenada do ponto M, na reta real, é",
  {"A":r"\(\dfrac{3}{5}\)","B":r"\(\dfrac{4}{5}\)","C":r"\(\dfrac{4}{3}\)","D":r"\(\dfrac{2}{3}\)","E":r"\(\dfrac{5}{3}\)"},[1,3,4,5,6,7])
M("P7774-Q016",F_+"; (E) conferida na página inteira (2/3); resolvida (f(4)=8/3, gabarito C)",
  r"Sejam as funções \(y=f(x)\) e \(y=g(x)\), com \(f:[0,6]\longrightarrow\mathbb{R}\) e \(g:[6,10]\longrightarrow\mathbb{R}\), cujos gráficos, representados no plano cartesiano, são segmentos de reta, como indica a figura."+"\n\n{{img:1}}\n\n"+r"Seja \(f\circ g:[6,10]\longrightarrow\mathbb{R}\) a função composta de \(y=f(x)\) e \(y=g(x)\), em que \((f\circ g)(x)=f(g(x))\). Assim, \(f(g(x))\) é igual a",
  {"A":"3","B":"6","C":r"\(\dfrac{8}{3}\)","D":r"\(\dfrac{5}{3}\)","E":r"\(\dfrac{2}{3}\)"},[2])
M("P7774-Q017",F_+"; resolvida (x = 8, gabarito A)",
  r"Se quadruplicarmos \(2^x\) e dividirmos o resultado por \(4^x\), o resultado será igual a \(\dfrac{1}{64}\). Nessas condições, o valor de \(x\) é",rem=[1])
M("P7774-Q019",F_+"; ordem do texto refeita conforme o recorte; resolvida (BI = 3 cm, gabarito D)",
  "Na figura a seguir, AE = 8,5 cm, EF = 12 cm e AF = 10 cm. Sabe-se ainda que AB = BC = CD = DE e que \\(\\overline{BI}\\), \\(\\overline{CH}\\), \\(\\overline{DG}\\) e \\(\\overline{EF}\\) são segmentos paralelos.\n\n{{img:2}}\n\nNas condições descritas, a medida de \\(\\overline{BI}\\) é",rem=[1])
# ---- 2024 (P7780)
M("P7780-Q011",F_+"; resolvida (handebol, 7,5%, gabarito E)",
  "Um professor de educação física fez uma pesquisa com seus 160 alunos para saber qual o esporte preferido nas aulas. Cada aluno escolheu apenas um esporte dentre quatro opções: futebol, vôlei, basquete e handebol. Ao final da pesquisa:\n\n• 55% dos alunos escolheram futebol;\n\n• o número de alunos que escolheram vôlei foi o dobro do número de alunos que escolheram basquete;\n\n• o número de alunos que escolheram handebol foi \\(\\dfrac{3}{5}\\) do número de alunos que escolheram basquete.\n\nNa situação descrita, o esporte menos votado, com sua respectiva porcentagem de votação, foi:",rem=[1])
M("P7780-Q013",F_+"; (E) 5/3 conferida na página inteira (no recorte estava cortada); segmentos AE e BD com traço",
  "O perímetro de um retângulo é de 18 cm. Esse perímetro foi dividido em 18 segmentos de 1 cm e, em seguida, foram traçados \\(\\overline{AE}\\) e \\(\\overline{BD}\\) para a construção do triângulo ABC, como mostra a figura.\n\n{{img:2}}\n\nA área do triângulo ABC, em cm<sup>2</sup>, é igual a",
  {"A":r"\(\dfrac{81}{50}\)","B":r"\(\dfrac{27}{16}\)","C":r"\(\dfrac{33}{20}\)","D":r"\(\dfrac{9}{5}\)","E":r"\(\dfrac{5}{3}\)"},[1,3,4,5,6])
M("P7780-Q020",F_+": segmento TS com traço",
  "A figura indica o projeto da linha de um conduíte (linha azul) que será instalado em um galpão cúbico de aresta 8 m. O caminho da linha inicia em P, que é um dos vértices superiores do galpão, e termina em Q, que fica no centro de uma das faces laterais do galpão. Ainda em relação ao projeto, \\(\\overline{TS}\\) localiza-se na diagonal do chão do galpão, N e M são pontos médios das arestas do galpão a que pertencem, e R é centro de uma face lateral do galpão.\n\n{{img:2}}\n\nA extensão total da linha de conduíte que será instalada nesse galpão, em metros, é um número entre",rem=[1])
M("P7780-Q040",F_+"; alternativas A–E são frações (a E foi lida junto com o título da redação); o texto depois da E é a REDAÇÃO (outra parte da prova); resolvida (3 resistores: 4/3 Pot, gabarito C)",
  "Um aquecedor elétrico é construído com 4 resistores ôhmicos de mesmo valor de resistência elétrica cada um. Os fios de ligação e o gerador são ideais. A potência elétrica total original tem valor P<sub>ot</sub> e o circuito elétrico é o indicado na figura.\n\n{{img:1}}\n\nUm pedaço de fio, ideal, é soldado ao circuito, nos pontos indicados pelos números 2 e 3. Promovida essa alteração, a nova potência elétrica total dissipada pelo aquecedor passa a ser",
  {"A":r"\(\dfrac{2}{3}\times P_{ot}\)","B":r"\(\dfrac{1}{3}\times P_{ot}\)","C":r"\(\dfrac{4}{3}\times P_{ot}\)","D":r"\(\dfrac{1}{2}\times P_{ot}\)","E":r"\(\dfrac{3}{2}\times P_{ot}\)"},[2,3,4,5,6],apos_alternativas="",fontes=[])
# ---- 2025 (P7786)
M("P7786-Q011",F_+": tabela de frações lida no recorte; resolvida (5+1+1=7, gabarito D)",
  "A tabela apresenta três frações e as doze primeiras casas decimais correspondentes às representações decimais dessas frações:\n\n| \\(\\dfrac{25}{99}\\) | 0,252525252525… |\n|---|---|\n| \\(\\dfrac{6}{7}\\) | 0,857142857142… |\n| \\(\\dfrac{41}{333}\\) | 0,123123123123… |\n\nPara as três frações apresentadas, a primeira casa decimal é, respectivamente, 2, 8 e 1; a segunda casa decimal é, respectivamente, 5, 5 e 2; e considere que a centésima casa decimal seja representada, respectivamente, pelas letras x, y e z. O valor de x + y + z é igual a",rem=[1])
M("P7786-Q015",F_+"; a pergunta 'a área do triângulo hachurado na figura é' foi lida no recorte (o extrator guardou só 'figura é'); tg α = 1/3",
  "No plano, um lado de um retângulo está sobre a reta r. Um ponto P, sobre a reta r, é tal que o segmento de reta que liga P a um dos vértices do retângulo forma, com um de seus lados, um ângulo α, conforme mostra a figura.\n\n{{img:1}}\n\nSabendo que \\(\\operatorname{tg}\\alpha=\\dfrac{1}{3}\\), a área do triângulo hachurado na figura é")
M("P7786-Q017",F_+"; resolvida (4/20 = 1/5, gabarito B)",alts={"A":r"\(\dfrac{1}{4}\)","B":r"\(\dfrac{1}{5}\)","C":r"\(\dfrac{1}{3}\)","D":r"\(\dfrac{1}{6}\)","E":r"\(\dfrac{1}{2}\)"},rem=[1,2,3,4,5])
# ---- 2026 (P7791)
M("P7791-Q014",F_+": razões 1/3 e 2/5; resolvida (Marta = 8, gabarito A)",
  "Marta e Érica jogam em times de futebol diferentes e são as capitãs de seus respectivos times. No campeonato passado, o total de gols marcados pelas jogadoras dos times dessas duas capitãs, incluindo os gols marcados pelas próprias capitãs, foi igual a 81. Considerando o time de Marta, a razão entre o número de gols que ela fez e o número de gols marcados pelas demais jogadoras de seu time foi igual a \\(\\dfrac{1}{3}\\). Considerando o time de Érica, a razão entre o número de gols que ela fez e o número de gols marcados pelas demais jogadoras de seu time foi igual a \\(\\dfrac{2}{5}\\). Sabendo que Marta e Érica, juntas, marcaram um total de 22 gols no campeonato passado, o total de gols marcados por Marta foi")
M("P7791-Q015",F_+"; resolvida (30/45 = 2/3, gabarito B)",alts={"A":r"\(\dfrac{2}{5}\)","B":r"\(\dfrac{2}{3}\)","C":r"\(\dfrac{1}{5}\)","D":r"\(\dfrac{1}{3}\)","E":r"\(\dfrac{2}{9}\)"},rem=[1,2,3,4,5])
# ---- figuras e rotulos conferidos no recorte
for o,t in {"P7769-Q013":"arquibancada com as medidas e 'fora de escala' impressos assim; figura inteira","P7769-Q035":"cartaz com a fonte (www.wehatetowaste.com) impressa abaixo; figura inteira",
  "P7780-Q021":"foto das bandeiras e a fonte abaixo; figura inteira","P7780-Q035":"tirinha de três quadros e a fonte (www.gocomics.com); figura inteira",
  "P7786-Q030":"cartaz do Plano Marshall com a legenda e a fonte; figura inteira","P7791-Q025":"climograma completo, com a fonte abaixo; figura inteira",
  "P7794-Q037":"figura das duas situações com 'fora de escala' impresso assim; figura inteira"}.items():
    if o not in C: C[o]={"motivo":"figura conferida no recorte da página: "+t}
# ---- texto depois da alternativa E = titulo da area seguinte / texto-base de outra questao / redacao
M("P7771-Q010","o texto depois da E é só o título da área seguinte (Matemática)",apos_alternativas="")
M("P7771-Q035","o texto depois da E é só o título da área seguinte (Física)",apos_alternativas="")
M("P7786-Q033","o texto depois da E é o texto-base das questões 34 e 35 (a canção), não desta",apos_alternativas="")
M("P7780-Q002","o texto depois da E é o poema das questões 03–05 (texto-base delas): sai do fim desta questão",apos_alternativas="",alt_sub={"E":[r"\s*Leia o poema do poeta romântico Fagundes Varela.*",""]})
M("P7771-Q030","o texto depois da E é o título 'Língua Inglesa' e o texto-base das questões em inglês (outras questões): sai do fim desta",apos_alternativas="",alt_sub={"E":[r"\s*\*\*Língua Inglesa\*\*",""]})
# ---- hifens
M("P7786-Q025","hífen conferido no recorte: 'hemisférica' e 'sul-americano' (a quebra de linha estava no PDF)",texto_sub=[["he-misférica","hemisférica"],["sul- -americano","sul-americano"]])
M("P7791-Q029","hífen conferido no recorte: 'recrutada' (quebra de linha)",texto_sub=[["recruta-da","recrutada"]])
# ---- questao 40 de cada prova: depois da E vem a REDACAO
for o in ("P7769-Q040","P7774-Q040","P7786-Q040","P7791-Q040","P7794-Q040"):
    M(o,"o texto depois da alternativa E é a REDAÇÃO (cabeçalho, textos-motivadores e fontes dela), outra parte da prova: sai do fim da questão e das fontes coladas no enunciado",
      apos_alternativas="",fontes=[],alt_sub={"E":[r"\s*\*\*(?i:reda[çc][ãa]o)\*\*",""]},texto_sub=[[r"\n\n\{\{fonte:\d+\}\}",""]])
# ---- gabarito N = anulada (oficial)
C.setdefault("_gab_oficial",{}).update({"P7780-Q015":"anulada","P7780-Q016":"anulada"})
json.dump(C,open(F,"w"),ensure_ascii=False,indent=1); print(len(C),"entradas")
# 2024 Q15 e Q16: "N" no gabarito oficial = anulada. O extrator leu anulada, mas deixou o alerta "sem gabarito": tira o alerta.
_f="/home/user/extracaoquestoes/_banco/questoes/Famema/2024/P7780/questoes.json"
if os.path.exists(_f):
    _q=json.load(open(_f))
    for _x in _q:
        if _x["numero"] in (15,16) and _x.get("anulada"): _x["alertas"]=[a for a in _x["alertas"] if a!="sem gabarito"]
    json.dump(_q,open(_f,"w"),ensure_ascii=False,indent=1)

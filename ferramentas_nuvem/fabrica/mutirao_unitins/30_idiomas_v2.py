#!/usr/bin/env python3
# UNITINS (lote unitins_a): pendentes de idioma (46-50) depois das fatias novas (04_idiomas_v2.py). Hifens, faixas, alternativas e figuras conferidas
# lendo as paginas do PDF (_leitor.py) e os recortes. Soma-se a 20..25 (nao apaga nada). Idempotente (reescreve as mesmas chaves).
import sys,os,json
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
import mutirao_util as U
R=U.R; L="unitins_a"; ALL="(?s)\\A.*\\Z"
def cfg(o,**k):
    c=U._carrega(L); e=c.get(o,{}); m=k.pop("motivo",None)
    if m: e["motivo"]=m
    e.update(k); c[o]=e; U._grava(L,c)
def pend(o): return json.load(open(f"{R}/_banco/pendentes/unitins/{o}.json"))
def subs(o,pares,motivo):   # le o pendente ATUAL (pasta unitins); como o motivo e regravado, repetir o script nao duplica
    c=U._carrega(L); e=c.get(o,{}); e.pop("statement_sub",None); e.pop("alt_sub",None); c[o]=e; U._grava(L,c)
    U.subs("unitins",o,pares,motivo); c=U._carrega(L); c[o]["motivo"]=motivo; U._grava(L,c)
IMG=lambda p:f"{R}/_banco/questoes/UNITINS/{p[0]}/{p[1]}/img/"
# ---- Ingles / Espanhol: so hifens e faixas
subs("P9659-Q047-ING",[("Un-**\n\n**tied Kingdom","Untied Kingdom"),("English-men","Englishmen")],"hífens de quebra de linha: título 'Un-/tied Kingdom' → 'Untied Kingdom' (o título do jornal é From United Kingdom to Untied Kingdom); 'English-men' → 'Englishmen'")
cfg("P9659-Q047-ING",remove_imagens=[1,2])
subs("P9659-Q050-ESP",[("organí-zate","organízate")],"hífen de quebra de linha: organí-zate → organízate (imperativo de organizar)")
subs("P9665-Q046-ING",[("Lo- ckdown","Lockdown"),("in-tensive","intensive"),("enfor-cing","enforcing")],"hífens de quebra de linha: Lockdown, intensive, enforcing")
cfg("P9665-Q046-ING",remove_imagens=[1])
subs("P9665-Q048-ESP",[("luga-reños","lugareños")],"hífen de quebra de linha: lugareños")
cfg("P9665-Q048-ESP",remove_imagens=[1,2])
# ---- P9661 Q47 (cartum e fonte dele eram da Q48) e Q48 (cartum + alternativas) ; poema base de 49 e 50
d=pend("P9661-Q047-ING"); st=d["statement"]; corte=st.index("{{img:2}}"); assert "momen-tary" in st and "gemsto-ne" in st
novo=st[:corte].replace("momen-tary","momentary").replace("gemsto-ne","gemstone")+"‘*Its*’ no trecho “Its name serves to both rebrand sad music for loners as a group activity and to douse any thirty-somethings’ lingering delusions” [...] (terceiro parágrafo), refere-se:"
cfg("P9661-Q047-ING",statement_sub=[[ALL,novo]],remove_imagens=[2,3,4],apos_alternativas="",fontes=["Source: Adapted from https://www.nytimes.com/2022/02/26/briefing/nos-talgia-oscars-mardi-gras.html"],
    motivo="hífens (momentary, gemstone); a faixa 'QUESTÃO' e o cartum com a fonte dele (Analise o cartum e responda a questão 48) eram da Q48 e saíram; frase final conferida na página")
d48=pend("P9661-Q048-ING")
cfg("P9661-Q048-ING",statement_sub=[[ALL,"Analise o cartum e responda a questão 48\n\n{{imgx:1}}\n\n{{fonte:1}}\n\nEm inglês, o *possessive pronouns* e o *possessive adjectives* podem causar confusão. Porém, para uma comunicação adequada, é essencial utilizá-los corretamente. Com isso em mente, indique a alternativa em que o *possessive pronouns* está sendo usado corretamente:"]],
    alternativas_lista=[["A","Your name is Suzy."],["B","Our house is very big."],["C","She isn’t my sister."],["D","This house is ours."],["E","Hers bag is in the car."]],
    remove_imagens=[1,2],imagens_extra=[IMG((2022,"P9661"))+"Q047ING_img1.png"],apos_alternativas="",
    fontes=["Source:https://www.cartoonstock.com/search?type=images&cartoonist=martybucella%2CMarty+Bucella&page=1&keyword=possessive+pronouns. Access on 05 apr. 2022."],
    motivo="refeita: o cartum (e a fonte dele) estava na questão 47 e o poema na 48; alternativas A–E lidas na página (duas colunas)")
# ---- P9663 Q50 ING: alternativas ficaram na pagina seguinte
cfg("P9663-Q050-ING",alternativas_lista=[["A","A ordem das crianças de jogarem um título diferente de jogo eletrônico."],["B","A incompreensão da ordem do interlocutor."],["C","A falta de resposta da criança diante da ordem recebida."],["D","A indisposição das crianças em reduzir o tempo diante de jogos eletrônicos."],["E","A forma como as crianças jogam."]],
    motivo="alternativas A–E (no topo da página seguinte) lidas na página 26; cartum já está na questão")
# ---- P9665 Q49 ESP e Q50 ESP
cfg("P9665-Q049-ESP",statement_sub=[[ALL,"As conjunções são classificadas em vários grupos, de acordo com a função que desempenham na relação dos componentes de uma frase. Analise as frases a seguir e marque a alternativa em que a classificação da conjunção destacada foi empregada corretamente."]],
    alternativas_lista=[["A","“El inminente contacto entre el magma y el cuerpo de agua salada generará fenómenos de gran toxicidad, que se trasladarán por medio del aire y podrían llegar a hacer daño a los lugareños”. (conjunción subordinativa condicional)"],
      ["B","“Finalmente, cuando la lava del volcán se enfríe” (conjunción coordinativa final)."],["C","“... ya que el humo podría desplazarse a sectores que se encuentran alejados de la colada de lava durante la madrugada” (conjunción coordinativa disyuntiva)."],
      ["D","“El contacto del magma con el agua salada provocará la aparición de nubes de vapor ácido y gases que resultan nocivos” (conjunción subordinativa completiva)."],
      ["E","“Esta “lluvia ácida” puede causar irritación de la piel y los ojos, así como problemas respiratorios. (conjunción coordinativa copulativa)."]],apos_alternativas="",
    motivo="refeita lendo a página 27: o enunciado tinha pedaço de outra coluna (Q50) e a alternativa E trazia as alternativas da Q50; hífens: corretamente, trasladarán, coordinativa")
cfg("P9665-Q050-ESP",statement_sub=[[ALL,"Publicidade para campanha contra câncer de mama produzida pela “Corporacion Nacional del Cancer” (CONAC, 2021).\n\n#AHORA TOCA CUIDARTE\n\nEn promedio tocamos el celular 5 horas al dia.\n\nSi tan solo dedicáramos 5 minutos para hacermos una autopalpación, podríamos salvar nuestras vidas.\n\nRecurda palpar tu mamas periódicamente y si tienes más de 40 años, realizate una mamografia anual.\n\nNa frase “En promedio tocamos el celular 5 horas al día. Si tan solo dedicáramos 5 minutos para hacermos una autopalpación, podríamos salvar nuestras vidas”, a expressão “dedicáramos” se refere:"]],
    alternativas_lista=[["A","À sua dedicação em realizar o autoexame."],["B","À dedicação das pessoas em realizarem o autoexame."],["C","À dedicação das pessoas em acessar o celular 5 horas ao dia."],["D","À dedicação de todos nós em realizar o autoexame."],["E","À vossa dedicação em realizar o autoexame."]],apos_alternativas="",
    motivo="refeita lendo a página 27 (texto da publicidade como impresso, inclusive 'dia' sem acento, 'hacermos', 'Recurda', 'tu mamas'; autopalpación = quebra de linha); alternativas A–E que o extrator não achou")
# ---- P9667 Q46 e Q47 ING
cfg("P9667-Q046-ING",statement_sub=[[ALL,"{{imgx:1}}\n\n{{fonte:1}}\n\nO texto mostra que"]],
    alternativas_lista=[["A","o coração do bebê funciona melhor se andar logo."],["B","o bebê consegue andar em poucas semanas."],["C","é necessário saber a numeração correta do sapatinho do bebê."],["D","a preocupação dos que cuidam de bebê é fazê-lo andar logo."],["E","os adultos querem que os bebês andem rápido e em longas distâncias."]],
    imagens_extra=[IMG((2023,"P9667"))+"X_Q046ING_1.png"],apos_alternativas="",
    motivo="refeita lendo as páginas 23–24: o cartum (Glasbergen, bebê) não estava na questão e foi recortado da página; alternativas B–E estavam coladas na A")
cfg("P9667-Q047-ING",statement_sub=[[ALL,"{{img:1}}\n\n{{fonte:1}}\n\nCada vez mais as mulheres têm pautas importantes e lutam para que sejam aprovadas por meio de leis, principalmente. Conforme o segundo quadro, o homem mostra uma analogia feita por muitas mulheres, que é a frase"]],
    alternativas_lista=[["A","“mulher, direitos iguais”."],["B","“meu corpo, minhas regras”."],["C","“aborto, questão de políticas públicas”."],["D","“aborto, talvez. Vasectomia, não”."],["E","“mulheres não dominam o seu próprio corpo”."]],remove_imagens=[2],apos_alternativas="",
    motivo="refeita lendo a página 24: a imagem 2 era o fim do enunciado e as alternativas A–E impressas como imagem; transcritas; o cartum (imagem 1) conferido")
cfg("P9661-Q049-ING",remove_imagens=[1],motivo="faixa 'QUESTÃO' (imagem) tirada")
# ---- poema base de 49 e 50 (P9661) como texto-base compartilhado em _banco/transcricoes/P9661.json
tp=f"{R}/_banco/transcricoes/P9661.json"; J=json.load(open(tp)) if os.path.exists(tp) else {}
J.setdefault("_tb",{})["ING13"]={"texto":"Leia atentamente o poema a seguir e responda as questões 49 e 50.\n\n{{img:1}}\n\n{{fonte:1}}","fontes":["Source: Adapted from https://www.newyorker.com/magazine/2022/04/04/how-to-come-out-of-lockdown."],
    "imagens":[{"id":1,"arquivo":"img/Q048ING_img1.png","pagina":29,"bbox":[171.0,59.0,424.0,290.0]}],"paginas":[29],"questoes":["49-ING","50-ING"]}
json.dump(J,open(tp,"w"),ensure_ascii=False,indent=1)

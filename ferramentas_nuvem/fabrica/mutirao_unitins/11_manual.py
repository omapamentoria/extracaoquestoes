#!/usr/bin/env python3
# UNITINS P9652/P9654/P9657: correcoes feitas olhando o recorte da pagina (alternativas/formulas desenhadas, sublinhados virados em fracao, hifens de quebra de linha, rotulos soltos de grafico). Idempotente. Roda DEPOIS do 10.
import json,re,os,subprocess
R="/home/user/extracaoquestoes"; D=f"{R}/_banco/questoes/UNITINS"
PAST={"P9652":(2019,D+"/2019/P9652"),"P9654":(2019,D+"/2019/P9654"),"P9657":(2020,D+"/2020/P9657")}
DADOS={p:json.load(open(v[1]+"/questoes.json")) for p,v in PAST.items()}
def Q(o): return next(q for q in DADOS[o.split("-")[0]] if q["id"]==o)
def troca(o,old,new,campo="enunciado"):
    """troca texto literal (1 vez) no enunciado ou numa alternativa (campo = 'enunciado' ou letra); se ja foi trocado, nao faz nada"""
    q=Q(o)
    if campo=="enunciado": t=q["enunciado"]
    else: t=next(a["texto"] for a in q["alternativas"] if a["letra"]==campo)
    if old not in t:
        assert new in t,(o,old); return
    assert t.count(old)==1,(o,old,t.count(old)); t=t.replace(old,new)
    if campo=="enunciado": q["enunciado"]=t
    else:
        for a in q["alternativas"]:
            if a["letra"]==campo: a["texto"]=t
def alts(o,d):
    q=Q(o); q["alternativas"]=[{"letra":L,"texto":d[L]} for L in "ABCDE"]; q["formato"]="objetiva"; q["itens"]=[]; q["gabarito_discursivo"]=None
def alerta(o,nota,tira=r"PENDENTE|alternativas? encontradas?|alternativa vazia|alternativas com texto idêntico|texto curto solto|hífen incerto|tabela transcrita|imagem .* (cortada|pequena)|símbolos? lidos?|texto desenhado"):
    q=Q(o); q["alertas"]=[a for a in q.get("alertas",[]) if not re.search(tira,a) and not a.startswith("gabarito discursivo") and a!="sem gabarito (resposta esperada)" and not a.startswith("ajuste à mão: "+nota[:25])]+["ajuste à mão: "+nota]
def recorte(pid,pg,x0,y0,x1,y1,nome,dpi=150):
    ano=PAST[pid][0]; k=dpi/72; out=f"{PAST[pid][1]}/img/{nome}"
    subprocess.run(["pdftoppm","-r",str(dpi),"-f",str(pg),"-l",str(pg),"-x",str(int(x0*k)),"-y",str(int(y0*k)),"-W",str(int((x1-x0)*k)),"-H",str(int((y1-y0)*k)),"-png","-singlefile",f"{R}/_norm/{pid}.pdf",out[:-4]],check=True)
    return "img/"+nome
M={}   # origem -> motivo curto (vai para correcoes/unitins_b.json como "marca")
# ============================================================ P9652
troca("P9652-Q002","manti-vermos","mantivermos"); alerta("P9652-Q002","hífen de quebra de linha (manti-vermos) lido como 'mantivermos'")
troca("P9652-Q031","me-diassem","mediassem"); alerta("P9652-Q031","hífen de quebra de linha (me-diassem) lido como 'mediassem'")
troca("P9652-Q007","12,8 . 105 T","12,8 . 10<sup>5</sup> T","A"); troca("P9652-Q007","12,8 . 105 T","12,8 . 10<sup>5</sup> T","D")
alerta("P9652-Q007","expoente 5 que o PDF imprimiu sem formatação nas alternativas A e D (as duas são mesmo iguais no PDF: erro de impressão da prova); conferido no recorte")
q=Q("P9652-Q029")
q["enunciado"]="Multiplicar um vetor \\(\\vec{v}\\) por \\(i\\) significa girar 90° ao redor da origem, no sentido positivo, a imagem do complexo pelo qual se multiplica \\(i\\).\n\nSejam x, y, z e w, respectivamente, os vértices de um quadrado inscrito em uma circunferência com centro na origem e seja \\(x = \\sqrt{5} + i\\), o valor de y será:"
alts("P9652-Q029",dict(A="\\(5 + \\sqrt{5}\\,i\\)",B="\\(1 - \\sqrt{5}\\,i\\)",C="\\(-1 - \\sqrt{5}\\,i\\)",D="\\(-1 + \\sqrt{5}\\,i\\)",E="\\(-5 + \\sqrt{5}\\,i\\)")); q["imagens"]=[]
alerta("P9652-Q029","vetor, i, x = √5 + i e as 5 alternativas (eram imagens) lidos no recorte e escritos em LaTeX")
f=lambda n,d:"\\frac{%s}{%s}"%(n,d)
X=lambda e:"\\(x = %s\\)"%e
alts("P9652-Q030",dict(A="\n\n".join([X("2\\pi"),X(f("2\\pi",5)),X(f("\\pi",3))]),B="\n\n".join([X(f("\\pi",2)),X(f("2\\pi",3)),X(f("\\pi",2)+" + "+f("2\\pi",5))]),
    C="\n\n".join([X("\\pi"),X(f("2\\pi",3)),X(f("\\pi",2))]),D="\n\n".join([X(f("3\\pi",4)),X(f("\\pi",3)),X(f("\\pi",3))]),E="\n\n".join([X("3\\pi"),X(f("5\\pi",6)),X(f("\\pi",5))])))
Q("P9652-Q030")["imagens"]=[]
alerta("P9652-Q030","cada alternativa tem 3 expressões em x (circunferência, triângulo, quadrado), empilhadas e com frações; lidas no recorte")
troca("P9652-Q054","K<sup>+</sup>Cl-","K<sup>+</sup>Cl<sup>-</sup>","D")
alerta("P9652-Q054","alternativas lado a lado reagrupadas (10_alternativas) e conferidas no recorte; íons com expoente")
alts("P9652-Q057",dict(A="NaCl + AgNO<sub>3</sub> ⇌ Ag + Cl<sup>-</sup> + Na<sup>+</sup>NO<sub>3</sub><sup>-</sup>",B="H<sub>2</sub>(g) + O<sub>2</sub>(g) ⇌ H<sub>2</sub>O (l)",C="HCl + O<sub>2</sub> ⇌ HClO<sub>2</sub>",D="Fe + 2HCl ⇌ H<sub>2</sub> + FeCl<sub>2</sub>",E="ClO<sup>-</sup> + H<sub>2</sub>O ⇌ HClO + OH<sup>-</sup>"))
alerta("P9652-Q057","setas de equilíbrio (⇌) que o PDF desenha lidas no recorte e postas no lugar certo")
# ============================================================ P9654
troca("P9654-Q008","de-sagrade","desagrade"); alerta("P9654-Q008","hífen de quebra de linha (de-sagrade) lido como 'desagrade'")
troca("P9654-Q011","acor-dá","acordá"); alerta("P9654-Q011","hífen de quebra de linha (acor-dá) lido como 'acordá'")
troca("P9654-Q015","afrancesa-damente","afrancesadamente"); alerta("P9654-Q015","hífen de quebra de linha (afrancesa-damente) lido como 'afrancesadamente'")
troca("P9654-Q005","co-\n\nração","coração")
q=Q("P9654-Q002")
# ============================================================ P9657
q=Q("P9657-Q005")
troca("P9657-Q005","\n\n*C* = 151 *e Q* = \\(\\frac{151}{55}\\)","")
alts("P9657-Q005",{"A":"*C* = 151 *e Q* = \\(\\frac{151}{55}\\)","B":"*C* = 75,5 *e Q* = 8305","C":"*C* = \\(\\frac{151}{55}\\) *e Q* = 151","D":"*C* = 8305 *e Q* = 75,5","E":"*C* =15 *e Q* =1650"})
alerta("P9657-Q005","alternativa A (C = 151 e Q = 151/55) estava no fim do enunciado; recolocada, conferida no recorte")
# gráficos com rótulo solto: recorte da página inteira do gráfico (rótulos do eixo incluídos)
n=recorte("P9657",2,95,531,500,731,"Q012_grafico.png"); q=Q("P9657-Q012")
troca("P9657-Q012","**80k**\n\n{{img:1}}\n\n**Fonte: Inpe**","{{img:1}}"); q["imagens"]=[{"id":1,"arquivo":n,"pagina":2,"bbox":[95,531,500,731]}]
alts("P9657-Q012",{"A":"Os dados acumulados em 2019 sofreram alta de aproximadamente 42%.","B":"Os dados acumulados em 2019 sofreram alta de aproximadamente 19,65%.","C":"Os dados registram queda de 20% nos períodos considerados.","D":"Os dados sugerem que, de janeiro a 31 de agosto de 2019, houve 46.653 focos de queimadas.","E":"Os dados sugerem aumento de 20% nos períodos considerados."})
alerta("P9657-Q012","alternativas em 2 colunas (A C E / B D) lidas no recorte; gráfico recortado inteiro (rótulo 80k e fonte dentro da figura)")
n=recorte("P9657",3,95,86,500,324,"Q013_grafico.png"); q=Q("P9657-Q013")
troca("P9657-Q013","**100k**\n\n{{img:1}}\n\n**Fonte: Programa Queimadas/Inpe**","{{img:1}}"); q["imagens"]=[{"id":1,"arquivo":n,"pagina":3,"bbox":[95,86,500,324]}]
alerta("P9657-Q013","gráfico recortado inteiro (rótulos do eixo e fonte dentro da figura)")
troca("P9657-Q017","Mo-\n\nderna","Moderna"); troca("P9657-Q029","adap-\n\ntado","adaptado")
troca("P9657-Q027","SO + H<sub>2</sub>O → H<sub>2</sub>SO  \n3(g)  \n(l)  \n4(aq)","SO<sub>3(g)</sub> + H<sub>2</sub>O<sub>(l)</sub> → H<sub>2</sub>SO<sub>4(aq)</sub>")
alerta("P9657-Q027","equação do item I: índices e estados físicos (3(g), (l), 4(aq)) que o extrator tinha jogado para linhas abaixo, posta no lugar; conferido no recorte")
U=lambda s:"<u>"+s+"</u>"
alts("P9657-Q031",{"A":"Na afirmação “"+U("Desde o ano passado")+", a Polícia Federal investiga "+U("as causas do incêndio")+"”, em relação à estrutura sintática, os trechos sublinhados são, respectivamente, adjunto adverbial de tempo e objeto direto.",
 "B":"No trecho “há décadas, as universidades federais do país "+U("vêm denunciando")+" o tratamento conferido ao patrimônio das instituições universitárias brasileiras e a falta de financiamento adequado”, a expressão destacada funciona como predicado nominal.",
 "C":"Na afirmação, “alertas sobre risco de fogo e outros problemas estruturais começaram "+U("há mais de uma década")+"”, o trecho em destaque pode ser substituído por “fazem mais de dez anos”.",
 "D":"No excerto “até agora, cerca de 2 mil itens foram recuperados, entre eles os fragmentos do crânio de Luzia, "+U("o fóssil humano mais antigo já encontrado no Brasil")+", com 11,3 mil anos”, o verbo do trecho destacado está na forma infinitiva.",
 "E":"Em “"+U("com a repercussão da tragédia")+", o museu conseguiu um investimento de R$ 85 milhões de diferentes fontes para recuperar o prédio e o acervo”, o trecho em destaque funciona como sujeito."})
alerta("P9657-Q031","trechos sublinhados do PDF (o extrator os leu como fração) postos com <u>; conferido no recorte")
alts("P9657-Q035",{"A":"II e III, apenas.","B":"I e IV apenas.","C":"I, II e III, apenas","D":"II, IV e V, apenas.","E":"I, II, III, IV e V."})
alerta("P9657-Q035","o PDF rotula a 4ª alternativa como 'C)' (erro de impressão); lidas por posição A-E; o texto-base das questões 36 e 37 que estava grudado na alternativa C foi levado para elas (12_textos_base)")
troca("P9657-Q037","prefi-xação","prefixação"); alerta("P9657-Q037","hífen de quebra de linha (prefi-xação) lido como 'prefixação'; alternativa C sem o texto-base que estava grudado")
for a,b in (("garoi-nha","garoinha"),("en-charcasse","encharcasse"),("enfu-maçados","enfumaçados")): troca("P9657-Q038",a,b)
alerta("P9657-Q038","hífens de quebra de linha (garoi-nha, en-charcasse, enfu-maçados) tirados")
troca("P9657-Q039","asser-ções","asserções"); troca("P9657-Q039","me \\(\\frac{avisaram}{para}\\) que o senhor não trabalha mais aqui. Deram ordens não deixá-lo subir","me avisaram que o senhor não trabalha mais aqui. Deram ordens para não deixá-lo subir")
alerta("P9657-Q039","item IV: palavras que o extrator tinha lido como fração (sublinhado) postas na ordem do PDF; asser-ções → asserções")
troca("P9657-Q043","chilrean-do","chilreando"); troca("P9657-Q043","desfolha-mento","desfolhamento"); alerta("P9657-Q043","hífens de quebra de linha (chilrean-do, desfolha-mento) tirados; os outros hífens (papa-capins, on-line, URL) são do texto")
troca("P9657-Q050-ING","ge- rúndio","gerúndio")
troca("P9657-Q050-ESP","*Se conoce también como “los pulmones del pla-* *neta” debido a que 20% del oxígeno del mundo es producido en* *la selva’*","*Se conoce también como “los pulmones del planeta” debido a que 20% del oxígeno del mundo es producido en la selva’*")
for o in list(M): pass
# alertas "resolvidos por 10_alternativas" que ficaram em questoes que nao precisaram de ajuste: tira os de contagem de alternativas
for p,qs in DADOS.items():
    for q in qs:
        if len(q["alternativas"])==5 and all(a["texto"].strip() for a in q["alternativas"]):
            q["alertas"]=[a for a in q.get("alertas",[]) if not re.search(r"alternativas? encontradas?|alternativa vazia",a)]
for p,qs in DADOS.items(): json.dump(qs,open(PAST[p][1]+"/questoes.json","w"),ensure_ascii=False,indent=1)
print("ok")

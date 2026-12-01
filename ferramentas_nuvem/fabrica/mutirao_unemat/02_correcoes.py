# UNEMAT: regera correcoes/unemat.json do zero (idempotente). Lido nos recortes/páginas dos PDFs; texto sempre copiado do PDF.
# Gabarito: só o oficial (gab_unemat.py, duas leituras). Rodar 01_idioma.py antes do roda_lote.
import json,re,os,glob
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/unemat.json'
def P(o):
    f=glob.glob(f'{R}/_banco/pendentes/unemat/{o}.json')
    return json.load(open(f[0])) if f else None
C={"_junta_linhas_global":True}
def e(o,motivo,**kw):
    x=C.setdefault(o,{}); x["motivo"]=(x["motivo"]+"; " if x.get("motivo") else "")+motivo; x.update(kw)
def sub(o,motivo,a,b,regex=False):
    x=C.setdefault(o,{}); x["motivo"]=(x.get("motivo","")+"; " if x.get("motivo") else "")+motivo
    x.setdefault("statement_sub",[]).append([a if regex else re.escape(a),b])
def casa(o,idb,motivo): C.setdefault('_casa',{})[o]=[idb,motivo]
def titulo(*os_):
    for o in os_: e(o,"só o título de área/seção estava depois da última alternativa (cabeçalho da página); tirado",apos_alternativas="")
def hifen(*os_):
    for o in os_: e(o,"hífens conferidos no texto bruto do PDF (palavras compostas/ênclises genuínas)")
def base_para(origem,dests,texto):
    """texto-base que o extrator deixou no fim da questão `origem`: sai de lá e vai para o começo das questões `dests`"""
    e(origem,"texto-base das questões seguintes tinha ficado depois das alternativas; levado para elas",apos_alternativas="")
    for d in dests: sub(d,"texto-base que estava depois da questão anterior, posto no começo desta (como na prova)",r"\A",texto+"\n\n",regex=True)
def apos_de(o):
    f=glob.glob(f"{R}/_banco/questoes/UNEMAT/*/{o.split(chr(45))[0]}/questoes.json")[0]
    return [q for q in json.load(open(f)) if q["id"]==o][0]["apos_alternativas"]
def apos_de_old(o):
    d=P(o); return d["apos_alternativas"]
# ---------------- 2024 (P9571)
titulo('P9571-Q009','P9571-Q017','P9571-Q033','P9571-Q035-ING')
e('P9571-Q007','tabela de densidades e figuras conferidas no recorte da página')
e('P9571-Q010','as cinco alternativas eram fórmulas desenhadas (não extraídas); transcritas lendo o recorte da página',alternativas={
 "A":"Isósceles \\(3\\sqrt{2}+2\\sqrt{17}\\)","B":"Escaleno \\(3\\sqrt{2}+2\\sqrt{17}\\)","C":"Isósceles \\(3\\sqrt{2}+2\\sqrt{5}\\)",
 "D":"Equilátero \\(2\\sqrt{3}+2\\sqrt{5}\\)","E":"Equilátero \\(4(\\sqrt{2}+\\sqrt{5})\\)"})
hifen('P9571-Q026')
a=apos_de('P9571-Q025'); base=re.sub(r"^\*\*Linguagens, Códigos e suas Tecnologias\*\*\s*","",a).strip()
base_para('P9571-Q025',['P9571-Q026','P9571-Q027'],base)
casa('P9571-Q027',119639,'com o texto-base posto no começo, a semelhança com o banco antigo cai; é a mesma questão')
e('P9571-Q035-ESP','o título "TEXTO III — O que pensa o setor agrícola?" (e o texto dele) é da proposta de redação e estava colado na alternativa E; fora desta questão',
  alternativas={"E":"Que los bosques son espejo del mundo y por eso tienen un mal cuidado."},apos_alternativas="")
# ---------------- 2013 Caderno I (P9556)
titulo('P9556-Q023')
hifen('P9556-Q017','P9556-Q036','P9556-Q049')
sub('P9556-Q022','o símbolo de raiz quadrada desenhado (lido no recorte: "Considere √3 = 1,7")',r"\(\overline{3}\)",r"\(\sqrt{3}\)")
e('P9556-Q028','tabela da alíquota transcrita conferida com o recorte; a tabela "Demonstrativo da Apuração de Imposto" segue como imagem')
sub('P9556-Q030','cabeçalho de página "Vestibular Unificado + CFO – Caderno 1 – Matemática e suas" (Tecnologias) caiu no meio da frase; tirado',"um\n\nVestibular Unificado + CFO – Caderno 1 – Matemática e suas  \nvalor","um valor")
e('P9556-Q030','tabela de frequências conferida com o recorte (6 faces)')
# ---------------- 2022 (P9567)
titulo('P9567-Q009','P9567-Q025')
e('P9567-Q035-ESP','a prova de inglês (Q34 e Q35) e os títulos de área tinham ficado colados no fim desta questão em espanhol; separados em questões próprias (03_linguas_2022_2023.py), conferido com o texto bruto do PDF')
# ---------------- 2023 (P9569)
titulo('P9569-Q009','P9569-Q025','P9569-Q033')
hifen('P9569-Q020')
e('P9569-Q005','tabela do valor calórico (7 alimentos) e cardápio conferidos com o recorte da página')
e('P9569-Q012','"Figura" é a legenda do gráfico, como na prova')
e('P9569-Q014','a imagem é a tabela de tempo x posição e o gráfico (conferida no recorte); alternativas com fórmula reescritas em LaTeX (a extração trazia t2 no lugar de t ao quadrado)',alternativas={
 "A":"\\(S(t) = 2t + \\frac{t^{2}}{4}\\)","B":"\\(S(t) = 2^{0{,}5t} - 1\\)","C":"\\(S(t) = 2 + \\frac{t}{2}\\)","D":"\\(S(t) = 2t + 0{,}5t^{2}\\)","E":"\\(S(t) = 0{,}5t + 2t^{2}\\)"})
e('P9569-Q017','as alternativas A, C, D e E (frações) tinham saído trocadas, vazias ou com o título da área; lidas no recorte: A 16/3, B 12, C 3, D 5/2, E 12/3; "16/3" solto no fim do enunciado era a alternativa A',alternativas={
 "A":"\\(\\frac{16}{3}\\)","B":"12","C":"3","D":"\\(\\frac{5}{2}\\)","E":"\\(\\frac{12}{3}\\)"})
sub('P9569-Q017','alternativa A que tinha ficado no fim do enunciado',r"\n\n\\\(\\frac\{16\}\{3\}\\\)\Z","",regex=True)
e('P9569-Q035-ESP','o título "Língua Estrangeira: Inglês" estava no fim desta questão; a prova de inglês foi separada em questões próprias (03_linguas_2022_2023.py); texto-base em espanhol (Cortázar) lido do PDF')
# ---------------- 2014 vestibular 1 (P9559)
e('P9559-Q004','tabela de concentração de sódio conferida com o recorte ("Pacote de sódio" é como está na prova)')
sub('P9559-Q012','a tabela perdeu a linha de títulos (aparecia como texto em negrito itálico); refeita como na prova',"***Cachorro-quente Valor em Reais***\n\n| Com uma salsicha | 5,00 |\n|---|---|\n| Com duas salsichas | 8,00 |","| *Cachorro-quente* | *Valor em Reais* |\n|---|---|\n| Com uma salsicha | 5,00 |\n| Com duas salsichas | 8,00 |")
hifen('P9559-Q012')
e('P9559-Q021','as alternativas B e D são idênticas na própria prova (conferido no recorte); copiadas como estão')
for o in ('P9559-Q022','P9559-Q028','P9559-Q030-ING','P9559-Q030-ESP'):
    e(o,'texto-base/título que o extrator pôs depois das alternativas foi levado para as questões a que pertence (04_move_bases.py: sem mudar palavras)')
# ---------------- 2014 vestibular 2 (P9561)
hifen('P9561-Q037')
for o in ('P9561-Q032','P9561-Q040','P9561-Q041','P9561-Q042','P9561-Q044-ING'):
    e(o,'texto-base/título/fonte que o extrator pôs depois das alternativas ou na questão errada foi levado para as questões a que pertence (04_move_bases.py: sem mudar palavras)')
# ---------------- 2015 vestibular (P9563)
titulo('P9563-Q010'); hifen('P9563-Q016','P9563-Q025','P9563-Q039')
e('P9563-Q025','a Q26 (a prova rotulou duas questões como "QUESTÃO 25": a das hidrovias é a 26, na ordem do caderno e do gabarito) estava colada no fim desta; separada em questão própria (05_linguas_2015_2016.py)')
e('P9563-Q044-ESP','a prova de inglês (Q43 e Q44) estava colada no fim desta questão em espanhol; separada em questões próprias (05_linguas_2015_2016.py)')
# ---------------- 2016 vestibular (P9565)
e('P9565-Q003','tabela (indicação, volume do produto, volume de água) conferida com o recorte')
titulo('P9565-Q010','P9565-Q022','P9565-Q032'); hifen('P9565-Q029','P9565-Q040')
e('P9565-Q044-ESP','a prova de inglês (Q43 e Q44) e os textos da proposta de redação (charges, texto da OEA) estavam colados no fim desta questão em espanhol; inglês separado em questões próprias, redação fora (05_linguas_2015_2016.py)')
# ---------------- 2013 Caderno II (P9557)
for o in ('P9557-Q002','P9557-Q006','P9557-Q010','P9557-Q014','P9557-Q018','P9557-Q020-ING','P9557-Q020-ESP'):
    e(o,'texto-base/fonte que o extrator pôs depois das alternativas ou na questão errada foi levado para as questões a que pertence (04_move_bases.py: sem mudar palavras)')
e('P9557-Q018','a imagem desta questão era só a faixa do título "LINGUAGENS, CÓDIGOS E SUAS TECNOLOGIAS" (2185x148), não é figura; retirada')
titulo('P9557-Q024-ESP')
# casamentos com o banco antigo confirmados (semelhança alta; o texto-base posto no começo baixa a nota)
CASAS=R+'/ferramentas_nuvem/fabrica/mutirao_unemat/casas.json'
if os.path.exists(CASAS):
    for o,(idb,sim) in json.load(open(CASAS)).items(): casa(o,idb,f'mesma questão do banco antigo (semelhança {sim}); o texto-base movido para o começo baixou a nota')
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
print(len(C),'entradas')

# FASEH (Medicina, Prova II objetiva 2024/2025/2026): regera correcoes/faseh.json do zero (idempotente).
# Lido nos recortes/paginas dos PDFs. Gabarito sempre o oficial (nao mexe aqui).
import json,re,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/faseh.json'; IMG=R+'/ferramentas_nuvem/fabrica/correcoes/faseh_img/'
P=lambda pid:json.load(open(f'{R}/_banco/pendentes/faseh/{pid}.json'))
C={"_remove_banner_imgs":True,"_junta_linhas_global":True}
def e(o,motivo,**kw):
    x=C.setdefault(o,{}); x["motivo"]=(x["motivo"]+"; " if x.get("motivo") else "")+motivo; x.update(kw)
def sub(o,motivo,a,b,regex=False):
    x=C.setdefault(o,{}); x["motivo"]=(x.get("motivo","")+"; " if x.get("motivo") else "")+motivo
    x.setdefault("statement_sub",[]).append([a if regex else re.escape(a),b])
ALL=r"(?s)\A.*\Z"
BANNER="o cabeçalho 'QUESTÃO NN' que o extrator pegou como imagem sai (regra global)"
# ---------------- 2024 (P6152)
sonetoQ=("Leia o soneto do poeta parnasiano Olavo Bilac, para responder às questões de **07** a **10**.\n\n**Via Láctea**\n\n"
"Talvez sonhasse, quando a vi. Mas via  \nQue, aos raios do luar iluminada,  \nEntre as estrelas trêmulas subia  \nUma infinita e cintilante escada.\n\n"
"E eu olhava-a de baixo, olhava-a... Em cada  \nDegrau, que o ouro mais límpido vestia,  \nMudo e sereno, um anjo a harpa dourada,  \nRessoante de súplicas, feria...\n\n"
"Tu, mãe sagrada! vós também, formosas  \nIlusões! sonhos meus! íeis por ela  \nComo um bando de sombras vaporosas.\n\n"
"E, ó meu amor! eu te buscava, quando  \nVi que no alto surgias, calma e bela,  \nO olhar celeste para o meu baixando...\n\n(*Melhores poemas*, 2003.)")
e('P6152-Q006','texto-base do soneto "Via Láctea" (Olavo Bilac), que veio depois da alternativa E, levado para as questões 07–10 (versos conferidos no recorte da página)',apos_alternativas="")
for n in (7,8,9,10): sub(f'P6152-Q{n:03d}','texto-base (soneto "Via Láctea") que o extrator deixou no fim da questão 6, posto no começo da questão',r"\A",sonetoQ+"\n\n",regex=True)
sub('P6152-Q017','"A área do quadrilátero PQRS é" é o fim do enunciado da questão 18 (coluna ao lado no recorte); tirado daqui', "\n\nA área do quadrilátero PQRS é","")
e('P6152-Q017','tabela de notas transcrita conferida com o recorte (20 notas, 2 linhas de 10)')
sub('P6152-Q018','o enunciado terminava em "A área do quadrilátero PQRS é" (ficou na outra coluna do recorte): recolocado',r"\Z","\n\nA área do quadrilátero PQRS é",regex=True)
e('P6152-Q019','figura (pirâmide) e alternativas (frações) conferidas com o recorte; "fora de escala" é legenda da figura')
sub('P6152-Q020','imagem 1 era só um sublinhado solto; faltava o começo do parágrafo "A instrução Para i variando de p até q repete o código que" (estava em destaque no PDF), recolocado; o programa em caixa verde segue como imagem',"{{img:1}}\n\n","")
sub('P6152-Q020','',"\n\nsegue entre chaves","\n\nA instrução Para i variando de p até q repete o código que segue entre chaves")
C['P6152-Q020']['remove_imagens']=[1]
e('P6152-Q025','mapa e alternativas conferidos com o recorte; "(www.atlasescolar.ibge.gov.br)" é a fonte da imagem')
# ---------------- 2025 (P6154)
tir="Examine a tirinha de André Dahmer, publicada em sua conta no Instagram em 23.11.2023, para responder às questões **01** e **02**.\n\n{{imgx:1}}\n\n"
e('P6154-Q001','tirinha de André Dahmer (3 quadrinhos) que o extrator não pegou (ficava no alto da página 2, antes da questão 01), recortada da página; cabeçalho do texto-base posto',imagens_extra=[IMG+'P6154_tirinha.png'])
sub('P6154-Q001','',r"\A",tir,regex=True)
e('P6154-Q002','mesma tirinha (recortada da página) e cabeçalho; trecho sublinhado "que deram certo" que o extrator transformou em fração, refeito conforme o PDF',imagens_extra=[IMG+'P6154_tirinha.png'])
sub('P6154-Q002','',ALL,tir+"No contexto da tirinha, a oração sublinhada em “Isso porque estou no grupo das pessoas <u>que deram certo</u>” (3<sup>o</sup> quadrinho) exerce a mesma função que a palavra:",regex=True)
for n in (3,4,5,6,7): sub(f'P6154-Q{n:03d}','cabeçalho do texto-base que faltava ("Leia o conto “A beleza total”, de Carlos Drummond de Andrade") recolocado, conferido na página 2',
    r"\Apara responder às questões de \*\*03\*\* a \*\*07\*\*\.","Leia o conto “A beleza total”, de Carlos Drummond de Andrade, para responder às questões de **03** a **07**.",regex=True)
sub('P6154-Q014','fração 1/9 era imagem solta no começo; posta no texto (a razão é 1/9 do menor preço: 36, 40, 44, 48 → 168, confere com a letra E oficial)',ALL,
    "Uma pessoa comprou 4 produtos, cujos preços, em ordem crescente, formavam uma progressão aritmética de razão igual a \\(\\frac{1}{9}\\) do menor preço. Sabendo que o maior preço foi R$ 48,00, o valor total pago nessa compra foi",regex=True)
C['P6154-Q014']['remove_imagens']=[1]
e('P6154-Q016','figura do triângulo recortada sem o enunciado que vinha junto na imagem (enunciado em texto); alternativas desenhadas lidas no recorte: 3√2, 3√3, 2√3, 2√2, √3 cm',
  imagens_extra=[IMG+'P6154_Q016_figura.png'],remove_imagens=[1,2,3,4,5,6],
  alternativas={'A':r'\(3\sqrt{2}\ \text{cm}\)','B':r'\(3\sqrt{3}\ \text{cm}\)','C':r'\(2\sqrt{3}\ \text{cm}\)','D':r'\(2\sqrt{2}\ \text{cm}\)','E':r'\(\sqrt{3}\ \text{cm}\)'})
sub('P6154-Q016','',ALL,"Considere o triângulo retângulo ABD inscrito em uma circunferência de centro C e diâmetro AB = 12 cm, conforme mostra a figura.\n\n{{imgx:1}}\n\nSabendo que o ângulo \\(A\\hat{C}D\\) mede 120º, a medida da altura do triângulo BDC relativa ao lado \\(\\overline{BC}\\) é igual a",regex=True)
sub('P6154-Q018','fração 5/6 era imagem solta no começo; posta no texto (6 alunos com agasalho = 1/6 → 36 alunos, 30 sem agasalho, letra D oficial)',ALL,
    "Em uma sala de aula há 6 alunos com agasalho e os demais alunos estão sem agasalho. Sorteando-se aleatoriamente um aluno dessa sala, a probabilidade de que ele esteja sem agasalho é \\(\\frac{5}{6}\\). O número de alunos dessa sala que estão sem agasalho é",regex=True)
C['P6154-Q018']['remove_imagens']=[1]
e('P6154-Q021','as duas tabelas (imagem) conferidas com o recorte; "(www.ibge.gov.br)" é a fonte')
sub('P6154-Q038','fração 1/20 (imagem solta no começo) posta no texto; ampliação 1/20 a 5 m → 25 cm = lata de chocolate (E oficial); figuras 1 e 2 conferidas',ALL,
    "Um estudante projeta construir uma câmera fotográfica rudimentar, apresentada na figura 1, que consiste em um filme fotográfico posicionado no fundo de uma lata cuja boca será coberta por um material opaco com um pequeno orifício em seu centro. Para a construção da câmera, o estudante deseja utilizar uma das latas vazias dispostas na dispensa de sua casa, conforme a figura 2.\n\nFigura 1\n\n{{img:1}}\n\nFigura 2\n\n{{img:2}}\n\nPara que a imagem de um objeto, fotografado a 5 metros da câmera, possua uma ampliação de \\(\\frac{1}{20}\\), é necessário que o estudante utilize a lata de",regex=True)
C['P6154-Q038']['remove_imagens']=[3]
sub('P6154-Q040','hífen de quebra de linha desfeito (esbar-rões → esbarrões); as cinco configurações (A–E) são imagens conferidas com o recorte',"esbar-rões","esbarrões")
# ---------------- 2026 (P6157)
cron=P('P6157-Q001')['apos_alternativas']
for a,b in [("rece-\n\nbo","recebo"),("beija- -flores","beija-flores"),("sapotizei-ros","sapotizeiros"),("“tenho- -os","“tenho-os"),("não- -sei-que-diga","não-sei-que-diga"),("Del-ma","Delma"),("amendo-eiras","amendoeiras"),("tico- -ticos","tico-ticos"),("*Jornal do* *Brasil*","*Jornal do Brasil*")]:
    assert a in cron,a; cron=cron.replace(a,b)
e('P6157-Q001','texto-base da crônica "O beija-flor que não vi" (Drummond), que veio depois da alternativa E, levado para as questões 02–05; hífens de quebra de linha desfeitos (conferido na página 3)',apos_alternativas="")
for n in (2,3,4,5): sub(f'P6157-Q{n:03d}','texto-base (crônica de Drummond) que o extrator deixou no fim da questão 1, posto no começo da questão',r"\A",cron.strip()+"\n\n",regex=True)
sub('P6157-Q011','figura (estacionamento) estava solta no começo: posta onde o PDF a coloca (depois de "na figura"); alternativas (frações) desenhadas lidas no recorte: 1/3, 2/3, 1/2, 3/4, 1/4 (E oficial: 1/4)',ALL,
    "O estacionamento de uma loja possui quatro vagas e, inicialmente, todas estavam desocupadas. A probabilidade de que, após a chegada aleatória de três automóveis, a única vaga ainda disponível seja exatamente a indicada na figura\n\n{{img:1}}\n\né:",regex=True)
C['P6157-Q011'].update(remove_imagens=[2,3,4,5,6],alternativas={'A':r'\(\frac{1}{3}\)','B':r'\(\frac{2}{3}\)','C':r'\(\frac{1}{2}\)','D':r'\(\frac{3}{4}\)','E':r'\(\frac{1}{4}\)'})
e('P6157-Q013','gráfico (reta) e "fora de escala" conferidos com o recorte')
e('P6157-Q018','alternativas (volume do cilindro) desenhadas lidas no recorte: 800; 8000; 8000π; 8000/π²; 8000/π (a E não tinha sido extraída; conta: r = 20/π, V = π·r²·20 = 8000/π, E oficial)',
  remove_imagens=[2,3,4,5],alternativas={'A':r'\(800\)','B':r'\(8000\)','C':r'\(8000\pi\)','D':r'\(\frac{8000}{\pi^{2}}\)','E':r'\(\frac{8000}{\pi}\)'})
sub('P6157-Q021','hífen de quebra de linha desfeito (integras-sem → integrassem)',"integras-sem","integrassem")
e('P6157-Q022','fotografia do viaduto e fonte conferidas com o recorte')
e('P6157-Q029','charge e fonte conferidas com o recorte')
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print('ok',len(C))

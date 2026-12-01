# UNIP Medicina: correções do mutirão (rodar ANTES do roda_lote.py --lote unip; recomeça correcoes/unip.json do zero).
import json,os,glob,subprocess,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
R='/home/user/extracaoquestoes'; L='unip'; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/unip.json'
json.dump({},open(CF,'w'))
def fr(a,b): return '\\(\\frac{%s}{%s}\\)'%(a,b)
# ---- P7318 (2024): tirinha das questões 1 e 2 e poema das questões 3–5
D=glob.glob(f'{R}/_banco/questoes/*/2024/P7318')[0]
os.makedirs(D+'/img',exist_ok=True)
pdf=R+'/DRIVE NOVO/Privadas/UNIP - MEDICINA/2024/UNIP MEDICINA 2024-1 aplicada em 08-10-23.pdf'
for q in ('Q001','Q002'):
    out=f'{D}/img/X_{q}_tirinha'
    subprocess.run(['pdftoppm','-r','150','-f','3','-l','3','-x','75','-y','169','-W','540','-H','715','-png','-singlefile',pdf,out],check=True)
CAB1='Examine a tirinha publicada na conta “omelhordecalvin” do Instagram, em 18.04.2023, para responder às questões **01** e **02**.\n\n{{imgx:1}}\n\n'
c=json.load(open(CF))
c['P7318-Q001']={'motivo':'a tirinha e o cabeçalho "Examine a tirinha… questões 01 e 02" (topo da página 3) não tinham sido extraídos; figura recortada da página','statement_sub':[['\\A',CAB1]],'imagens_extra':[f'{D}/img/X_Q001_tirinha.png']}
c['P7318-Q002']={'motivo':'mesma tirinha da Q1 recortada da página; a fonte "(Manuel Bandeira…)" era do poema das Q3–5 e o poema e seu cabeçalho (que vieram depois/dentro da alternativa E) foram levados às Q3–5; a proposta de redação não é questão','statement_sub':[['\\A\\{\\{fonte:1\\}\\}\\n\\n',CAB1]],'imagens_extra':[f'{D}/img/X_Q002_tirinha.png'],'fontes':[],'apos_alternativas':'','alt_sub':{'E':[' Leia o poema de Manuel Bandeira para responder às questões de \\*\\*03\\*\\* a \\*\\*05\\*\\*\\.','']}}
POEMA='Leia o poema de Manuel Bandeira para responder às questões de **03** a **05**.\n\nNamorados\n\nO rapaz chegou-se para junto da moça e disse:\n\n— Antônia, ainda não me acostumei com o seu corpo, com a sua cara.\n\nA moça olhou de lado e esperou.\n\n— Você não sabe quando a gente é criança e de repente vê uma lagarta listada?\n\nA moça se lembrava:\n\n— A gente fica olhando...\n\nA meninice brincou de novo nos olhos dela.\n\nO rapaz prosseguiu com muita doçura:\n\n— Antônia, você parece uma lagarta listada.\n\nA moça arregalou os olhos, fez exclamações.\n\nO rapaz concluiu:\n\n— Antônia, você é engraçada! Você parece louca.”\n\n(Manuel Bandeira. *Libertinagem*, 2014.)\n\n'
for n in (3,4,5):
    c[f'P7318-Q00{n}']={'motivo':'poema "Namorados" (texto-base das questões 3 a 5), que o extrator deixou depois da Q2, posto no começo da questão; versos reunidos em parágrafos como na página','statement_sub':[['\\A',POEMA.replace('\\','\\\\')]]}
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
# ---- hifens
subs(L,'P7318-Q044',[('irradian-do','irradiando')],'hífen de quebra de linha')
subs(L,'P7320-Q002',[('Ané-sia','Anésia')],'hífen de quebra de linha (nome Anésia)')
subs(L,'P7320-Q029',[('monócli-nas','monoclinas')],'hífen de quebra de linha')
subs(L,'P7320-Q032',[('hipo-fisário','hipofisário')],'hífen de quebra de linha')
subs(L,'P7320-Q035',[('pélvi-cas','pélvicas')],'hífen de quebra de linha')
subs(L,'P7322-Q015',[('glació-logo','glaciólogo')],'hífen de quebra de linha')
# ---- figuras conferidas no recorte
for o,m in [('P7318-Q014','pôster; "(https://cdtrp.ca)" é a fonte da imagem, conferido'),('P7318-Q029','"(https://thursd.com)" é a fonte da imagem, conferido'),('P7318-Q031','"(https://professorcanto.com.br)" é a fonte do esquema, conferido'),('P7320-Q034','tabela em imagem conferida no recorte; texto e alternativas iguais à página'),('P7322-Q046b','x')][:4]:
    marca(L,o,'conferido no recorte da página: '+m+'; nada a mudar')
# ---- alternativas desenhadas que são estruturas (mantidas como imagem)
marca(L,'P7318-Q040','conferido no recorte: alternativas são fórmulas estruturais desenhadas (A ácido propanoico, B propan-1-ol, C propanal, D propanona, E propan-2-ol), mantidas como imagem; a reação (imagem 1) confere')
# ---- fórmulas transcritas
c=json.load(open(CF))
def full_(o,st,alts=None,remove=None,mot='',extra=None):
    full(L,o,st,alts,remove,mot,extra)
full_('P7318-Q046','Em uma escola de educação básica com 100 alunos, 40 dos alunos frequentam o ensino médio e os demais, o ensino fundamental. Do total de alunos da escola, 25 estudam música. Sabendo que exatamente um quarto dos alunos do ensino médio estudam música, tomando-se, ao acaso, um aluno dessa escola, a probabilidade de ele frequentar o ensino fundamental e não estudar música é',[fr(3,10),fr(3,5),fr(1,2),fr(13,24),fr(9,20)],[1,2,3,4,5],'alternativas (frações desenhadas) lidas no recorte')
full_('P7318-Q048','Na figura, vê-se o quadrado de vértices A, B, C, D e um arco da circunferência de centro em A e raio igual ao lado do quadrado. O ponto F foi tomado sobre o arco de circunferência de modo que a medida do ângulo \\(F\\hat{A}D\\) é θ.\n\n{{img:1}}\n\nSabendo que \\(\\operatorname{sen}\\theta = \\frac{1}{5}\\), a área do triângulo AFD corresponde a',None,None,'o final do enunciado ("Sabendo que sen θ = 1/5, a área do triângulo AFD corres-") tinha sumido (fórmula desenhada); lido no recorte')
full_('P7318-Q049','A pirâmide da figura tem base triangular, de vértices A, B, C, e a aresta \\(\\overline{VC}\\) é perpendicular ao plano que contém a base ABC.\n\n{{img:1}}\n\nSabendo que o triângulo ABV é equilátero de lado medindo 2 cm e que VC = 1 cm, a área da base ABC dessa pirâmide é',['\\(\\dfrac{\\sqrt{2}}{2}\\) cm<sup>2</sup>','\\(\\dfrac{\\sqrt{2}}{3}\\) cm<sup>2</sup>','\\(\\dfrac{3\\sqrt{2}}{2}\\) cm<sup>2</sup>','\\(2\\sqrt{2}\\) cm<sup>2</sup>','\\(\\sqrt{2}\\) cm<sup>2</sup>'],[2,3,4,5,6],'trecho "a aresta VC é perpendicular…" e alternativas (frações, raízes) lidos no recorte')
full_('P7318-Q050','O fluxograma representa um algoritmo que calcula e escreve o valor de um número obtido a partir dos números positivos m e n lidos pelo algoritmo quando ele inicia sua execução.\n\n{{img:1}}\n\nO número escrito quando o algoritmo é executado recebendo os valores m = 1 e n = 1 é',[fr(17,3),fr(49,9),fr(47,9),fr(46,9),fr(16,3)],[2,3,4,5,6],'alternativas (frações) lidas no recorte; proposta de redação, que veio colada na alternativa E, retirada (não é questão)')
c=json.load(open(CF)); c['P7318-Q050']['fontes']=[]; c['P7318-Q050']['apos_alternativas']=''; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
full_('P7320-Q040','Ortoclásio (KAlSi<sub>3</sub>O<sub>8</sub>) é um mineral da classe do feldspato (aluminosilicatos), com grande importância na formação de rochas ígneas. Ele pode sofrer hidrólise ácida formando o mineral caulinita (Al<sub>2</sub>Si<sub>2</sub>O<sub>5</sub>(OH)<sub>4</sub>) e ácido silícico, representado por X na equação balanceada.\n\n\\(2\\,\\mathrm{KAlSi_3O_8}(s) + 2\\,\\mathrm{H^+}(aq) + 9\\,\\mathrm{H_2O}(\\ell) \\rightleftharpoons \\mathrm{Al_2Si_2O_5(OH)_4}(s) + 4\\,\\mathrm{X}(aq) + 2\\,\\mathrm{K^+}(aq)\\)\n\nDe acordo com a estequiometria da reação apresentada, a fórmula do ácido silícico, representado por X na equação, é:',['H<sub>4</sub>SiO<sub>3</sub>','H<sub>4</sub>SiO<sub>4</sub>','H<sub>2</sub>SiO<sub>3</sub>','H<sub>2</sub>SiO<sub>2</sub>','H<sub>3</sub>Si<sub>2</sub>O<sub>3</sub>'],[1],'o "ℓ" do alumínio (Aℓ) tinha sumido; equação (desenhada, com seta de equilíbrio) transcrita do recorte')
c=json.load(open(CF)); c['P7320-Q050']={'motivo':'proposta de redação, que veio depois da alternativa E (e as 3 fontes dela), retirada (não é questão); hífen conferido','fontes':[],'apos_alternativas':'','statement_sub':[['(?s)\\n\\n\\{\\{fonte:1\\}\\}\\n\\n\\{\\{fonte:2\\}\\}\\n\\n\\{\\{fonte:3\\}\\}(?=\\n\\nAssim)','']],'alt_sub':{'E':[' \\*\\*REdAção\\*\\*','']}}
c['P7322-Q050']={'motivo':'proposta de redação, que veio depois da alternativa E (e as 3 fontes dela), retirada (não é questão)','fontes':[],'apos_alternativas':'','statement_sub':[['(?s)\\n\\n\\{\\{fonte:1\\}\\}\\n\\n\\{\\{fonte:2\\}\\}\\n\\n\\{\\{fonte:3\\}\\}(?=\\n\\nNessas)','']],'alt_sub':{'E':[' \\*\\*REdAção\\*\\*','']}}
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
full_('P7322-Q044','{{img:1}}\n\nNas figuras, vê-se uma mesma corda, igualmente tracionada, em duas situações: na primeira situação, uma onda propaga-se para a direita com frequência f<sub>1</sub> e velocidade v; na segunda situação, outra onda propaga-se para a direita com frequência f<sub>2</sub>, com a mesma velocidade v.\n\nO valor da razão \\(\\dfrac{f_2}{f_1}\\) é:',[fr(2,3),fr(3,4),fr(1,2),fr(1,4),fr(1,3)],[2,3,4,5,6],'a pergunta "O valor da razão f2/f1 é:" e as alternativas (frações) estavam desenhadas; lidas no recorte')
c=json.load(open(CF)); c['P7322-Q046']={'motivo':'alternativas (coordenadas com frações e raízes) lidas no recorte; "(https://br.freepik.com)" é a fonte da figura, conferida','alternativas':dict(zip('ABCDE',['\\(\\left(-\\dfrac{1}{2},\\ \\dfrac{\\sqrt{3}}{2}\\right)\\)','\\(\\left(-\\dfrac{\\sqrt{2}}{2},\\ \\dfrac{1}{2}\\right)\\)','\\(\\left(-\\dfrac{\\sqrt{3}}{2},\\ \\dfrac{\\sqrt{2}}{2}\\right)\\)','\\(\\left(-\\dfrac{\\sqrt{3}}{2},\\ \\dfrac{1}{2}\\right)\\)','\\(\\left(-\\dfrac{\\sqrt{2}}{2},\\ \\dfrac{\\sqrt{2}}{2}\\right)\\)'])),'remove_imagens':[2,3,4,5,6]}
c['P7322-Q043']={'motivo':'a letra R (imagem 2) estava solta, sem lugar no enunciado; posta onde está na página ("altura da letra R estampada"); alternativas (a letra refletida + "h\' < h" ou "h\' > h") mantidas como imagem, conferidas no recorte','statement_sub':[['(?<=altura da letra) (?=estampada na camiseta)',' {{img:2}} ']]}
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
print('ok')

# UNICID Medicina (Prova II, 60 questões): correções do mutirão. Rodar ANTES do roda_lote.py --lote unicid (sem --reextrai);
# recomeça correcoes/unicid.json do zero. Como o publica.py não regrava questão já publicada, apague banco_parte_71.json do clone
# antes de rodar de novo.
import json,re,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
R='/home/user/extracaoquestoes'; L='unicid'; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/unicid.json'
json.dump({},open(CF,'w'))
def pend(o): return json.load(open(f'{R}/ferramentas_nuvem/fabrica/mutirao_unicid/pendentes_originais/{o}.json'))
def ent(o):
    c=json.load(open(CF)); return c,c.setdefault(o,{})
def grava(c): json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def base(alvos,texto,fonte,motivo):
    """põe o texto-base no começo de cada questão-alvo, com a fonte do texto (fontes = [fonte])"""
    c=json.load(open(CF))
    for a in alvos:
        e=c.setdefault(a,{}); e.setdefault('statement_sub',[]).insert(0,[r'\A',texto+'\n\n{{fonte:1}}\n\n'])
        e['fontes']=[fonte]; e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
    grava(c)
def limpa_fonte_stmt(o,motivo):
    c,e=ent(o); e.setdefault('statement_sub',[]).append([r'\n\n\{\{fonte:\d+\}\}',''])
    e['fontes']=[]; e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo; grava(c)
F=lambda a,b:'\\(\\frac{%s}{%s}\\)'%(a,b)

# ===================================================== P7179 (2017)
# texto-base da crônica de Clarice Lispector (Q4–6), que veio depois da alternativa E da Q3 (com a fonte da crônica grudada na Q3)
d=pend('P7179-Q003'); ap=d['apos_alternativas']
m=re.match(r'Leia a crônica de Clarice Lispector para responder às questões de \*\*04\*\* a \*\*06\*\*\.\n\n',ap); assert m
corpo=limpa_base(ap[m.end():]).replace('refiro- -me','refiro-me').strip()
base(['P7179-Q004','P7179-Q005','P7179-Q006'],'Leia a crônica de Clarice Lispector para responder às questões de **04** a **06**.\n\n'+corpo,
     '(*Para não esquecer*, 1999.)','texto-base da crônica (Q4–6) que o extrator deixou depois da alternativa E da Q3, levado para as Q4–6; a fonte "(Para não esquecer, 1999.)" é dela')
c,e=ent('P7179-Q003'); e['apos_alternativas']=''; grava(c)
limpa_fonte_stmt('P7179-Q003','a fonte "(Para não esquecer, 1999.)" que veio colada na Q3 é da crônica das Q4–6 (a citação do Manifesto antropófago não tem fonte na página); crônica levada às Q4–6')
subs(L,'P7179-Q003',[('repro-cesse','reprocesse')],'hífen de quebra de linha (reprocesse)')
# Q18: funções trigonométricas (gráfico = imagem 1, mantida)
full(L,'P7179-Q018','O gráfico mostra duas funções trigonométricas, que possuem a mesma imagem em 0 rad, 2π rad e 4π rad.\n\n{{img:1}}\n\nAs funções que geram esses gráficos são corretamente expressas por',
     ['\\(y=\\operatorname{sen}(x)\\) e \\(y=3-\\cos\\left(x-\\frac{\\pi}{2}\\right)\\)','\\(y=\\cos(x)\\) e \\(y=2-\\cos\\left(x+\\frac{\\pi}{2}\\right)\\)',
      '\\(y=\\operatorname{sen}(x)\\) e \\(y=3-\\operatorname{sen}\\left(x-\\frac{\\pi}{2}\\right)\\)','\\(y=\\cos(x)\\) e \\(y=2-\\operatorname{sen}\\left(x+\\frac{\\pi}{2}\\right)\\)',
      '\\(y=\\cos(x)\\) e \\(y=1-\\operatorname{sen}\\left(x+\\frac{\\pi}{2}\\right)\\)'],None,'fórmulas das alternativas (cid: do PDF) transcritas lendo o recorte da página; gráfico mantido como imagem; gabarito D conferido pela conta (y=2−sen(x+π/2)=2−cos x)')
full(L,'P7179-Q019','A figura apresenta uma pirâmide de base quadrada cujas faces são triângulos isósceles congruentes.\n\n{{img:1}}\n\nSendo a medida das arestas da base igual a \\(4\\sqrt{2}\\) cm e a das arestas laterais igual a 5 cm, o volume da pirâmide, em cm<sup>3</sup>, é igual a',
     None,None,'raiz quadrada "4√2" que o PDF desenhou sem texto, lida no recorte; gabarito E conferido pela conta (h=3, V=32)')
marca(L,'P7179-Q025','conferido no recorte: "Atrapaniebla" é o título da figura e "(www.super.abril.com.br. Adaptado.)" sua fonte; nada a mudar')
subs(L,'P7179-Q026',[('desagre-gados','desagregados')],'hífen de quebra de linha (desagregados)')
marca(L,'P7179-Q039','conferido no recorte: as duas tabelas (população e taxa de crescimento) ficam como imagem legível e a fonte (José Geraldo Vinci de Moraes…) é a legenda; nada a mudar')
subs(L,'P7179-Q052',[('milime-trado','milimetrado')],'hífen de quebra de linha (milimetrado); "(http://perarduaadastra.eu)" é a fonte da figura, conferido')
subs(L,'P7179-Q057',[('tim-pânica','timpânica')],'hífen de quebra de linha (timpânica); "(http://tecnomedicaupc.blogspot.com.br)" é a fonte da figura, conferido')

# ===================================================== P7183 (2018)
# texto-base de José Miguel Wisnik (Q1–3), que o extrator não ligou a nenhuma questão
WIS=('Leia o texto de José Miguel Wisnik para responder às questões de **01** a **03**.\n\n'
 'Num recente debate com estudantes de letras, o crítico de arte e ficcionista Rodrigo Naves pôs lado a lado, numa boutade<sup>1</sup> cheia de razão, Pelé e Machado de Assis. '
 'De fato, se a formação da literatura brasileira desemboca em Machado, a do futebol brasileiro desemboca em Pelé. Quem ousaria compará-los? Quem dirá quem é superior? '
 'Driblarei a questão indo diretamente ao ponto: como foram possíveis um e outro? Ambos nos dão a impressão de render as condições que os geraram, como se pairassem acima delas. '
 'Render, aqui, significa submetê-las (a pobreza, o atraso, a situação periférica do país) levando-as a suas consequências máximas, e superando-as sem negá-las.\n\n'
 'A discrepância aparentemente aberrante entre o escritor e o jogador de futebol contém nela mesma o xis do problema: ambos são necessários para que se formule a trama de um país mal letrado e exorbitante, '
 'cuja destinação passa pelas reversões entre “alta” e “baixa” cultura, pelo confronto e pelo contraponto de raças, pela palavra e pelo corpo, e cuja “formação” não poderia se dar apenas na literatura: '
 'o ser brasileiro pede minimamente – para se expor em sua extensão e intensidade – a literatura, o futebol e a música popular. (Aliás, uma certa intangibilidade enigmática, comum aos dois, pode ser reconhecida também em João Gilberto.)')
base(['P7183-Q001','P7183-Q002','P7183-Q003'],WIS,'(*Veneno remédio*, 2013. Adaptado.) <sup>1</sup> boutade: dito espirituoso, gracejo.',
     'texto-base de José Miguel Wisnik (Q1–3), que o extrator não ligou a nenhuma questão, posto no começo das Q1–3 (texto, nota 1 e fonte conferidos na página 3)')
subs(L,'P7183-Q001',[('apa-garam','apagaram')],'hífen de quebra de linha (apagaram)')
subs(L,'P7183-Q002',[('parassin-tética','parassintética')],'hífen de quebra de linha (parassintética)')
# Q6: texto de João Batista Libânio (Q7–8) veio depois da alternativa E, com o cabeçalho grudado nela
d=pend('P7183-Q006'); ap=limpa_base(d['apos_alternativas']).strip(); E=limpa_base(d['alternativas'][-1]['texto'])
HD='Leia o texto de João Batista Libânio para responder às questões **07** e **08**.'; assert E.endswith(HD)
base(['P7183-Q007','P7183-Q008'],HD+'\n\n'+ap,'(http://domtotal.com, 18.07.2012.)','texto-base de João Batista Libânio (Q7–8) que o extrator deixou depois da alternativa E da Q6 (com o cabeçalho grudado nela), levado para as Q7–8')
c,e=ent('P7183-Q006'); e['apos_alternativas']=''; e['alternativas']={'E':E[:-len(HD)].rstrip()}
e.setdefault('statement_sub',[]).append([r'\n\n\{\{fonte:2\}\}',''])
import glob
fp=[q for f in ['/home/user/bq/final/partes/banco_parte_71.json'] for q in json.load(open(f)) if q.get('origem_texto')=='P7183-Q004'] or [{'fontes':[]}]
e['fontes']=fp[0]['fontes'][:1]; grava(c)
subs(L,'P7183-Q006',[('classici-zante','classicizante')],'hífen de quebra de linha (classicizante); a fonte "(http://domtotal.com…)" era do texto de Libânio e ficou com as Q7–8')
subs(L,'P7183-Q037',[('exor-tando','exortando')],'hífen de quebra de linha (exortando)')
full(L,'P7183-Q015','Uma senha é formada pelos 6 elementos de uma matriz linha B = (b<sub>1j</sub>)<sub>1×6</sub>, ou seja, a senha é b<sub>11</sub>b<sub>12</sub>b<sub>13</sub>b<sub>14</sub>b<sub>15</sub>b<sub>16</sub>.\n\n'
     'A matriz B é formada a partir da matriz A = (a<sub>ij</sub>)<sub>2×6</sub> e da seguinte lei de formação:\n\n'
     '\\[b_{1j}=\\begin{cases}a_{1j} & \\text{se } a_{2j}>5\\\\ a_{1j}-a_{2j} & \\text{se } a_{2j}\\leqslant 5\\end{cases}\\]\n\n'
     'Sendo a matriz \\(A=\\begin{bmatrix}1&8&0&7&5&4\\\\ 9&5&-1&6&-3&2\\end{bmatrix}\\), a senha formada pelos elementos da matriz B é',
     None,None,'lei de formação e matriz A (símbolos cid: do PDF) lidas no recorte; gabarito A (131782) conferido pela conta')
for o,m in [('P7183-Q036','"(www.venarbol.net)"'),('P7183-Q050','"(https://s3.amazonaws.com)"'),('P7183-Q053','"(http://seriesdomomento.com.br)"'),('P7183-Q058','"(www.raymarine.com)"')]:
    marca(L,o,'conferido no recorte da página: '+m+' é a fonte da imagem; nada a mudar')

# ===================================================== P7187 (2019)
for n in (8,9,10):   # o cabeçalho "Leia o texto “Apologia grega à preguiça”, de Francis Wolff," ficou solto (textos_nao_ligados)
    c,e=ent(f'P7187-Q{n:02d}'.replace('Q','Q0')); e.setdefault('statement_sub',[]).append([r'\Apara responder às questões de \*\*08\*\* a \*\*10\*\*\.','Leia o texto “Apologia grega à preguiça”, de Francis Wolff, para responder às questões de **08** a **10**.'])
    e['motivo']='cabeçalho "Leia o texto “Apologia grega à preguiça”, de Francis Wolff," que ficou solto na página 4 recolocado antes de "para responder às questões de 08 a 10"'; grava(c)
full(L,'P7187-Q012','Em um sistema de coordenadas ortogonais, sejam as retas r e s perpendiculares entre si no ponto P(2, 4). A reta r contém o ponto B, cujas ordenada e abscissa valem 0 e \\(i^2+i^4\\), respectivamente, sendo \\(i=\\sqrt{-1}\\). Desse modo, o ponto C em que a reta s corta o eixo horizontal é',
     None,[1],'enunciado refeito lendo o recorte (a fórmula "i = √−1" estava como imagem e o texto saiu embaralhado); gabarito D conferido pela conta (B=(0,0), s: y=4−(x−2)/2, C=(10,0))')
full(L,'P7187-Q014','Seja n o número de soluções reais da equação \\(2\\,\\operatorname{sen}^2(x)-5\\,\\operatorname{sen}(x)+2=0\\), para \\(x\\in[0,2\\pi]\\). Assim, n pertence ao intervalo',
     ['\\([\\sqrt{2}+1,\\ \\pi]\\)','\\(\\left[\\sqrt{2}-1,\\ \\frac{\\sqrt{5}}{2}\\right]\\)','\\(\\left[\\sqrt{3},\\ \\frac{\\pi^2}{3}\\right]\\)','\\(\\left[0,\\ \\frac{\\pi}{2}\\right]\\)','\\([\\sqrt{7},\\ \\pi^2]\\)'],[1,2,3,4,5],
     'alternativas (intervalos com raízes e frações, desenhados no PDF) lidas no recorte; gabarito C conferido pela conta (n=2)')
full(L,'P7187-Q018','Um triângulo ABC está inscrito em uma semicircunferência. O lado AB do triângulo é um dos diâmetros dessa circunferência e os lados AC e BC medem, respectivamente, 6 cm e 8 cm. Nessas condições, a área do círculo formado por essa circunferência, em cm<sup>2</sup>, é igual a',
     [F('25\\pi','2'),F('75\\pi','2'),'\\(30\\pi\\)','\\(50\\pi\\)','\\(25\\pi\\)'],[1,2,3,4,5],'alternativas (frações com π, desenhadas no PDF) lidas no recorte; gabarito E conferido pela conta (diâmetro 10, área 25π)')
full(L,'P7187-Q019','Considere a matriz quadrada \\(A=(a_{ij})_{2\\times 2}\\), de ordem 2, tal que\n\n'
     '\\[a_{ij}=\\begin{cases}\\cos^2(i\\pi)+\\operatorname{sen}^2(j\\pi), & \\text{se } i=j\\\\ f(i,j), & \\text{se } i\\neq j\\end{cases}\\]\n\n'
     'para todo \\(i,j\\in\\{1,2\\}\\).\n\nSeja \\(f(i,j)=5|i-j|\\), em que \\(|x|\\) significa o valor absoluto de x.\n\nSendo \\(B=3A^{-1}\\), o determinante da matriz B vale',
     ['\\(-\\frac{3}{8}\\)','\\(1\\)','\\(-\\frac{8}{3}\\)','\\(\\frac{3}{8}\\)','\\(\\frac{8}{3}\\)'],[1,2,3,4,5],'definição da matriz e alternativas (desenhadas no PDF) lidas no recorte; gabarito A conferido pela conta (det A=−24, det B=9/(−24)=−3/8)')
full(L,'P7187-Q057','A figura mostra duas lentes delgadas, A e B, posicionadas paralelamente, de modo que seus eixos principais coincidam.\n\n{{img:1}}\n\n'
     'Um feixe de luz monocromática que incide na lente A, paralelamente ao eixo principal da lente, emerge na face oposta e se concentra no ponto P, que dista 2d do centro óptico da lente A e d do centro óptico da lente B. '
     'Em seguida, o feixe incide na lente B, emergindo na face oposta e se concentrando no ponto Q, distante d do centro óptico desta lente. A relação entre a distância focal da lente B e a distância focal da lente A, \\(\\frac{f_B}{f_A}\\), é',
     ['\\(1\\)','\\(4\\)','\\(\\frac{1}{2}\\)','\\(2\\)','\\(\\frac{1}{4}\\)'],[2,3,4],'fração f_B/f_A e alternativas desenhadas lidas no recorte (a figura das lentes, imagem 1, fica); gabarito E conferido pela conta (f_A=2d, f_B=d/2)')
full(L,'P7187-Q059','Duas esferas metálicas idênticas, A e B, são boas condutoras e estão eletrizadas com cargas elétricas Q<sub>A</sub> = +q e Q<sub>B</sub> = –q. As esferas distam R uma da outra e a força eletrostática entre elas tem intensidade igual a F. '
     'As esferas são colocadas em contato e, em seguida, são retornadas à posição inicial. Considerando que a troca de cargas se deu apenas entre as esferas e até o equilíbrio eletrostático, a intensidade da força eletrostática entre as esferas nessa segunda situação é',
     ['\\(\\frac{F}{2}\\)','F','\\(\\frac{3}{2}F\\)','nula','2F'],[1,2,3,4],'alternativas (frações, desenhadas no PDF) lidas no recorte; gabarito D (nula) conferido pela conta')
subs(L,'P7187-Q028',[('hiperoxi-genada','hiperoxigenada')],'hífen de quebra de linha (hiperoxigenada)')
marca(L,'P7187-Q030','conferido no recorte: "Brasil, divisão regional" é o título do mapa e "(Paulo R. Fitz. Cartografia básica, 2008.)" sua fonte; nada a mudar')
print('ok')
# ---- hífens de quebra de linha que o extrator deixou em textos-base já prontos
def texto_sub(o,a,b,motivo):
    c,e=ent(o); e.setdefault('texto_sub',[]).append([a,b]); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo; grava(c)
for o in ('P7179-Q007','P7179-Q008'): texto_sub(o,'conti-nuador','continuador','hífen de quebra de linha (continuador)')
for n in (4,5,6,7): texto_sub(f'P7187-Q00{n}','acor-davam','acordavam','hífen de quebra de linha (acordavam)')
for n in (8,9,10): texto_sub(f'P7187-Q{n:03d}','exibicio-nistas','exibicionistas','hífen de quebra de linha (exibicionistas)')

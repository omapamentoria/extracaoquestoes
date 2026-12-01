# UNICEUB Medicina (provas objetivas P7380, P7382, P7384, P7386, P7388): correções do mutirão.
# Rodar ANTES do roda_lote.py --lote uniceub (sem --reextrai). Recomeça correcoes/uniceub.json do zero.
import json,os,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
R='/home/user/extracaoquestoes'; L='uniceub'; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/uniceub.json'
json.dump({},open(CF,'w'))
def fr(a,b): return '\\(\\dfrac{%s}{%s}\\)'%(a,b)
def load(): return json.load(open(CF))
def save(c): json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
IMG=R+'/_banco/questoes/UniCEUB'

# ---------- Questão 54 (a última de cada prova): a proposta de REDAÇÃO (textos 1-3 e fontes) veio colada na questão; sai.
def q54(o,pid_alt_regex=True,extra_st=None):
    c=load(); e=c.get(o,{})
    e['motivo']='a proposta de redação (REDAÇÃO, textos 1 a 3, fontes e título) veio depois da alternativa E e as fontes dela no começo/meio do enunciado; retirada (redação não é questão objetiva); conferido no recorte'
    e['fontes']=[]; e['apos_alternativas']=''
    e.setdefault('statement_sub',[]).append(extra_st or [r'(?s)\A(?:\{\{fonte:\d+\}\}\s*)+',''])
    e.setdefault('alt_sub',{})['E']=[r'(?s)\s*\*\*(?i:redação)\*\*\s*\Z','']
    c[o]=e; save(c)
q54('P7380-Q054'); q54('P7384-Q054'); q54('P7386-Q054')
q54('P7388-Q054',extra_st=[r'(?s)(?:\n\n\{\{fonte:\d+\}\})+(?=\n\nSabendo que a área)',''])
# P7382-Q054: lido no recorte (as raízes quadradas desenhadas e os índices das circunferências tinham se perdido)
full(L,'P7382-Q054','No plano, a circunferência λ<sub>B</sub> é tangente às circunferências λ<sub>A</sub> e λ<sub>C</sub>, sendo o raio dessas três circunferências igual a 2 cm. A circunferência λ<sub>D</sub> é tangente às circunferências λ<sub>A</sub> e λ<sub>C</sub>, e a distância entre os centros das circunferências λ<sub>B</sub> e λ<sub>D</sub> é 6 cm. Os centros dessas quatro circunferências determinam o quadrilátero ABCD, e a diagonal AC do quadrilátero ABCD é tangente à circunferência λ<sub>B</sub>, conforme mostra a figura a seguir.\n\n{{img:1}}\n\nO raio da circunferência λ<sub>D</sub> mede',
     ['\\(4(\\sqrt{3}-1)\\) cm','\\(2(\\sqrt{7}-1)\\) cm','\\(2(4-\\sqrt{6})\\) cm','\\(2(3-\\sqrt{3})\\) cm','\\(4(\\sqrt{7}-2)\\) cm'],None,
     'enunciado (índices A, B, C, D das circunferências misturados no texto) e alternativas (raízes desenhadas) lidos no recorte; a proposta de redação (depois da alternativa E) retirada')
c=load(); c['P7382-Q054'].update({'fontes':[],'apos_alternativas':''}); save(c)

# ---------- Q1 das provas 2025.1 e 2026.2: o texto-base das questões seguintes veio depois da alternativa E
move_base(L,'P7380-Q001')
move_base(L,'P7386-Q001')
# a fonte do romance (fontes da Q1) é do texto-base, não da tirinha: sai da Q1 e vai para o fim do texto-base das Q2-4 / Q2-6
c=load()
FONTE={'P7380':['(*Úrsula*, 2018.) <sup>1</sup> embalde: em vão.'],'P7386':['(*O Karaíba: Uma história do pré-Brasil*, 2018.)']}
for q1,alvos in (('P7380-Q001',(2,3,4)),('P7386-Q001',(2,3,4,5,6))):
    pid=q1.split('-')[0]
    c[q1]['fontes_mover']=True
    c[q1].setdefault('statement_sub',[]).append([r'\n\n\{\{fonte:1\}\}',''])
    for n in alvos:
        e=c[f'{pid}-Q00{n}']; b=e['statement_sub'][0][1]; assert b.endswith('\n\n')
        e['statement_sub'][0][1]=b[:-2]+'\n\n{{fonte:1}}\n\n'
        e['fontes']=FONTE[pid]
    c[q1]['fontes']=[]; c[q1].pop('fontes_mover')
save(c)
# Q43 (freezer): o texto-base tem o símbolo de vetor F desenhado (T5_img1); mesma troca da Q42
c=load(); c['P7380-Q043']={'motivo':'texto-base do freezer: o vetor F (imagem pequena solta no meio da frase) trocado por KaTeX, como na Q42','statement_sub':[[r'\n\n\{\{img:1\}\}\n\n(?=aplicando-se uma força ao puxador)',' ']],'remove_imagens':[1]}
c['P7380-Q043']['statement_sub'].append([r'aplicando-se uma força ao puxador','aplicando-se uma força \\(\\vec{F}\\) ao puxador']); save(c)
# ---------- P7382-Q012: o texto da tirinha Garfield (Q13 e 14) veio junto; imagem 2 é a tirinha
full(L,'P7382-Q012','Leia a frase da apresentadora de televisão Oprah Winfrey.\n\n{{img:1}}\n\n(https://scrolldroll.com)\n\nDe acordo com Oprah Winfrey, deve-se:',
     ['ignorar as feridas e focar no futuro.','transformar as feridas em sabedoria.','reconhecer a inevitabilidade dos conflitos.','buscar incessantemente a sabedoria.','evitar conflitos e agir com sabedoria.'],[2],
     'a tirinha Garfield (texto-base das questões 13 e 14, coluna da direita) e o cabeçalho dela estavam misturados à questão 12; retirados e levados às questões 13 e 14; conferido no recorte')
c=load(); c['P7382-Q012']['fontes']=[];
GARF=IMG+'/2025/P7382/img/Q012_img2.png'
CAB='Leia a tirinha do cartunista Jim Davis para responder às questões **13** e **14**.\n\n{{imgx:1}}\n\n(*Garfield at large*, 2012. Adaptado.)\n\n'
for n in (13,14):
    c[f'P7382-Q0{n}']={'motivo':'texto-base (tirinha Garfield, que o extrator ligou à Q12) posto no começo da questão','statement_sub':[[r'\A',CAB]],'imagens_extra':[GARF]}
save(c)

# ---------- fórmulas, tabelas e figuras lidas no recorte
full(L,'P7380-Q035','Analise a tabela em que são apresentadas quatro misturas com os respectivos processos de separação a que foram submetidas.\n\n| Misturas | Processos de separação |\n|---|---|\n| 1. Água e acetona | Destilação fracionada |\n| 2. Água e óleo de cozinha | Decantação |\n| 3. Areia e sal de cozinha | Flotação |\n| 4. Ferro e alumínio | Separação magnética |\n\nLevando-se em conta as misturas apresentadas na tabela, os processos corretos de separação foram empregados somente nas misturas',None,[1],'tabela (linhas 1 e 4 tinham ficado dentro da imagem e as 2 e 3 soltas) transcrita do recorte; imagem retirada')
marca(L,'P7380-Q018','conferido no recorte: tabela "Desembarque de africanos escravizados no Brasil" mantida como imagem (conferida); nada a mudar')
marca(L,'P7380-Q036','conferido no recorte: estrutura da penicilina G (figura) e legenda "penicilina G"; nada a mudar')
full(L,'P7380-Q042','Leia o texto para responder às questões **42** e **43**.\n\nUm estabelecimento adquire um freezer novo, que possui uma porta de massa desprezível e abertura horizontal, cujas dimensões estão apresentadas na figura 1. O freezer é ligado pela primeira vez, estando o ar em seu interior nas mesmas condições do ambiente do estabelecimento: 27 ºC a 1,00 × 10<sup>5</sup> Pa. Alguns minutos após ter sido ligado e hermeticamente fechado, o freezer é aberto pela primeira vez aplicando-se uma força \\(\\vec{F}\\) ao puxador da porta, perpendicularmente à superfície da mesma, conforme a figura 2.\n\n{{img:2}}\n\n{{img:3}}\n\nA aplicação da força foi necessária, pois, devido à queda de temperatura do ar no interior do freezer, sua pressão havia atingido o valor de 0,99 × 10<sup>5</sup> Pa.\n\nSabendo que a diferença de pressão, ΔP, entre o ambiente do estabelecimento e o interior do freezer é responsável por uma força \\(\\vec{F}_P\\) (= ΔP × A), aplicada ao centro da porta, e desconsiderando quaisquer outros efeitos, o valor mínimo de \\(\\vec{F}\\) para que a porta possa ser aberta deve ser de',None,[1,4],'símbolos de vetor (F⃗, F⃗P) desenhados no meio do texto transcritos em KaTeX; as figuras 1 e 2 mantidas; lido no recorte')
full(L,'P7380-Q051','Considere que dois números possuem dois algarismos em comum se dois algarismos de um número também são algarismos do outro número. Por exemplo, 13 e 31 são números com dois algarismos em comum. Considere que dois números possuem um algarismo em comum se apenas um dos algarismos de um número também for algarismo do outro número. Por exemplo, 23 e 31 são números com um algarismo em comum. Alfredo escolheu, de maneira aleatória, um número do conjunto {13, 17, 19, 23}. Marcelo escolheu, de maneira aleatória, um número do conjunto {31, 37, 41, 43, 47}.\n\nQual a probabilidade de os números escolhidos por esses garotos terem um algarismo em comum?',[fr(1,3),fr(3,4),fr(4,5),fr(2,3),fr(3,5)],[1,2,3,4,5],'alternativas (frações desenhadas) lidas no recorte; conferido: 12 pares de 20 = 3/5')
# Q053: a malha quadriculada virou tabela vazia; figura recortada da página
c=load(); c['P7380-Q053']={'motivo':'a malha quadriculada com a planificação (figura) tinha virado uma tabela vazia; trocada pelo recorte da figura na página 17','statement_sub':[[r'(?s)\n\n\|.*\|\n\n(?=O volume desse prisma)','\n\n{{imgx:1}}\n\n']],'imagens_extra':[IMG+'/2025/P7380/img/X_Q053_fig.png']}; save(c)
ed(L,'P7380-Q002',[('sobrevalo-rizar','sobrevalorizar')],motivo='hífen de quebra de linha')
ed(L,'P7380-Q031',[('colecistec-tomia','colecistectomia')],motivo='hífen de quebra de linha')

# ---------- 2025.2 (P7382)
marca(L,'P7382-Q023','conferido no recorte: climogramas (figura) e "(https://pt.climate-data.org)" é a fonte da figura; nada a mudar')
full(L,'P7382-Q028','A tabela a seguir mostra as informações nutricionais encontradas em uma embalagem de leite de vaca comercializado por uma empresa de laticínios.\n\n| Porção: 200 ml (1 copo) | | | |\n|---|---|---|---|\n| Valor energético (kcal) | 61 | Proteínas (g) | 6 |\n| Carboidratos (g) | 9,3 | Gorduras totais (g) | 0 |\n| Açúcares totais (g) | 9,3 | Gorduras saturadas (g) | 0 |\n| Açúcares adicionados (g) | 0 | Gorduras trans (g) | 0 |\n| Lactose (g) | 0 | Fibras alimentares (g) | 0 |\n| Glicose (g) | 4,7 | Sódio (mg) | 130 |\n| Galactose (g) | 4,7 | Cálcio (mg) | 210 |\n\nEssas informações nutricionais na embalagem permitem concluir que, no processamento industrial desse leite, houve',None,[1],'tabela cortada na imagem e com restos soltos no texto; transcrita do recorte; imagem retirada')
marca(L,'P7382-Q036','conferido no recorte: tabela de potenciais-padrão (semirreações com setas e valores) mantida como imagem; nada a mudar')
ed(L,'P7382-Q040',alts=['\\(K_c = \\dfrac{[\\mathrm{Ni(CO)_4}]}{[\\mathrm{CO}]^4\\cdot[\\mathrm{Ni}]}\\)','\\(K_c = [\\mathrm{Ni(CO)_4}]\\cdot[\\mathrm{CO}]^4\\)','\\(K_c = \\dfrac{[\\mathrm{Ni(CO)_4}]}{[\\mathrm{CO}]^4}\\)','\\(K_c = \\dfrac{[\\mathrm{CO}]}{[\\mathrm{Ni(CO)_4}]}\\)','\\(K_c = [\\mathrm{Ni}]\\)'],motivo='alternativas (Kc com frações e símbolos desenhados) lidas no recorte')
ed(L,'P7382-Q046',[('desliza-da','deslizada')],motivo='hífen de quebra de linha; figura conferida')
ed(L,'P7382-Q049',[('pre-miará','premiará')],motivo='hífen de quebra de linha')

# ---------- 2026.1 (P7384)
ed(L,'P7384-Q019',[('cons-titucionalistas','constitucionalistas')],motivo='hífen de quebra de linha')
ed(L,'P7384-Q021',[('Cabede-lo','Cabedelo')],motivo='hífen de quebra de linha (cidade de Cabedelo, PB)')
TAB='| Primeira base | Segunda base: U | C | A | G | Terceira base |\n|---|---|---|---|---|---|\n'
def lin(p,t,v): return f'| {p} | '+' | '.join(v)+f' | {t} |\n'
rows=[('U','U',['Fen','Ser','Tir','Cis']),('','C',['Fen','Ser','Tir','Cis']),('','A',['Leu','Ser','Parada','Parada']),('','G',['Leu','Ser','Parada','Trp']),
 ('C','U',['Leu','Pro','His','Arg']),('','C',['Leu','Pro','His','Arg']),('','A',['Leu','Pro','Gln','Arg']),('','G',['Leu','Pro','Gln','Arg']),
 ('A','U',['Ile','Tre','Asn','Ser']),('','C',['Ile','Tre','Asn','Ser']),('','A',['Ile','Tre','Lis','Arg']),('','G',['Met','Tre','Lis','Arg']),
 ('G','U',['Val','Ala','Asp','Gli']),('','C',['Val','Ala','Asp','Gli']),('','A',['Val','Ala','Glu','Gli']),('','G',['Val','Ala','Glu','Gli'])]
TAB=TAB.replace('Segunda base: U | C | A | G','U | C | A | G')+''.join(lin(*r) for r in rows)
full(L,'P7384-Q028','A figura mostra a sequência de bases nitrogenadas dos íntrons e éxons que compõem a fita molde de um gene, enquanto a tabela apresenta o código genético com as correspondências estabelecidas entre os códons e os respectivos aminoácidos.\n\nFigura\n\n{{img:1}}\n\nTabela (segunda base nas colunas U, C, A e G)\n\n'+TAB+'\nA sequência de aminoácidos que compõe a proteína expressa por esse gene é:',None,None,'a tabela do código genético (códons × aminoácidos) não tinha sido extraída; transcrita do recorte (linhas conferidas); figura das bases (éxon/íntron) mantida como imagem')
full(L,'P7384-Q033','Ao longo da evolução biológica, uma espécie ancestral pode originar duas novas espécies, com características e adaptações relacionadas a ambientes distintos daquele em que o ancestral viveu. O surgimento de novas espécies por alopatria decorre de fenômenos naturais físicos e biológicos que constam na seguinte tabela:\n\n| Letras | Fenômenos naturais |\n|---|---|\n| K | Interrupção do fluxo gênico. |\n| L | Isolamento reprodutivo entre os grupos. |\n| M | Mutações genéticas aleatórias em cada grupo. |\n| N | Isolamento geográfico de grupos da mesma espécie. |\n| O | Seleção natural de novos fenótipos. |\n\nAs letras que representam a ordem cronológica em que esses fenômenos naturais ocorrem ao longo da especiação alopátrica são:',None,[1,2],'tabela com linhas fora do lugar (L, M, O em imagens) transcrita inteira do recorte; hífen de quebra de linha (alopa-tria) corrigido')
full(L,'P7384-Q040','O sulfato de amônio, (NH<sub>4</sub>)<sub>2</sub>SO<sub>4</sub>, é um composto comumente presente na composição de fertilizantes químicos. Bastante solúvel em água, pode ser transportado pela chuva, agravando a contaminação de rios, lagos e do lençol freático. O sulfato de amônio é formado pela reação entre o ácido sulfúrico (H<sub>2</sub>SO<sub>4</sub>), um ácido forte, e o hidróxido de amônio (NH<sub>4</sub>OH), uma base fraca. Essas substâncias apresentam diferentes níveis de reatividade e impactos ambientais, e por isso é fundamental compreender suas características para avaliar de maneira mais precisa a origem e os efeitos do sulfato de amônio.\n\nSegundo as informações apresentadas no texto, o sulfato de amônio modifica o pH da água porque',
     ['o íon sulfato (SO<sub>4</sub><sup>2–</sup>) presente nesse composto hidrolisa, produzindo um ácido fraco.','leva à formação de base forte e elevação no pH.','diminui a concentração de íons H<sup>+</sup>.','o íon amônio (NH<sub>4</sub><sup>+</sup>) presente nesse composto sofre hidrólise, reduzindo o pH.','os íons presentes nesse composto hidrolisam, neutralizando o pH.'],[1,2],'os íons SO4 2– e NH4 + (desenhados) tinham caído para fora do lugar (alternativas A e D embaralhadas com o enunciado); lido no recorte')
full(L,'P7384-Q050','Uma escada de 10 m de comprimento está encostada em uma parede vertical formando um ângulo de 60º com o chão.\n\n{{img:1}}\n\nSe o pé dessa escada escorregar até o ângulo formado com o chão passar a ser de 30º, o topo dessa escada terá escorregado',
     ['\\(5(\\sqrt{3}+1)\\) m','\\(5\\sqrt{3}-1\\) m','\\(5(\\sqrt{3}-1)\\) m','\\(5\\sqrt{3}+1\\) m','\\(5\\sqrt{3}-2\\) m'],[2,3,4,5,6],'alternativas (raízes desenhadas) lidas no recorte; conferido: 10·sen60° − 10·sen30° = 5(√3 − 1)')
full(L,'P7384-Q052','Um professor de matemática empilha 64 cubos brancos idênticos do tipo C<sub>1</sub>, formando assim o cubo C<sub>2</sub>, conforme mostra a figura. Todas faces do cubo C<sub>2</sub> serão pintadas na cor azul. Posteriormente o cubo C<sub>2</sub> será desmontado e todos os cubos menores serão colocados em uma urna.\n\n{{img:1}}\n\nNessas condições, a probabilidade de se sortear aleatoriamente um cubo que tenha pelo menos quatro faces da mesma cor é:',
     [fr(31,32),fr(29,32),fr(15,16),fr(27,32),fr(7,8)],[2,3,4,5,6],'alternativas (frações desenhadas) lidas no recorte; conferido: 56 de 64 cubos = 7/8')

# ---------- 2026.2 (P7386)
marca(L,'P7386-Q018','conferido no recorte: tabela de produção e lucros do café mantida como imagem; nada a mudar')
marca(L,'P7386-Q021','conferido no recorte: gráfico do Censo 2022 e fonte "(https://censo2022.ibge.gov.br)"; nada a mudar')
ed(L,'P7386-Q027',[('paraple-gia','paraplegia')],motivo='hífen de quebra de linha')
ed(L,'P7386-Q029',[('cons-taram','constataram')],motivo='hífen de quebra de linha')
marca(L,'P7386-Q033','conferido no recorte: quadro (Brotos laterais × Plantas 1, 2 e 3) igual à página; nada a mudar')
ed(L,'P7386-Q042',[('hidros-táticos','hidrostáticos')],motivo='hífen de quebra de linha; figura conferida')

# ---------- 2027.1 (P7388)
ed(L,'P7388-Q016',[('cor-pulento','corpulento')],motivo='hífen de quebra de linha')
marca(L,'P7388-Q018','conferido no recorte: gravura "Join, or Die" (Benjamin Franklin, 1754) e fonte "(https://tile.loc.gov)"; nada a mudar')
ed(L,'P7388-Q022',[('na-talistas','natalistas')],motivo='hífen de quebra de linha; pirâmide etária (figura) conferida')

# ---------- hífens de quebra de linha que o extrator deixou (conferidos no texto do PDF)
c=load()
def ts(o,pares,mot):
    e=c.setdefault(o,{}); e.setdefault('texto_sub',[]).extend(pares); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+mot
J=r'(?<=[a-zà-ú])-\*\s\*(?=[a-zà-ú])'
for n in (2,3,4): ts(f'P7380-Q00{n}',[[J,''],[r'(?<=\S)\*\s\*(?=\S)',' ']],'hífens de quebra de linha do trecho de Úrsula (incom-preensível etc.) juntados; linhas do trecho unidas')
ts('P7382-Q022',[[J,'']],'hífen de quebra de linha (globali-zação)')
for o in ('P7382-Q039','P7388-Q002','P7388-Q034','P7388-Q050'): ts(o,[[r'(?<=[a-zà-ú])-\n\n(?=[a-zà-ú])','']],'hífen de quebra de linha (palavra partida entre parágrafos)')
save(c)
print('ok')

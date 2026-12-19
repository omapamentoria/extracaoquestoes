import os,sys,json,subprocess
os.environ['CORR_FILE']='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_unicamp.json'
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
sys.path.insert(0,'/tmp/claude-0/s/304092147065/scratchpad')
from mutirao_util import *
from pdfs import pdf
from PIL import Image
L='oficiais_outras_unicamp'; R='/home/user/extracaoquestoes'
IMG=R+'/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_unicamp_img'
def crop_pdf(o,page,box,nome,dpi=200):
    k=dpi/130; x0,y0,x1,y1=[int(v*k) for v in box]; p=f'{IMG}/{o}_{nome}'
    subprocess.run(['pdftoppm','-r',str(dpi),'-png','-f',str(page),'-l',str(page),'-x',str(x0),'-y',str(y0),'-W',str(x1-x0),'-H',str(y1-y0),'-singlefile',pdf(o.split('-')[0]),p],check=True)
    return p+'.png'
def upd(o,**kw):
    f=os.environ['CORR_FILE']; c=json.load(open(f)); e=c.get(o,{})
    for k,v in kw.items(): e[k]=v
    c[o]=e; json.dump(c,open(f,'w'),ensure_ascii=False,indent=1)
def quest(o,stmt,alts,remove=None,extra=None,motivo=''):
    full(L,o,stmt,None,remove,motivo,extra)
    upd(o,alternativas_lista=[[l,t] for l,t in zip('ABCD',alts)],apos_alternativas='')

# --- marcadas
marca(L,'P2102-Q004','conferido no recorte: tabela (grupos I–IV × tipos A–D) está na imagem 1, texto e alternativas batem')
marca(L,'P2116-Q008','conferido no recorte: enunciado e os quatro sistemas (A–D) batem com a página')
marca(L,'P2116-Q010','conferido no recorte: figuras 1–4, (6!/4!3!), (5!/4!3!), (4/3)^5, (4/3)^6 batem')
marca(L,'P2116-Q014','conferido no recorte: texto-base das questões 13–15 e as duas figuras (maior afastamento/aproximação) estão corretos; fórmula de Kepler e alternativas batem')
marca(L,'P2116-Q015','conferido no recorte: enunciado, figura com 120º e as quatro raízes batem; o recorte da figura está limpo (sem resto de radical)')
marca(L,'P2116-Q024','conferido no recorte: o texto "Massas molares em g mol-1: H=1 e O=16" aparece depois das alternativas na página e é desta questão')
marca(L,'P2116-Q032','conferido no recorte: "misturavam-se" é hífen de ênclise (correto); textos e alternativas batem')
marca(L,'P2140-Q008','conferido no recorte: "(Em http://www.mosesschwartz.com/images/che_original.jpg.)" é a legenda da figura; alternativas batem')

# --- P2102-Q008: sobra da Q7 (alt D e apos_alternativas) -> a Q7 vai por transcrição
subs(L,'P2102-Q008',[(' **QUESTÃO 7**','')],'cabeçalho "QUESTÃO 7" grudado na alternativa D tirado')
descarta_apos(L,'P2102-Q008','texto e alternativas da Questão 7 (que o extrator não achou) saem da Q8; a Q7 entra por transcrição à mão')
marca(L,'P2102-Q008','conferido no recorte: gráficos A, B e C na imagem 1; enunciado e alternativas batem')

# --- P2102-Q020 / Q028: raízes
ed(L,'P2102-Q020',alts=[None,None,r'\(36\sqrt{3}\) km/h.',r'\(\dfrac{144}{\sqrt{3}}\) km/h.'],motivo='raízes quadradas das alternativas C e D lidas no recorte: 36√3 e 144/√3; figura e texto conferidos')
ed(L,'P2102-Q028',alts=[None,r'\(500\sqrt{5}\) m.',r'\(1000\sqrt{2}\) m.',r'\(500+500\sqrt{2}\) m.'],motivo='raízes quadradas das alternativas lidas no recorte: 500√5, 1000√2, 500+500√2; mapa conferido (catedral (1,1), prefeitura (3,1), câmara (5,3))')

# --- P2102-Q030: gráfico recortado só com o gráfico + alternativas digitadas
g=crop_pdf('P2102-Q030',13,(70,262,490,497),'graf')
quest('P2102-Q030','Em uma xícara que já contém certa quantidade de açúcar, despeja-se café. A curva abaixo representa a função exponencial \\(M(t)\\), que fornece a quantidade de açúcar não dissolvido (em gramas), \\(t\\) minutos após o café ser despejado. Pelo gráfico, podemos concluir que\n\n{{imgx:1}}',
 [r'\(M(t)=2^{\left(4-\frac{t}{75}\right)}\).',r'\(M(t)=2^{\left(4-\frac{t}{50}\right)}\).',r'\(M(t)=2^{\left(5-\frac{t}{50}\right)}\).',r'\(M(t)=2^{\left(5-\frac{t}{150}\right)}\).'],
 remove=[1],extra=[g],motivo='alternativas (fórmulas) digitadas lendo a página; a imagem extraída misturava o gráfico com a figura da questão 31 e cortava o eixo: refeito recorte só do gráfico, nítido, da página 13')

# --- P2140
quest('P2140-Q033','As máquinas cortadeiras e colheitadeiras de cana-de-açúcar podem substituir dezenas de trabalhadores rurais, o que pode alterar de forma significativa a relação de trabalho nas lavouras de cana-de-açúcar. A pá cortadeira da máquina ilustrada na figura abaixo gira em movimento circular uniforme a uma frequência de 300 rpm. A velocidade de um ponto extremo **P** da pá vale\n\n(Considere \\(\\pi\\approx 3\\).)\n\n{{img:2}}',
 ['9 m/s.','15 m/s.','18 m/s.','60 m/s.'],remove=[1],motivo='texto "(Considere π≈3.)" completado (a imagem 1 era só ".)"); figura da pá (R = 60 cm) mantida; alternativas conferidas')
quest('P2140-Q040','Um caixa eletrônico de certo banco dispõe apenas de cédulas de 20 e 50 reais. No caso de um saque de 400 reais, a probabilidade do número de cédulas entregues ser ímpar é igual a',
 [r'\(1/4\).',r'\(2/5\).',r'\(2/3\).',r'\(3/5\).'],remove=[1,2,3,4],motivo='alternativas (frações em imagens pequenas) digitadas lendo o recorte')
im=Image.open(R+'/_banco/questoes/UNICAMP/2014/P2140/img/Q041_img1.png'); p=IMG+'/P2140-Q041_graf.png'; im.crop((0,0,im.size[0],860)).convert('RGB').save(p)
quest('P2140-Q041','Considere as funções \\(f\\) e \\(g\\), cujos gráficos estão representados na figura abaixo.\n\n{{imgx:1}}\n\nO valor de \\(f(g(1))-g(f(1))\\) é igual a',
 [r'\(0\).',r'\(-1\).',r'\(2\).',r'\(1\).'],remove=[1],extra=[p],motivo='a imagem 1 trazia a frase "O valor de f(g(1))−g(f(1)) é igual a" dentro dela: recortado só o gráfico e frase e alternativas digitadas em KaTeX')
quest('P2140-Q042','Seja \\(x\\) real tal que \\(\\cos x=\\tan x\\). O valor de \\(\\operatorname{sen} x\\) é',
 [r'\((\sqrt{3}-1)/2\).',r'\((1-\sqrt{3})/2\).',r'\((\sqrt{5}-1)/2\).',r'\((1-\sqrt{5})/2\).'],remove=[1,2],motivo='enunciado e alternativas (raízes) digitados lendo o recorte; conferido: cos x = tan x ⇒ sen²x + sen x − 1 = 0 ⇒ (√5−1)/2')
quest('P2140-Q044','No plano cartesiano, a reta de equação \\(2x-3y=12\\) intercepta os eixos coordenados nos pontos A e B. O ponto médio do segmento AB tem coordenadas',
 [r'\((4,\ 4/3)\).',r'\((3,\ 2)\).',r'\((4,\ -4/3)\).',r'\((3,\ -2)\).'],remove=[1,2,3,4,5],motivo='equação e alternativas digitadas lendo o recorte')
quest('P2140-Q046','O gráfico abaixo exibe a curva de potencial biótico \\(q(t)\\) para uma população de microorganismos, ao longo do tempo \\(t\\).\n\n{{img:2}}\n\nSendo \\(a\\) e \\(b\\) constantes reais, a função que pode representar esse potencial é',
 [r'\(q(t)=at+b\).',r'\(q(t)=a\,b^{t}\).',r'\(q(t)=at^{2}+bt\).',r'\(q(t)=a+\log_{b}t\).'],remove=[1,3,4,5,6],motivo='fórmulas digitadas lendo o recorte; gráfico (img 2) mantido')
quest('P2140-Q047','O módulo do número complexo \\(z=i^{2014}-i^{1987}\\) é igual a',
 [r'\(\sqrt{2}\).',r'\(0\).',r'\(\sqrt{3}\).',r'\(1\).'],remove=[1],motivo='fórmula e alternativas digitadas lendo o recorte; conferido: z = −1 + i, |z| = √2')
quest('P2140-Q048','Considere a matriz \\(M=\\begin{pmatrix}1&a&1\\\\ b&1&a\\\\ 1&b&1\\end{pmatrix}\\), onde \\(a\\) e \\(b\\) são números reais distintos. Podemos afirmar que',
 ['a matriz \\(M\\) não é invertível.','o determinante de \\(M\\) é positivo.','o determinante de \\(M\\) é igual a \\(a^{2}-b^{2}\\).','a matriz \\(M\\) é igual à sua transposta.'],remove=[1,2,3,4],motivo='matriz e alternativas digitadas lendo o recorte; conferido: det M = (a−b)² > 0')

# --- Q7 não extraída (P2102): transcrição
tp=R+'/_banco/transcricoes/P2102.json'
J=json.load(open(tp)) if os.path.exists(tp) else {}
J.setdefault('_novas',{})['7']={"modelo":6,"enunciado":"Considere um indivíduo heterozigoto para três genes. Os alelos dominantes A e B estão no mesmo cromossomo. O gene C tem segregação independente dos outros dois genes. Se não houver *crossing-over* durante a meiose, a frequência esperada de gametas com genótipo abc produzidos por esse indivíduo é de",
 "alternativas":{"A":"1/2.","B":"1/4.","C":"1/6.","D":"1/8."},"fontes":[],"apos_alternativas":"","imagens":[],"gabarito":"B","nota":"transcrita à mão (página 6, coluna direita); gabarito B do gabarito oficial 2011, provas Q e Z, bate com o cálculo (1/2 × 1/2 = 1/4)"}
json.dump(J,open(tp,'w'),ensure_ascii=False,indent=1)

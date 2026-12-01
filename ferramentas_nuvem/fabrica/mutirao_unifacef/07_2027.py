# UNIFACEF 2027 (P7397): fórmulas, tabela, infográfico das Q79–80 e redação (rodar depois do 03)
import json,sys,re
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
from mutirao_util import _estado,_grava,_carrega
L='unifacef'; R='/home/user/extracaoquestoes'
def fr(a,b): return '\\(\\frac{%s}{%s}\\)'%(a,b)
full(L,'P7397-Q004','Um produto foi comprado por R$ 8 000,00 e sabe-se que o seu valor é reduzido à metade a cada 20 meses. A função real que modela esta situação é \\(P(t)=8\\,000\\cdot\\left(\\frac{1}{2}\\right)^{\\frac{t}{20}}\\), em que t é o tempo de uso desse produto em meses e P(t) é o seu o valor em reais. Nessas condições, o número de meses para que o valor desse produto custe \\(\\frac{1}{8}\\) de seu valor inicial é',None,None,'a função (parênteses grandes e expoente, desenhados) lida no recorte da página')
full(L,'P7397-Q007','A tabela mostra os resultados obtidos na eleição para prefeito de uma determinada cidade.\n\n| Candidato A | 30% |\n|---|---|\n| Candidato B | 28% |\n| Candidato C | 22% |\n| Brancos | 15% |\n| Nulos | 5% |\n\nSelecionando aleatoriamente um eleitor dessa cidade, sabendo-se que ele não votou no primeiro colocado, a probabilidade de que ele tenha votado nulo é de:',None,[1],'a tabela (imagem cortada, com as porcentagens soltas no texto) transcrita do recorte da página')
marca(L,'P7397-Q035','conferido no recorte: palavra BRASIL e as 5 alternativas (imagens, espelhadas) estão na ordem certa; nada a mudar')
marca(L,'P7397-Q050','conferido no recorte: "(https://acervo.oglobo.globo.com)" é a fonte da charge; nada a mudar')
# Q78: o cabeçalho das Q79–80 e o texto do infográfico saem dela e vão para as Q79 e Q80
d,c,e=_estado(L,'P7397-Q078'); E=d['alternativas'][-1]['texto']
i=E.index(' Leia o texto e o infográfico')
cab=E[i+1:].strip(); apos=d['apos_alternativas'].strip()
corpo,fonte=apos.rsplit('\n\n',1)
bloco=cab+'\n\n'+corpo+'\n\n{{imgx:1}}\n\n'+fonte
e['alternativas']={**e.get('alternativas',{}),'E':E[:i]}; e['apos_alternativas']=''
e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'cabeçalho "Leia o texto e o infográfico… questões 79 e 80", o texto e o infográfico (que o extrator deixou depois da alternativa E) levados para as questões 79 e 80'
c['P7397-Q078']=e
img=R+'/_banco/questoes/UniFACEF/2027/P7397/img/X_info_atividades.png'
for a in ('P7397-Q079','P7397-Q080'):
    ea=c.get(a,{}); ea.setdefault('statement_sub',[]).insert(0,[r'\A',bloco.replace('\\','\\\\')+'\n\n']); ea['imagens_extra']=[img]
    ea['motivo']='texto-base e infográfico das questões 79 e 80 (vindos da questão 78) postos no começo; infográfico recortado da página 25'
    c[a]=ea
# Q80: a proposta de redação não é questão
e80=c['P7397-Q080']; E80=d80=json.load(open(f'{R}/_banco/pendentes/unifacef/P7397-Q080.json'))['alternativas'][-1]['texto']
e80['alternativas']={'E':re.sub(r'\s*\*\*[^*]*\*\*\s*$','',E80)}; e80['apos_alternativas']=''; e80['fontes']=[]
e80['statement_sub'].append([r'(?s)\A(\{\{fonte:\d+\}\}\n\n)+','']) if False else None
e80['statement_sub'].append([r'(\{\{fonte:\d+\}\}\n\n)+',''])
e80['motivo']+='; os 4 textos de apoio e a proposta de redação (depois da alternativa E) não fazem parte da questão e ficam de fora'
c['P7397-Q080']=e80
_grava(L,c)

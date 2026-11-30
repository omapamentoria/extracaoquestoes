# Textos-base que o extrator perdeu (o cabeçalho "Leia ... para responder às questões X a Y" estava no topo da página, em duas colunas,
# e o texto foi parar no apos_alternativas da questão anterior, na alternativa de outra questão ou sumiu). Texto copiado do PDF
# (camada de texto), hífens de quebra de linha desfeitos, e posto no começo de cada questão da faixa. Idempotente (o runner zera o JSON).
import sys,json; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *
def base(pid,faixa,texto,motivo,extra=None):
    for n in faixa:
        o=f'{pid}-Q{n:03d}'
        addst(o,motivo,[r'\A',texto+'\n\n'],**(extra or {}).get(n,{}))
MUR=("Leia o poema de Alberto de Oliveira para responder às questões de **01** a **03**.\n\n**O muro**\n\n"
"É um velho paredão, todo gretado<sup>1</sup>,  \nRoto<sup>2</sup> e negro, a que o tempo uma oferenda  \nDeixou num cacto em flor ensanguentado  \nE num pouco de musgo em cada fenda.\n\n"
"Serve há muito de encerro a uma vivenda<sup>3</sup>;  \nProtegê-la e guardá-la é seu cuidado;  \nTalvez consigo esta missão compreenda,  \nSempre em seu posto, firme e alevantado.\n\n"
"Horas mortas, a lua o véu desata,  \nE em cheio brilha; a solidão se estrela  \nToda de um vago cintilar de prata;\n\n"
"E o velho muro, alta a parede nua,  \nOlha em redor, espreita a sombra, e vela,  \nEntre os beijos e lágrimas da lua.\n\n"
"(*Parnasianismo*, 2006.)\n\n<sup>1</sup> gretado: rachado.  \n<sup>2</sup> roto: danificado.  \n<sup>3</sup> vivenda: pequena casa de campo.")
base('P7039',[1,2,3],MUR,'texto-base (poema "O muro", de Alberto de Oliveira) que o extrator perdeu, copiado da camada de texto do PDF e posto no começo da questão',
     {3:{'fontes':[]}})
q3=[x for x in json.load(open(pasta('P7039')+'/questoes.json')) if x['id']=='P7039-Q003'][0]
GAB=q3['apos_alternativas'].replace('tetraidroca-nabinol','tetraidrocanabinol')+"\n\n(*A maconha*, 2000. Adaptado.)\n\n<sup>1</sup> THC: substância encontrada nas plantas do gênero *Cannabis*, que inclui o cânhamo e a maconha."
base('P7039',[4,5,6],GAB,'texto-base (Fernando Gabeira, "A maconha") que ficou no fim da questão 3 (apos_alternativas) e foi posto no começo das questões 4–6; fonte e nota de rodapé (THC) que estavam na questão 3 foram junto',
     {})
addst('P7039-Q003','texto-base das questões 4–6 tirado do fim desta questão; fonte/nota (THC) da questão 3 pertencem ao texto das questões 4–6',[r'\{\{fonte:1\}\}\n\n',''],apos_alternativas='',fontes=[])
q7=[x for x in json.load(open(pasta('P7062')+'/questoes.json')) if x['id']=='P7062-Q007'][0]
SON=("Leia o soneto de Luís de Camões para responder às questões de **08** a **10**.\n\n"
"Qual tem a borboleta por costume,  \nque, enlevada<sup>1</sup> na luz da acesa vela,  \ndando vai voltas mil, até que nela  \nse queima agora, agora se consome,\n\n"
"tal eu correndo vou ao vivo lume  \ndesses olhos gentis, Aónia bela;  \ne abraso-me, por mais que com cautela  \nlivrar-me a parte racional presume.\n\n"
"Conheço o muito a que se atreve a vista,  \no quanto se levanta o pensamento,  \no como vou morrendo claramente;\n\n"
"porém, não quer Amor que lhe resista,  \nnem a minha alma o quer; que em tal tormento,  \nqual em glória maior, está contente.\n\n"
"(Luís de Camões. *Sonetos*, 1942.)\n\n<sup>1</sup> enlevada: atraída, fascinada.")
assert 'Qual tem a borboleta' in q7['apos_alternativas']
base('P7062',[8,9,10],SON,'texto-base (soneto de Camões) que ficou no fim da questão 7 (apos_alternativas), com versos separados em parágrafos; refeito com a métrica do soneto (4-4-3-3) e posto no começo das questões 8–10')
addst('P7062-Q007','texto-base das questões 8–10 tirado do fim desta questão; a fonte e a nota do soneto (Camões) saíram daqui',apos_alternativas='',fontes=[q7['fontes'][0]],
     )
addst('P7062-Q007','o segundo marcador de fonte ({{fonte:2}}, nota do soneto) saiu junto com o soneto',[r'\n\n\{\{fonte:2\}\}',''])
#
LAB=("Leia o soneto de Luís de Camões para responder às questões de **01** a **05**.\n\n"
"Sete anos de pastor Jacó servia  \nLabão, pai de Raquel, serrana<sup>1</sup> bela;  \nMas não servia ao pai, servia a ela,  \nE a ela só por prêmio pretendia.\n\n"
"Os dias, na esperança de um só dia,  \nPassava, contentando-se com vê-la;  \nPorém o pai, usando de cautela,  \nEm lugar de Raquel lhe dava Lia.\n\n"
"Vendo o triste pastor que com enganos  \nLhe fora assim negada a sua pastora,  \nComo se a não tivera merecida,\n\n"
"Começa de servir outros sete anos,  \nDizendo: — Mais servira, se não fora  \nPara tão longo amor tão curta a vida!\n\n"
"(*Lírica*, 1997.)\n\n<sup>1</sup> serrana: camponesa.")
base('P7086',[1,2,3,4,5],LAB,'texto-base (soneto de Camões) que o extrator perdeu (cabeçalho no topo da página); copiado da camada de texto do PDF, métrica 4-4-3-3, e posto no começo das questões 1–5')
q10=[x for x in json.load(open(pasta('P7067')+'/questoes.json')) if x['id']=='P7067-Q010'][0]
EN=[a for a in q10['alternativas'] if a['letra']=='B'][0]['texto']
assert EN.startswith('Leia o texto para responder às questões de **11** a **17**.')
EN=EN.strip().replace('{{img:2}}','').strip()+'\n\n'+q10['fontes'][1]
base('P7067',range(11,18),EN,'texto-base em inglês (Anthony Cuthbertson, 2023) que o extrator pôs dentro da alternativa B da questão 10; posto no começo das questões 11–17')

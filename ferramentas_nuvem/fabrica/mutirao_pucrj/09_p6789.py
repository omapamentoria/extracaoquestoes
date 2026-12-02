# PUC-RJ 2024 grupo 1 (P6789): só existe o PDF com gabarito (alternativa certa em destaque amarelo). O destaque contamina algumas figuras
# e quebra a leitura das alternativas marcadas. (1) amarelo -> branco nas figuras extraídas; (2) correções lidas no recorte;
# (3) questões idênticas às do grupo 3 (P6791) copiam o texto já conferido de lá.
import sys,os,json,re,glob
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
from fc import add
from PIL import Image
import numpy as np
R='/home/user/extracaoquestoes'; IMG=R+'/_banco/questoes/PUC-RJ/2024/P6789/img'
for f in glob.glob(IMG+'/*.png'):
    im=np.array(Image.open(f).convert('RGB')).astype(int); m=(im[:,:,0]>225)&(im[:,:,1]>225)&(im[:,:,0]-im[:,:,2]>25)
    if m.any(): im[m]=255; Image.fromarray(im.astype('uint8')).save(f)
# Q20: a imagem 1 (alternativa A) vinha com o rótulo "(A)": corta a faixa do rótulo
f=IMG+'/Q020_img1.png'; im=Image.open(f); w,h=im.size
if w==452: im.crop((72,0,w,h)).save(f)
from PIL import ImageOps
im=Image.open(f).convert('L'); ImageOps.autocontrast(im,cutoff=1).convert('RGB').save(f)   # traço amarelado do destaque vira preto
ALL="(?s)\\A.*\\Z"
def M(s): return '\\('+s+'\\)'
def lista(*t): return [[L,x] for L,x in zip('ABCDE',t)]
add('P6789-Q006',motivo='raiz e alternativas (uma com destaque) lidas no recorte; figura do loop mantida',
    statement_sub=[[ALL,"Uma partícula é lançada ao longo da horizontal na direção de um *loop* com uma velocidade inicial V<sub>0</sub>, como mostrado na Figura. Devido ao atrito com a pista, ao chegar no topo da trajetória, metade da energia mecânica foi dissipada na forma de calor.\n\n{{img:1}}\n\nSabendo-se que a partícula tem exatamente a energia necessária para não descolar do *loop* no ponto mais alto, a velocidade V<sub>0</sub> é dada por"]],
    alternativas_lista=lista('10 g R',M('\\sqrt{10\\,g\\,R}'),M('\\sqrt{5\\,g\\,R}'),'2 R/g','2 g/R'))
add('P6789-Q007',motivo='alternativas (uma com destaque) lidas no recorte; a imagem 1 era só o destaque amarelo: removida',remove_imagens=[1],
    statement_sub=[["(?s)\\n*\\{\\{img:1\\}\\}",""]] if False else [],alternativas_lista=lista('54','72','90','108','120'))
add('P6789-Q008',motivo='enunciado e alternativas lidos no recorte (linhas quebradas e destaque); a imagem 1 era só o destaque: removida',remove_imagens=[1],
    statement_sub=[[ALL,"Três partículas, que se movem sem atrito ao longo do eixo x horizontal, colidem entre si em sequência, de modo que, ao fim de cada colisão, as partículas grudam umas nas outras. As massas das partículas 1, 2 e 3 são, respectivamente: m<sub>1</sub> = 0,50 kg; m<sub>2</sub> = 0,50 kg; m<sub>3</sub> = 2,00 kg. As velocidades iniciais respectivas de tais partículas são: v<sub>1</sub> = 2,00 m/s; v<sub>2</sub> = 2,00 m/s; v<sub>3</sub> = 1,50 m/s. As colisões acontecem na seguinte ordem: primeiro 2 colide com 3; depois 1 colide com o conjunto {2,3}.\n\nA velocidade final, em m/s, do sistema grudado {1,2,3} será"]],
    alternativas_lista=lista('0,50','1,00','1,67','1,83','2,00'))
add('P6789-Q011',motivo='enunciado, quadro de dados (em texto) e alternativas lidos no recorte; a imagem 1 era só o destaque: removida',remove_imagens=[1],
    statement_sub=[[ALL,"Coloca-se 0,50 kg de gelo a uma temperatura desconhecida e 1,00 kg de água a 50 °C em um calorímetro perfeito.\n\nA temperatura inicial do gelo, em graus Celsius, para que, no equilíbrio, apenas haja água a 0 °C dentro do calorímetro é\n\nDado\n\ncalor específico da água: 1 cal/g °C\n\ncalor específico do gelo: 0,5 cal/g °C\n\ncalor latente de fusão do gelo: 80 cal/g"]],
    alternativas_lista=lista('0','–10','–20','–40','–50'))
add('P6789-Q012',motivo='enunciado, dado (em texto) e alternativas lidos no recorte; a imagem 1 era só o quadro do dado: removida',remove_imagens=[1],
    statement_sub=[[ALL,"Uma caixa cúbica de aresta 4,0 cm e massa 12,8 g está flutuando em um líquido, e 25% do seu volume encontra-se submerso.\n\nQual é a densidade do líquido, em g/cm<sup>3</sup>?\n\nDado\n\ng = 10 m/s<sup>2</sup>"]],
    alternativas_lista=lista('0,80','0,96','1,28','1,60','2,00'))
add('P6789-Q015',motivo='enunciado, quadro de dado (em texto) e alternativas lidos no recorte; a imagem 2 era só o quadro do dado: removida; figura mantida',remove_imagens=[2],
    statement_sub=[[ALL,"Uma lâmpada está no fundo de uma piscina de profundidade 2,0 m, a uma distância d da borda da piscina. Um rapaz vê a luz saindo da borda da piscina com um ângulo de mirada de 30<sup>o</sup> em relação à vertical (ver Figura).\n\n{{img:1}}\n\nQual é a posição d aproximada da lâmpada, em metros?\n\nDado\n\níndice de refração do ar = 1,0\n\níndice de refração da água 1,33 ≅ 4/3"]],
    alternativas_lista=lista('0,2','0,8','1,1','1,5','2,0'))
add('P6789-Q016',motivo='enunciado, quadro de dados (em texto) e alternativas lidos no recorte; a imagem 1 era só o quadro: removida',remove_imagens=[1],
    statement_sub=[[ALL,"O sulfato de bário (BaSO<sub>4</sub>) é um sal que é precipitado quando o cloreto de bário é reagido com ácido sulfúrico em meio aquoso, conforme a reação apresentada a seguir.\n\nBaCl<sub>2(aq)</sub> + H<sub>2</sub>SO<sub>4(aq)</sub> → 2HCl<sub>(aq)</sub> + BaSO<sub>4(s)</sub>\n\nConsiderando-se que a reação é completa, a massa mais próxima, em kg, de BaCl<sub>2</sub> necessária para reagir completamente com 10 L de uma solução de H<sub>2</sub>SO<sub>4</sub> comercial é de\n\nDado\n\nM(H<sub>2</sub>SO<sub>4</sub>) = 98 g mol<sup>-1</sup>\n\nM(BaCl<sub>2</sub>) = 208 g mol<sup>-1</sup>\n\nO H<sub>2</sub>SO<sub>4</sub> comercial contém 98% do ácido em massa e densidade igual a 1,8 g mL<sup>-1</sup>"]],
    alternativas_lista=lista('17,6','37,4','43,8','55,2','98,1'))
add('P6789-Q020',motivo='alternativas são estruturas desenhadas (imagens 1 a 5): destaque amarelo e rótulo (A) retirados da imagem 1; enunciado lido no recorte',
    statement_sub=[[ALL,"Qual o composto orgânico que apresenta maior basicidade em solução?"]],
    alternativas_lista=lista('{{img:1}}','{{img:2}}','{{img:3}}','{{img:4}}','{{img:5}}'))
add('P6789-Q021',motivo='enunciado e alternativas lidos no recorte; a imagem 2 era só o destaque: removida; estrutura mantida',remove_imagens=[2],
    statement_sub=[[ALL,"A linezolida, cuja estrutura é mostrada na Figura abaixo, é um antibiótico sintético da classe das oxazolidinonas utilizado no tratamento de infecções causadas por micro-organismos multirresistentes.\n\n{{img:1}}\n\nConsiderando-se a estrutura da linezolida, verifica-se que essa molécula possui"]],
    alternativas_lista=lista('15 carbonos','20 hidrogênios','as funções cetona e éter','as funções aldeído e álcool','pelo menos um carbono com hibridização sp'))
add('P6789-Q022',motivo='enunciado, reação, quadro de dados (em texto) e alternativas lidos no recorte; a imagem 1 era só o quadro: removida',remove_imagens=[1],
    statement_sub=[[ALL,"Antoine-Laurent Lavoisier é considerado o Pai da Química. Baseada em experimentação, a sua citação “*Na natureza nada é criado, nada é destruído, tudo é transformado*” resumiu os conceitos fundamentais da conservação da matéria e da energia.\n\nLevando-se em conta tais conceitos, realizou-se um experimento no qual foi utilizado um comprimido efervescente que, além do ácido ascórbico (vitamina C), continha também bicarbonato de sódio e outras substâncias. Esse comprimido de 10 g foi colocado em água, onde somente o bicarbonato de sódio reagiu completamente, produzindo gás CO<sub>2</sub>, conforme a reação apresentada a seguir.\n\nNaHCO<sub>3(s)</sub> + H<sub>3</sub>O<sup>+</sup><sub>(aq)</sub> → Na<sup>+</sup><sub>(aq)</sub> + 2H<sub>2</sub>O<sub>(ℓ)</sub> + CO<sub>2(g)</sub>\n\nTal experimento foi feito em balança, e a massa, inicialmente medida para a água e para o comprimido efervescente, diminuiu em 1,32 g após a liberação total do gás.\n\nConsiderando-se o que Lavoisier evidenciou, tem-se que a massa mais próxima, em g, de bicarbonato de sódio no comprimido era de\n\nDado\n\nM(NaHCO<sub>3</sub>) = 84 g mol<sup>-1</sup>\n\nM(CO<sub>2</sub>) = 44 g mol<sup>-1</sup>"]],
    alternativas_lista=lista('2,5','3,2','3,8','4,8','5,4'))
add('P6789-Q023',motivo='enunciado, equilíbrio e alternativas (expoentes) lidos no recorte; a imagem 1 era só o destaque: removida',remove_imagens=[1],
    statement_sub=[[ALL,"Um corante orgânico, de característica ácida, produz uma solução vermelha quando está na forma protonada (CorH) em solução aquosa. Quando, porém, esse corante está na forma desprotonada (Cor<sup>-</sup>), produz uma solução incolor. Considere que uma solução do corante, na concentração de 5 × 10<sup>-5</sup> mol L<sup>-1</sup>, tem coloração 30% menos vermelha em solução com pH 6 do que quando a condição da solução favorece o deslocamento do equilíbrio para formação plena da espécie CorH, conforme mostrado no equilíbrio a seguir.\n\nCorH<sub>(aq)</sub> ⇌ Cor<sup>-</sup><sub>(aq)</sub> + H<sup>+</sup><sub>(aq)</sub>\n\nCom base nas informações apresentadas, o valor aproximado da constante de equilíbrio, K<sub>a</sub>, da reação de desprotonação do corante é"]],
    alternativas_lista=lista('1,0 × 10<sup>-7</sup>','2,3 × 10<sup>-7</sup>','4,2 × 10<sup>-7</sup>','2,3 × 10<sup>-6</sup>','4,2 × 10<sup>-6</sup>'))
# --- questões iguais às do grupo 3 (P6791): texto conferido copiado de lá; imagens próprias só as referenciadas
Q=json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_111.json'))
fin={x['origem_texto']:x for x in Q}
OWN=json.load(open(R+'/_banco/questoes/PUC-RJ/2024/P6789/questoes.json'))
for n in (5,29,35,37,38,41):
    t=fin[f'P6791-Q{n:03d}']; d={'imagens':[x for x in OWN if x['numero']==n][0]['imagens']}
    al=eval(t['alternativas']) if isinstance(t['alternativas'],str) else t['alternativas']
    k=len(re.findall(r"\{\{img:\d+\}\}",t['statement']+' '.join(a['texto'] for a in al)))
    kw=dict(statement_sub=[[ALL,t['statement']]],alternativas_lista=[[a['letra'],a['texto']] for a in al])
    rem=[i for i in range(1,len(d['imagens'])+1) if i>k]
    if rem: kw['remove_imagens']=rem
    if t.get('fontes'): kw['fontes']=t['fontes']
    add(f'P6789-Q{n:03d}',motivo=f'questão igual à Q{n} do grupo 3 (P6791), já conferida: texto copiado de lá; o que o destaque amarelo estragou foi descartado',**kw)
add('P6789-Q001',motivo='o texto depois das alternativas era a questão 2 (cabeçalho não achado), transcrita à parte; removido',apos_alternativas='')
# --- questão 2 (igual à do grupo 3)
T=json.load(open(R+'/_banco/transcricoes/P6791.json'))
json.dump({"_novas":{"2":T["_novas"]["2"]}},open(R+'/_banco/transcricoes/P6789.json','w'),ensure_ascii=False,indent=1)
# --- alternativas destacadas que o extrator transformou em IMAGEM (o destaque amarelo é raster com o texto): texto lido na imagem/recorte
add('P6789-Q009',motivo='quadro do dado e alternativa C (destacada, virou imagem) lidos no recorte; imagem 2 removida; figura mantida',remove_imagens=[2],
    statement_sub=[[ALL,"Na Figura abaixo, há um sistema formado por duas partículas pontuais com cargas elétricas +2Q e –Q, unidas por uma pequena haste sem massa de comprimento *a*. Uma outra carga +Q é colocada a uma distância *a* de –Q.\n\n{{img:1}}\n\nSe F é a força eletrostática entre o sistema e a carga +Q, então F\n\nDado\n\nk é a constante eletrostática"]],
    alternativas_lista=lista('é repulsiva e |F| = kQ<sup>2</sup>/a<sup>2</sup>','é atrativa e |F| = 2 kQ<sup>2</sup>/a<sup>2</sup>','é atrativa e |F| = kQ<sup>2</sup>/(2a<sup>2</sup>)','é repulsiva e |F| = kQ<sup>3</sup>/(2a<sup>2</sup>)','não é atrativa nem repulsiva e |F| = 0'))
add('P6789-Q010',motivo='quadro de dados e alternativa E (destacada, virou imagem) lidos no recorte; imagem 2 removida; figura mantida',remove_imagens=[2],
    statement_sub=[[ALL,"O sistema representado na Figura abaixo é armado (e inicialmente sustentado) de tal forma que a caixa 1, de massa 1,0 kg, é colocada apoiada em uma rampa sem atrito. Sobre a caixa 1 é colocada a caixa 2 de massa 2,0 kg. A caixa 2 está presa a um fio fixo (ver figura). O coeficiente de atrito estático entre as duas caixas é 0,4, e a tensão máxima que o fio pode suportar é 20 N.\n\n{{img:1}}\n\nNessas condições, após os primeiros instantes, a(o)\n\nDado\n\ng = 10 m/s<sup>2</sup>\n\nsen 30<sup>o</sup> = 0,50\n\ncos 30<sup>o</sup> = 0,87"]],
    alternativas_lista=lista('caixa 1 começa a deslizar, e a tensão na corda é 7 N.','corda se rompe, e as duas caixas começam a deslizar juntas.','conjunto se mantém em equilíbrio, e a força de atrito entre as caixas é 7 N.','conjunto se mantém em equilíbrio, e a tensão na corda é 7 N.','conjunto se mantém em equilíbrio, e a tensão na corda é 15 N.'))
add('P6789-Q024',motivo='alternativa B (destacada, virou imagem) lida na imagem; imagem removida',remove_imagens=[1],
    alternativas={'B':'propor que os átomos deveriam ter elétrons, partículas com carga negativa, em sua estrutura.'})
add('P6789-Q025',motivo='alternativas B e C (a C, destacada, virou imagem) lidas na imagem; imagem removida',remove_imagens=[1],
    alternativas={'B':'atuar como catalisador, tornando o processo de descarga mais acelerado.','C':'atuar como eletrólito, fundamental para manter o fluxo de corrente elétrica entre os eletrodos.'})
add('P6789-Q027',motivo='alternativas C e D (a D, destacada, virou imagem) lidas na imagem; imagem removida',remove_imagens=[1],
    alternativas={'C':'cobrança de um imposto global sobre operações *offshore*.','D':'punição dos paraísos fiscais que mantenham sigilo bancário de contas corporativas.'})
add('P6789-Q033',motivo='alternativas B e C (a C, destacada, virou imagem) lidas na imagem; imagem 2 removida; figura mantida',remove_imagens=[2],
    alternativas={'B':'poluição do ar atmosférico devido ao gás metano expelido pelo gado.','C':'expansão das atividades comerciais em biomas fundamentais para a humanidade.'})
add('P6789-Q034',motivo='alternativas A e B (a B, destacada, virou imagem) lidas na imagem; imagem removida',remove_imagens=[1],
    alternativas={'A':'retomada da atividade dos vulcões, destruindo as paisagens paradisíacas.','B':'elevação do nível do mar, contaminando com água salgada os poucos mananciais de água doce.'})
add('P6789-Q040',motivo='alternativa D (destacada, virou imagem) lida na imagem; imagem 2 removida; figura mantida',remove_imagens=[2],
    alternativas={'D':'as fronteiras coloniais foram traçadas segundo os interesses geopolíticos, econômicos e comerciais dos países europeus, desconsiderando a distribuição e a organização das populações africanas.'})
add('P6789-Q042',motivo='alternativa B (destacada, virou imagem) lida na imagem; imagem 2 removida; gráfico mantido',remove_imagens=[2],
    alternativas={'B':'queda da introdução de africanos escravizados no Brasil está relacionada à Lei Eusébio de Queiroz, que contribuiu para a progressiva supressão do tráfico de escravizados.'})
add('P6789-Q044',motivo='alternativa A (destacada, virou imagem e foi parar no enunciado) lida na imagem; imagem 2 removida; charge mantida',remove_imagens=[2],
    statement_sub=[["\\{\\{fonte:1\\}\\}\\n\\n\\{\\{img:2\\}\\}","{{fonte:1}}"]],
    alternativas={'A':'ação coordenada pelos governos ditatoriais sul-americanos, com o apoio do governo dos Estados Unidos, que praticou atos de repressão e de perseguição a opositores políticos.'})
add('P6789-Q045',motivo='alternativa D (destacada, virou imagem) lida na imagem; imagem removida',remove_imagens=[1],
    alternativas={'D':'denunciam as dificuldades enfrentadas pelos trabalhadores rurais nordestinos em sua longa luta pela posse da terra.'})

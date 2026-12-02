# P9730 (URCA 2023.2, dia 1): (1) insere a Q051 (extrator nao achou o cabecalho) em questoes.json lendo a pagina 9 do PDF, gabarito oficial B
# (URCA 2023-2 FIS, MAT, QUI E BIO ... GABARITO.pdf, "51 B"); idempotente. (2) grava correcoes_parciais_urca/P9730.json
import sys,json,copy; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca')
from _aj import Lote,R
D=f'{R}/_banco/questoes/URCA/2023/P9730/questoes.json'
qs=json.load(open(D))
if not any(q['numero']==51 for q in qs):
    t=copy.deepcopy([q for q in qs if q['numero']==50][0])
    alt={'A':'A formação de novos vírus no ciclo lítico ocorre a partir da lise da célula bacteriana, que libera os vírus e em seguida infectam outras bactérias, finalizando o ciclo.',
         'B':'No ciclo lisogênico, o DNA viral incorpora-se ao DNA bacteriano e não interfere no metabolismo da bactéria, que se reproduz normalmente, transmitindo o DNA viral aos seus descendentes.',
         'C':'No ciclo lítico, o DNA viral incorporado recebe o nome de profago.',
         'D':'No ciclo lisogênico, o DNA viral passa a comandar o metabolismo bacteriano e a formar várias cópias, que são transcritas em RNAm virais que irão comandar a síntese de proteína do vírus.',
         'E':'O ciclo lítico e lisogênico inicia quando o fago ao aderir a superfície da célula bacteriana ativa a enzima integrase.'}
    t.update(id='P9730-Q051',numero=51,enunciado='(URCA/2023.2) Sobre os ciclos lítico e lisogênico, ocorrido nos bacteriófagos, assinale a alternativa correta:',
             fontes=[],alternativas=[{'letra':k,'texto':v} for k,v in alt.items()],apos_alternativas='',imagens=[],gabarito='B',anulada=False,paginas=[9],
             alertas=[],itens=[],texto_base_id=None,textos_base_ids=[],recortes=[])
    t.pop('caixas',None)
    qs.append(t); qs.sort(key=lambda q:q['numero']); json.dump(qs,open(D,'w'),ensure_ascii=False,indent=1); print('Q51 inserida')
L=Lote("P9730")
L.e(12,"fórmula da energia cinética relativística (desenhada em pedaços) transcrita do recorte; as 4 imagens-pedaço (colchetes e raiz) removidas. Atenção: a prova impressa traz (c/v)² dentro da raiz (o correto seria (v/c)²); mantido como impresso. Gabarito A (0,34 MeV) só confere com v/c",
 full=r"(URCA/2023.2) A energia cinética de uma partícula de massa inercial m e velocidade de módulo v é, de acordo com a teoria da relatividade, dada por:"+"\n\n"+r"\(K = mc^{2}\left[\frac{1}{\sqrt{1 - \left(\frac{c}{v}\right)^{2}}} - 1\right]\)"+"\n\n"+r"onde c é a velocidade da luz no vácuo. A expressão \(mc^{2}\) representa a chamada energia de repouso da partícula. No caso do elétron esta energia de repouso, em mega elétron-volts (MeV), é cerca de \(0{,}511\) MeV. Então a energia cinética deste elétron quando ele adquire a velocidade de \(0{,}8c\) é, aproximadamente:",
 alts={"A":"0,34 MeV.","B":"1 MeV.","C":"2 MeV.","D":"3 MeV.","E":"4 MeV."},rmimg=[1])
L.e(15,"questão refeita lendo o recorte: o extrator criou só a alternativa A e jogou as frações (imagens-pedaço) soltas; transcritas as alternativas A–E e removidas as 3 imagens-pedaço; 'respetivamente' corrigido para 'respectivamente' como impresso",
 full=r"(URCA/2023.2) Suponha que a velocidade da luz num determinado meio M é \(\frac{2}{3}\)c, onde c é a velocidade da luz no vácuo. Se, no vácuo, a frequência e o comprimento de onda de uma onda eletromagnética monocromática são, respectivamente, \(\nu\) e \(\lambda\) então sua frequência e seu comprimento de onda ao passar para o meio M são, respectivamente:",
 alts={"A":r"\(2\nu\) e \(2\lambda\).","B":r"\(\nu\) e \(\left(\frac{2}{3}\right)\lambda\).","C":r"\(\nu\) e \(\left(\frac{3}{2}\right)\lambda\).","D":r"\(\left(\frac{2}{3}\right)\nu\) e \(\left(\frac{2}{3}\right)\lambda\).","E":r"\(\left(\frac{3}{2}\right)\nu\) e \(\left(\frac{3}{2}\right)\lambda\)."},rmimg=[1,2,3])
L.e(16,"raízes quadradas do enunciado transcritas do recorte",
 full=r"(URCA/2023.2) Seja \(E = \sqrt{\frac{5}{7}} + \sqrt{\frac{7}{5}} + (-2^{2}) + 3 + 3 \div 6 \times 5\). O valor de \(35\left(E - \frac{3}{2}\right)^{2}\) é:")
L.e(18,"raiz da alternativa E transcrita; '√' solto da alternativa D removido",
 alts={"D":"20% · 5% é igual a 1%","E":r"\(\sqrt{25\%}\) é igual a 50%"})
L.e(20,"matriz (parênteses desenhados) e inequação transcritas do recorte; imagem-pedaço removida",
 full=r"(URCA/2023.2) Dada uma matriz \(A = (a_{ij})_{n \times n}\) definimos o traço de A, denotado por tr(A), como a soma dos elementos da diagonal principal, ou seja,"+"\n\n"+r"\(tr(A) = a_{11} + a_{22} + a_{33} + \cdots + a_{nn}\)."+"\n\n"+r"Considere a matriz \(A = \begin{pmatrix} -3x & 4 & 0 \\ 1 & x^{2} & -1 \\ 2 & 1 & 2 \end{pmatrix}\). O conjunto solução da inequação \(\left(\frac{1}{2}\right)^{tr(A)} \geq 1\) é:",
 rmimg=[1])
L.e(22,"raízes dos catetos e da alternativa A transcritas do recorte; '√' soltos removidos",
 full=r"(URCA/2023.2) Seja ABC um triângulo retângulo circunscrito num círculo \(C_{1}\) de raio R. Sejam \(b = 3\sqrt{2}\) cm e \(c = 4\sqrt{2}\) cm os catetos de ABC e, \(C_{2}\) uma círculo inscrito em ABC de raio r. A área do círculo \(C_{2}\) é:",
 alts={"A":r"\(\pi\sqrt{2}\) cm<sup>2</sup>","B":r"2π cm<sup>2</sup>","C":r"\(\frac{27\sqrt{2}}{2}\)π cm<sup>2</sup>","D":r"\(\frac{729}{2}\)π cm<sup>2</sup>","E":"4π cm<sup>2</sup>"})
L.e(25,"raízes das alternativas transcritas do recorte; '√' soltos removidos",
 st=[("\n\n√ √","")],
 alts={"A":r"\(15(\sqrt{2} + \sqrt{6})\)π cm<sup>3</sup>","B":r"\(45(\sqrt{2} + \sqrt{6})\)π cm<sup>3</sup>","C":r"\(45\sqrt{6}\)π cm<sup>3</sup>","D":r"\(45(\sqrt{2} - \sqrt{6})\)π cm<sup>3</sup>","E":r"\(15(\sqrt{2} - \sqrt{6})\)π cm<sup>3</sup>"})
L.e(26,"soma de números binomiais (parênteses grandes desenhados) transcrita do recorte",
 full=r"(URCA/2023.2) A soma \(\binom{8}{4} - \binom{7}{3} + \binom{6}{4} + \binom{6}{5}\) é igual a:")
L.e(45,"conferido no recorte: a figura das reações com alcenos está completa (img1); a figura 'descartada' da pág. 8 é só o aviso 'PROVA DE BIOLOGIA - 46 A 60' (não faz parte da questão); nada a mudar")
L.e(50,"o extrator colou no enunciado as alternativas C–E da Q51 e perdeu as colunas A e B e as alternativas: refeito lendo a página 9 (colunas A e B transcritas; alternativas A–E). Gabarito A confere (5-2-3-4-1)",
 full="(URCA/2023.2) Relacione a coluna A com a coluna B e assinale a alternativa que apresenta a sequência numérica correta, de cima para baixo, com relação ao desenvolvimento embrionário humano.\n\nColuna A\n\n1. Sinciciotrofoblasto\n\n2. Hipoblasto\n\n3. Citotrofoblasto\n\n4. Epiblasto\n\n5. Blastocisto\n\nColuna B\n\n( ) Sua camada externa é o trofoblasto.\n\n( ) Formado por delaminação da camada celular em contato com a blastocela.\n\n( ) Camada de célula individualizadas do trofoblasto que envolve o embrião.\n\n( ) Em seu interior localiza-se a cavidade aminiótica.\n\n( ) Secreta enzimas que digerem os tecidos do útero, abrindo cavidades no endométrio.",
 alts={"A":"5 - 2 - 3 - 4 - 1","B":"4 - 3 - 2 - 1 - 5","C":"5 - 2 - 1 - 3 - 4","D":"2 - 1 - 4 - 5 - 3","E":"5 - 2 - 4 - 3 - 1"})
L.e(51,"questão que o extrator não achou: transcrita da página 9 do PDF e inserida em questoes.json (P9730_ajustes.py); gabarito oficial B (lista oficial) e confere com o conteúdo (ciclo lisogênico)")
L.e(52,"o extrator misturou as colunas: o enunciado trazia as colunas A/B da Q50 e as alternativas eram as da Q50: refeito lendo a página 9 (itens 01 a 32; alternativas 14, 28, 30, 33 e 36). Gabarito D (33 = 01 + 32) confere",
 full="(URCA/2023.2) Sobre a LIGNINA, assinale a alternativa que apresenta o somatório das respostas corretas.\n\n(01) Graças ao aparecimento da lignina, surgiram muitas espécies de plantas de porte mais elevado, que dominaram as terras emersas, formando grandes florestas.\n\n(02) Com o aparecimento da lignina as plantas aquáticas passaram a sintetizar esclereídes um tipo de seiva importante para a proteção da ação de fungos e bactérias nocivas.\n\n(04) Além de sustentar a planta, a lignina ajuda na eficiência da condução de seiva, tornando possível o aparecimento do parênquima clorofiliano importante para a fotossíntese.\n\n(08) Por ser digerível à fauna atual, os animais são capazes de digerir celulose e ingerir lignina.\n\n(16) A lignina é mais fácil de degradar, por isso a parte de dentro, com menor teor de lignina, é a ideal para ser submetida a hidrólise.\n\n(32) A lignina é um agregador que oferece resistência à quebra das moléculas. Quanto menos lignina contiver o material, mais fácil é o processo de obtenção do álcool celulósico.",
 alts={"A":"14","B":"28","C":"30","D":"33","E":"36"})
# fora das pendentes: achados na conferência geral
L.e(17,"conferência geral: 'circunferênca' completado para 'circunferência' (a prova imprime 'contendo da origem'; mantido)",
 full="(URCA/2023.2) Seja C uma circunferência contendo da origem e centro no ponto (1, 2). Sejam r a reta y = x e P o ponto de interseção de r com C, diferente da origem. O ponto Q ∈ C diametralmente oposto a P é:")
L.e(21,"conferência geral: enunciado com a fração solta ('um/AB') refeito conforme o recorte da página; figura do triângulo mantida",
 full=r"(URCA/2023.2) Considere o triângulo ABD e, seja C um ponto em BD tal que \(\overline{AB} = \overline{AC} = \overline{CD}\). Se \(\overline{AB} = 6\)cm, o valor de \(\overline{BC}\) é:"+"\n\n{{img:1}}")
L.grava()

#!/usr/bin/env python3
# correcoes manuais das provas FUVEST (lote oficiais_fuvest): gera correcoes/oficiais_fuvest.json. Rode: python3 01_correcoes.py
import lib; from lib import *
L=lambda i,t:[i,t]

# ============================ FUVEST 2022 (P7705)
p="P7705"
sub(p,7,"alternativas I/II reconstruídas: a linha I da alternativa A tinha ido para o fim do enunciado e as demais estavam deslocadas",
    statement_sub=[[r"\n\nI - Aumento da exportação de produtos agropecuários\.\Z",""]],
    alternativas_lista=[["A","I - Aumento da exportação de produtos agropecuários. II - Criação em larga escala de represas de pequeno porte."],
      ["B","I - Aumento progressivo da produtividade dos cultivos já existentes. II - Programa amplo de preservação de matas ciliares."],
      ["C","I - Diminuição do comércio interno de produtos agrícolas. II - Aumento da utilização dos aquíferos para abastecimento dos cultivos."],
      ["D","I - Aumento da exportação de produtos agropecuários. II - Programa amplo de preservação de matas ciliares."],
      ["E","I - Diminuição do comércio interno de produtos agrícolas. II - Criação em larga escala de represas de pequeno porte."]])
sub(p,12,"tabela das alternativas virou alternativas A-E; lacunas I, II, III e CO2 corrigidos (recorte)",
    statement_sub=tudo("Analise o esquema e as estruturas (X, Y e Z) da planta para completar a frase a seguir.\n\n{{img:1}}\n\nÀs 14h de um dia ensolarado, em condições hídricas ótimas, a estrutura identificada por <u>&nbsp;I&nbsp;</u> encontra-se <u>&nbsp;II&nbsp;</u>, possibilitando a absorção de água do solo e entrada de CO<sub>2</sub>, que é utilizado pela estrutura representada por <u>&nbsp;III&nbsp;</u> para realização da fotossíntese.\n\nAs lacunas I, II e III podem ser preenchidas corretamente por:"),
    alternativas_lista=[["A","I: Z; II: aberta; III: Y"],["B","I: Z; II: fechada; III: X"],["C","I: Y; II: vazia; III: X"],["D","I: X; II: cheia; III: Z"],["E","I: X; II: vazia; III: Y"]])
ok(p,33); ok(p,38); ok(p,41)
sub(p,37,"ângulo AÔB e espaços do enunciado corrigidos pelo recorte",
    statement_sub=[[r"oponto𝐵 estásobreocontornodocírculo","o ponto \\(B\\) está sobre o contorno do círculo"],[r"𝐴𝑂\(cid:3552\)𝐵","\\(A\\widehat{O}B\\)"]])
sub(p,52,"quadro 'Note e adote' separado da alternativa E",
    alternativas_lista=[["A","20 cm"],["B","40 cm"],["C","60 cm"],["D","80 cm"],["E","100 cm"]],
    apos_alternativas="Note e adote:\n\nDespreze efeitos dissipativos (como deslizamentos com atrito) e considere a colisão entre as bolas como sendo perfeitamente elástica. Considere que o diâmetro das bolas seja muito menor que as distâncias mencionadas e que não ocorram outras colisões intermediárias.")
f=crop(p,14,(445,472,526,614),"P7705_Q053_fig.png")
sub(p,53,"enunciado estava dentro da imagem: texto digitado e só a figura recortada; 'Note e adote' separado",
    statement_sub=tudo("Considere a situação indicada na figura, em que um motor, com o auxílio de uma polia, ergue verticalmente uma caixa de massa 12 kg. A caixa contém materiais frágeis e deve ser erguida com velocidade constante. Qual é a magnitude da força vertical que o motor deve exercer para realizar a tarefa?\n\n{{imgx:1}}"),
    remove_imagens=[1],imagens_extra=[f],
    alternativas_lista=[["A","0 N"],["B","30 N"],["C","60 N"],["D","120 N"],["E","240 N"]],
    apos_alternativas="Note e adote:\n\nDespreze efeitos de atrito.\n\nAceleração da gravidade: g = 10 m/s<sup>2</sup>.")
fotos=[crop(p,17,b,f"P7705_Q061_{l}.png",0) for l,b in zip("ABCDE",[(43.2,465.84,158.4,549.36),(43.2,555.84,158.4,639.36),(43.2,645.84,158.4,729.36),(177.12,465.84,292.32,549.36),(177.12,555.84,292.32,639.36)])]
sub(p,61,"alternativas são fotografias: cada uma recortada da página (sem o rótulo da letra)",
    statement_sub=tudo("O mapa mostra a topografia, os aspectos da paisagem e o tipo de cobertura vegetal da superfície numa determinada área, com um observador que, localizado próximo ao leito do rio, vê a paisagem direcionando seu olhar para o quadrante nordeste.\n\n{{img:1}}\n\nO cenário a ser visto pelo observador, considerando os aspectos evidenciados no mapa, é:"),
    remove_imagens=[2,3,4],imagens_extra=fotos,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
esc=[crop(p,22,b,f"P7705_Q076_{l}.png",2) for l,b in zip("ABCDE",[(71,272,272,312),(71,315,272,355),(71,358,272,398),(71,401,272,441),(71,445,272,484)])]
sub(p,76,"alternativas são escalas de pH em imagem: recortadas da página; fórmulas do enunciado em texto",
    statement_sub=tudo("O hidróxido de alumínio (Aℓ(OH)<sub>3</sub>), ao precipitar em solução aquosa, forma um sólido gelatinoso que pode ser usado como agente floculante no tratamento de água. Essa precipitação pode ocorrer pela adição de um hidróxido solúvel a uma solução aquosa ácida contendo um sal de alumínio solúvel, como o AℓCℓ<sub>3</sub>. Entretanto, adicionando-se excesso de hidróxido ao meio, há a formação de íons Aℓ(OH)<sub>4</sub><sup>−</sup>, espécie solúvel em água, e o precipitado se solubiliza novamente. Dessa forma, dependendo do pH do meio, uma dentre as espécies Aℓ(OH)<sub>4</sub><sup>−</sup>(aq), Aℓ(OH)<sub>3</sub>(s) e Aℓ<sup>3+</sup>(aq) estará presente na solução em quantidade maior que as demais, como exemplificado no esquema.\n\n{{imgx:6}}\n\nA alternativa que mostra corretamente qual das espécies estará em quantidade maior que as duas outras em cada faixa de pH é:"),
    remove_imagens=[1,2],imagens_extra=esc+[crop(p,22,(58,201,259,241),"P7705_Q076_esq.png",2)],alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
sub(p,78,"tabela de testes e alternativas (tabela em imagem) passadas para texto; fórmula H2O corrigida",
    statement_sub=tudo("O cátion Ba<sup>2+</sup> pode apresentar toxicidade aos humanos, dependendo de sua concentração e forma química. Por exemplo, BaSO<sub>4</sub> é pouco tóxico, sendo usado como contraste radiológico, por ser insolúvel em solução aquosa, enquanto BaCO<sub>3</sub> e Ba(NO<sub>3</sub>)<sub>2</sub> são muito tóxicos, pois liberam Ba<sup>2+</sup> no organismo. Em um laboratório foram feitos dois testes de solubilidade para identificar o conteúdo de três frascos não rotulados que poderiam ser de Ba(NO<sub>3</sub>)<sub>2</sub>, BaCO<sub>3</sub> ou BaSO<sub>4</sub>. Os resultados dos dois testes de solubilidade são apresentados a seguir.\n\n| Frasco | Teste I: Adição de H<sub>2</sub>O destilada à temperatura ambiente | Teste II: Adição de HCℓ diluído à temperatura ambiente |\n|---|---|---|\n| 1 | Insolúvel, não houve liberação de gás | Insolúvel, não houve liberação de gás |\n| 2 | Insolúvel, não houve liberação de gás | Solúvel, houve liberação de gás incolor |\n| 3 | Solúvel, não houve liberação de gás | Solúvel, não houve liberação de gás |\n\nConsiderando os ensaios realizados, indique quais são os compostos contidos nos frascos 1, 2 e 3, respectivamente."),
    remove_imagens=[1],
    alternativas_lista=[["A","Frasco 1: BaSO<sub>4</sub>; frasco 2: BaCO<sub>3</sub>; frasco 3: Ba(NO<sub>3</sub>)<sub>2</sub>"],["B","Frasco 1: BaCO<sub>3</sub>; frasco 2: BaSO<sub>4</sub>; frasco 3: Ba(NO<sub>3</sub>)<sub>2</sub>"],["C","Frasco 1: Ba(NO<sub>3</sub>)<sub>2</sub>; frasco 2: BaCO<sub>3</sub>; frasco 3: BaSO<sub>4</sub>"],["D","Frasco 1: BaSO<sub>4</sub>; frasco 2: Ba(NO<sub>3</sub>)<sub>2</sub>; frasco 3: BaCO<sub>3</sub>"],["E","Frasco 1: BaCO<sub>3</sub>; frasco 2: Ba(NO<sub>3</sub>)<sub>2</sub>; frasco 3: BaSO<sub>4</sub>"]])

# ============================ FUVEST 2024 (P7714)
p="P7714"
cidsub=lambda *pares:[[a,b] for a,b in pares]
sub(p,13,"índices desenhados (cid) trocados pelo texto lido no recorte: P1, P4, a24, b_mn, a_m1 a_1n, P_j",
    texto_sub=cidsub((r"\(cid:2869\)","1"),(r"\(cid:2872\)","4"),(r"\(cid:3040\)","m"),(r"\(cid:3041\)","n"),(r"\(cid:3037\)","j")))
al=[crop(p,7,b,f"P7714_Q019_{l}.png",4) for l,b in zip("ABCDE",[(379,222,507,262),(403,295,482,377),(365,392,521,461),(358,491,528,541),(346,577,540,627)])]
sub(p,19,"alternativas são fórmulas estruturais: cada uma recortada da página",
    remove_imagens=[1,2],imagens_extra=al,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
gr=[crop(p,10,b,f"P7714_Q026_{l}.png",2) for l,b in zip("ABCDE",[(85,390,257,520),(85,524,257,654),(85,658,257,788),(362,41,535,172),(362,175,535,306)])]
sub(p,26,"enunciado remontado (texto, 'Note e adote' com tabela) e gráficos das alternativas recortados da página",
    statement_sub=tudo("Nas embalagens de lâmpadas de LED atuais, está indicada uma “temperatura de cor” (expressa na escala Kelvin), que corresponde à tonalidade da luz emitida pela lâmpada. A “temperatura de cor” não indica a temperatura de operação da lâmpada, servindo apenas como uma referência da cor predominante da radiação eletromagnética termicamente emitida por um corpo a essa dada temperatura.\n\nA densidade \\(\\rho(\\lambda)\\) de energia eletromagnética irradiada é função do comprimento de onda \\(\\lambda\\) da luz emitida. As curvas presentes nos gráficos das alternativas mostram \\(\\rho(\\lambda)\\) dividida pelo seu valor máximo \\(\\rho(\\lambda_{\\text{máx}})\\). O máximo de cada curva corresponde ao comprimento de onda \\(\\lambda_{\\text{máx}}\\) predominante da luz irradiada.\n\nCom base nessas informações, assinale a alternativa que apresenta o gráfico que melhor corresponde à situação em que a cor predominante da luz irradiada seja <u>**amarela**</u>."),
    remove_imagens=[1,2,3],imagens_extra=gr,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)],
    apos_alternativas="Note e adote:\n\nVelocidade da luz no vácuo: 3 × 10<sup>8</sup> m/s.\n\nCores associadas a frequências de luz visível:\n\n| Cor | Frequência aproximada (Hz) |\n|---|---|\n| Vermelha | 4,4 x 10<sup>14</sup> |\n| Amarela | 5,0 x 10<sup>14</sup> |\n| Verde | 6,0 x 10<sup>14</sup> |\n| Azul | 6,3 x 10<sup>14</sup> |\n| Violeta | 7,5 x 10<sup>14</sup> |")

# ---- 2024 (continuação)
ok(p,29); ok(p,30,"hífen conferido no recorte")
sub(p,31,"alternativas com fração/raiz desenhada: lidas no recorte",
    alternativas_lista=[["A","(2π − \\(\\frac{\\sqrt{3}}{4}\\))"],["B","(2π − \\(\\frac{3\\sqrt{3}}{2}\\))"],["C","(2π + \\(\\frac{3\\sqrt{3}}{2}\\))"],["D","(4π + \\(\\frac{\\sqrt{3}}{4}\\))"],["E","(4π + \\(\\frac{3\\sqrt{3}}{2}\\))"]])
sub(p,32,"tabela de doenças passada para alternativas A-E (cidades I a IV); lixo do fim do enunciado retirado",
    statement_sub=[[r"(?s)\n\ncidade I  \ncidade II cidade III cidade IV.*\Z",""]],
    alternativas_lista=[["A","cidade I: leptospirose; cidade II: influenza; cidade III: amebíase; cidade IV: cólera"],["B","cidade I: COVID; cidade II: teníase; cidade III: tétano; cidade IV: tuberculose"],["C","cidade I: hepatite B; cidade II: amebíase; cidade III: cólera; cidade IV: leptospirose"],["D","cidade I: influenza; cidade II: teníase; cidade III: pneumonia; cidade IV: COVID"],["E","cidade I: tuberculose; cidade II: poliomielite; cidade III: hepatite B; cidade IV: amebíase"]])
sub(p,37,"itálico do título partido junto",texto_sub=[[r"\*Nós matamos o Cão\* \*Tinhoso!\*","*Nós matamos o Cão Tinhoso!*"]])
sub(p,49,"sen 60° = √3/2 lido no recorte",apos_alternativas="Note e adote:\n\ncos (60°) = 0,5 ; sen (60°) = \\(\\frac{\\sqrt{3}}{2}\\)")
C["_casa"]={"P7714-Q050":[116114,"mesma questão (pingos de óleo, curvas a-e), gabarito A nos dois; banco antigo P1130-Q050"],
            "P7714-Q071":[116131,"mesma questão (esfriar copo de água fervente), gabarito B nos dois; banco antigo P1130-Q071"]}
sub(p,50,"quadro 'Note e adote' separado das alternativas",
    alternativas_lista=[["A","Curva 𝑎."],["B","Curva 𝑏."],["C","Curva 𝑐."],["D","Curva 𝑑."],["E","Curva 𝑒."]],
    apos_alternativas="Note e adote:\n\nAssuma que o intervalo de tempo entre os pingos seja o mesmo.")
sub(p,57,"índice do R1 desenhado trocado pelo texto lido no recorte",texto_sub=[[r"\(cid:2869\)","1"]])
sub(p,59,"expoente -1, gráfico no lugar certo e alternativas A-E com frações lidas no recorte",
    statement_sub=tudo("Considere a função \\(f\\), dada por \\(f(x) = b^{x}\\), com \\(b > 0\\), \\(b \\neq 1\\) e \\(x \\in \\mathbb{R}\\), e a sua inversa \\(f^{-1}\\). A figura destaca dois pontos, um pertencente ao gráfico de \\(f\\) e outro ao gráfico de \\(f^{-1}\\). Determine \\(b + k\\).\n\n{{img:1}}"),
    alternativas_lista=[["A","\\(\\frac{5}{6}\\)"],["B","1"],["C","\\(\\frac{6}{5}\\)"],["D","\\(\\frac{13}{5}\\)"],["E","\\(\\frac{18}{5}\\)"]])
g60=[crop(p,22,b,f"P7714_Q060_{l}.png",2) for l,b in zip("ABCDE",[(352,112,542,240),(352,246,542,373),(352,380,542,507),(352,513,542,641),(352,647,542,775)])]
sub(p,60,"sistema escrito em texto e gráficos das alternativas recortados da página",
    statement_sub=tudo("Considere o sistema linear \\(\\begin{cases} x + 2y = 4 \\\\ 3x - y = 5 \\end{cases}\\). Assinale a alternativa que representa graficamente esse sistema."),
    remove_imagens=[1],imagens_extra=g60,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
sub(p,63,"quadro 'Note e adote' separado das alternativas",
    alternativas_lista=[["A","26"],["B","27"],["C","28"],["D","29"],["E","30"]],apos_alternativas="Note e adote:\n\nlog<sub>10</sub> 2 = 0,3")
sub(p,71,"quadro 'Note e adote' separado das alternativas",
    alternativas_lista=[["A","14°C"],["B","28°C"],["C","40°C"],["D","60°C"],["E","84°C"]],
    apos_alternativas="Note e adote:\n\nConsidere apenas trocas de calor entre a água no copo e a água na vasilha. Despreze quaisquer trocas de calor do sistema com o ambiente.")
d72=[crop(p,28,b,f"P7714_Q072_{l}.png",2) for l,b in zip("ABCDE",[(110,253,231,352),(110,356,230,455),(110,459,230,558),(110,561,231,661),(110,664,231,763)])]
sub(p,72,"diagramas p-V das alternativas recortados da página; 'Note e adote' no lugar certo",
    statement_sub=[[r"\n\nNote e adote:\n\nDespreze efeitos de dilatação ou contração da câmara do pneu\.\Z",""]],
    remove_imagens=[1,2,3,4,5],imagens_extra=d72,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)],
    apos_alternativas="Note e adote:\n\nDespreze efeitos de dilatação ou contração da câmara do pneu.")
sub(p,73,"alternativas e 'Note e adote' lidos do recorte; trecho solto do quadro retirado do enunciado",
    statement_sub=[[r"\n\ndos pontos nos quais o deslocamento\Z",""]],
    alternativas_lista=[["A","1,2 cm"],["B","5,1 cm"],["C","6,8 cm"],["D","11,3 cm"],["E","18,1 cm"]],
    apos_alternativas="Note e adote:\n\nOs grãos de areia tendem naturalmente a se acumular em torno dos pontos nos quais o deslocamento transversal da canaleta é nulo.")

# ============================ FUVEST 2026 (P7724)
p="P7724"
sub(p,4,"entropia: fórmulas (somatório, parênteses grandes) refeitas em LaTeX pelo recorte",
    statement_sub=tudo("O conceito de entropia permeia diversas áreas do conhecimento e foi introduzido na Teoria da Informação por Claude Shannon, que desenvolveu uma forma de calcular a entropia \\(E\\) de um sistema, a saber\n\n\\(E = -\\sum_{i} P_i(x)\\log_2 P_i(x)\\)\n\nem que \\(P_i(x)\\) é a probabilidade do *i-ésimo* resultado para a variável \\(x\\).\n\nPor exemplo, considere uma sequência com duas letras A coloridas, a primeira azul e a segunda vermelha (AA). Se essas duas letras fossem colocadas numa urna, a probabilidade de se retirar, sem observar, a letra azul, como na sequência original, é \\(\\frac{1}{2}\\). Devolve-se a letra à urna e sorteia-se novamente. A probabilidade de sair vermelha é novamente \\(\\frac{1}{2}\\), e nesse caso tem-se:\n\n\\(E = -\\sum_{i} P_i(x)\\log_2 P_i(x) = -\\left(\\frac{1}{2}\\log_2 \\frac{1}{2} + \\frac{1}{2}\\log_2 \\frac{1}{2}\\right) = 1\\)\n\nPara uma sequência com 4 letras A, as duas primeiras azuis e as duas últimas vermelhas (AAAA), colocando-as numa urna e sorteando uma, a probabilidade de sair azul é \\(\\frac{1}{2}\\). Devolve-se a letra e sorteia-se novamente. A probabilidade da segunda letra sorteada ser azul, como na sequência original, é novamente \\(\\frac{1}{2}\\). Procedendo dessa forma para as duas letras vermelhas, tem-se:\n\n\\(E = -\\sum_{i} P_i(x)\\log_2 P_i(x)\\)\n\n\\(= -\\left(\\frac{1}{2}\\log_2 \\frac{1}{2} + \\frac{1}{2}\\log_2 \\frac{1}{2} + \\frac{1}{2}\\log_2 \\frac{1}{2} + \\frac{1}{2}\\log_2 \\frac{1}{2}\\right) = 2\\)\n\nCom base nessas informações, qual o valor da entropia \\(E\\), no caso de uma sequência com 4 letras A, sendo as 3 primeiras azuis e a última vermelha (AAAA)?"),
    alternativas_lista=[["A","\\(5 - \\frac{9}{4}\\log_2 3\\)"],["B","\\(\\frac{1}{2} - \\frac{5}{2}\\log_2 3\\)"],["C","\\(\\frac{3}{2}\\)"],["D","\\(\\frac{9}{4}\\log_2 3\\)"],["E","3"]])
g5=[crop(p,3,b,f"P7724_Q005_{l}.png",2) for l,b in zip("ABCDE",[(334,399,427,491),(334,502,427,593),(334,604,427,695),(458,399,551,491),(458,502,551,593)])]
sub(p,5,"legenda das ligações com os símbolos do recorte; alternativas são grades em imagem: recortadas da página",
    statement_sub=tudo("A difusão de descobertas científicas complexas em linguagens mais acessíveis e lúdicas é uma forma de expor a importância da ciência. Um recente trabalho da Universidade de Würzburg, na Alemanha, que descreveu uma nova ligação tripla entre átomos de B (Boro) e C (Carbono), foi apresentado como se os autores estivessem jogando uma espécie de “bingo das ligações químicas”, conforme a figura a seguir:\n\n{{img:1}}\n\n“No bingo das ligações químicas, os pesquisadores conseguiram completar a lacuna entre o Boro e o Carbono.”\n\n{{fonte:1}}\n\nAdaptando essa ideia, foi feito um jogo para identificar os tipos de ligações entre os elementos Na, K, Ca, Cℓ, Br e I. Assinale a alternativa que representa a melhor marcação do tipo de ligação formada por esses átomos, seguindo a legenda:\n\n■ – ligação iônica;\n\n❍ – ligação covalente;\n\nΔ – ligação metálica."),
    remove_imagens=[2,3,4,5,6],imagens_extra=g5,alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
sub(p,7,"π desenhado trocado pelo texto lido no recorte",texto_sub=[[r"\\\(\\frac\{\(cid:3095\)\}\{2\}\\\)","\\(\\frac{\\pi}{2}\\)"]])
sub(p,11,"hífen conferido; título em itálico partido junto",texto_sub=[[r"\*Opúsculo Humanitári\*o","*Opúsculo Humanitário*"]])
sub(p,18,"expoente t lido no recorte; traço colorido decorativo (imagem) retirado",texto_sub=[[r"\(cid:3047\)","𝑡"]],remove_imagens=[1])
sub(p,26,"início do texto em inglês (ao lado da foto) recuperado do recorte",
    statement_sub=[[r"\A\{\{img:1\}\}\n\nlandscape, you remember","{{img:1}}\n\nOur planet is home to subterranean lava deposits and smatterings of obsidian—black volcanic glass. Scalding groundwater bubbles to the surface in places. In such a landscape, you remember"]])
ok(p,35,"esquema conferido no recorte (imagem com legendas), nada a mudar"); ok(p,36,"quadro 'Note e adote' limpo (resto de linha decorativa retirado)")
C["P7724-Q036"]={"motivo":"retirada a linha decorativa '#####' do fim do quadro Note e adote (conferido no recorte)","apos_alternativas":"Note e adote:\n\n𝑡𝑎𝑛(5°) ≅ 0.087 e 𝑡𝑎𝑛(7°) ≅ 0.122"}
ok(p,37,"'Imagem sem escala' é a legenda da figura; conferido no recorte"); ok(p,47,"hífens são de palavras compostas (ser-um-com-o-outro etc.); conferido"); ok(p,86,"hífens são de palavras compostas (bichos-de-conta); conferido")
sub(p,55,"índices n e n-1 desenhados trocados pelo texto lido no recorte",
    texto_sub=[[r"\(cid:3041\)\(cid:2879\)1","𝑛−1"],[r"\(cid:3041\)","𝑛"]])
sub(p,60,"traço colorido decorativo (imagem) retirado do fim; expoentes negativos juntados",
    texto_sub=[[r"10<sup>−</sup><sup>2</sup>","10<sup>−2</sup>"],[r"10<sup>−</sup><sup>10</sup>","10<sup>−10</sup>"]],remove_imagens=[1])
g75=[crop(p,32,b,f"P7724_Q075_{l}.png",2) for l,b in zip("ABCDE",[(345,118,466,203),(345,215,466,300),(345,311,466,396),(345,407,466,492),(345,504,466,589)])]
sub(p,75,"gráficos das alternativas A-E recortados da página (a A faltava); a imagem solta do começo não faz parte da questão",
    statement_sub=[[r"\A\{\{img:1\}\}\n\n",""]],remove_imagens=[1,2,3,4,5],imagens_extra=g75,
    alternativas_lista=[[l,"{{imgx:%d}}"%i] for i,l in enumerate("ABCDE",1)])
sub(p,76,"fórmula de α(f) refeita em LaTeX pelo recorte; linhas decorativas retiradas",
    statement_sub=[[r"\n\n\*\*\{ \}\*\*",""],[r"valor de a\(𝑓\)","valor de α(𝑓)"]],
    apos_alternativas="Note e adote:\n\nA relação entre o nível de intensidade sonora \\(\\alpha(f)\\), em dB, e a intensidade \\(I(f)\\) da onda sonora a uma frequência \\(f\\) é dada por\n\n\\(\\alpha(f) = 10\\log_{10}\\left(\\frac{I(f)}{I_0}\\right)\\)\n\nonde \\(I_0\\) é a intensidade do limiar da audição.\n\nObserve que, para \\(I(f) = I_0\\), tem-se \\(\\alpha = 10\\log_{10}(1) = 0\\) dB")

# ============================ rotina (faixas decorativas, #####, expoentes, Note e adote colado) + intercalados à mão
sub("P7705",74,"'Note e adote' estava intercalado nas alternativas A-D: separado; expoentes juntados",
    alternativas_lista=[["A","4 × 10<sup>−13</sup>"],["B","10 × 10<sup>−12</sup>"],["C","4 × 10<sup>−7</sup>"],["D","2,5 × 10<sup>−6</sup>"],["E","1 × 10<sup>−5</sup>"]],
    apos_alternativas="Note e adote:\n\nDesconsidere a presença de quaisquer outros íons e considere que a concentração no plasma é determinante para a precipitação do oxalato.")
sub("P7714",27,"'Note e adote' estava intercalado nas alternativas A e B: separado",
    alternativas_lista=[["A","0°C"],["B","75°C"],["C","100°C"],["D","150°C"],["E","275°C"]],apos_alternativas="Note e adote:\n\nDespreze a massa do fio.")
sub("P7724",77,"quadro 'Note e adote' (velocidade do som) estava no começo da Q78: volta para a Q77",
    apos_alternativas="Note e adote:\n\nConsidere a velocidade do som no ar como v<sub>s</sub> = 340 m/s.")
sub("P7724",78,"quadro 'Note e adote' da Q77 e faixa decorativa saíram do começo do enunciado",
    statement_sub=[[r"\AConsidere a velocidade do som no ar como v<sub>s</sub> = 340 m/s\.\n\n\*\*#####\*\*\n\n\{\{img:1\}\}\n\n",""]],remove_imagens=[1])
import json as _j,os as _o
_a=_o.path.dirname(_o.path.abspath(__file__))+"/auto.json"
if _o.path.exists(_a) and not _o.environ.get("NOAUTO"):
    for k,v in _j.load(open(_a)).items():
        if "_manual" in v: print("FALTA À MÃO:",k); continue
        c=C.setdefault(k,{"motivo":v["motivo"]})
        if "texto_sub" in v: c["texto_sub"]=c.get("texto_sub",[])+v["texto_sub"]
        if "remove_imagens" in v and "remove_imagens" not in c and "imagens_extra" not in c: c["remove_imagens"]=v["remove_imagens"]
        if "alternativas_lista" in v and "alternativas_lista" not in c: c["alternativas_lista"]=v["alternativas_lista"]; c["apos_alternativas"]=v["apos_alternativas"]
if __name__=="__main__":
    try:
        import parte2
    except ImportError: pass
    salva()

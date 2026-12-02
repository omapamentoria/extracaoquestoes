import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca')
from _aj import Lote
L=Lote("P9726")
L.e(7,"símbolos desenhados transcritos do recorte: (cid:54)= é ≠, ∼= é ≅; expoentes e vírgulas decimais refeitos em fórmula",
 full=r"(URCA/2022.1) De acordo com o físico Louis de Broglie, uma partícula de massa \(m \neq 0\) possui uma onda associada cujo comprimento de onda é dado por \(\lambda = h/p\) onde \(h \cong 6{,}6 \times 10^{-34}\) J·s (constante de Planck) e \(p\) é a quantidade de movimento da partícula. Para uma partícula de massa 1 miligrama com velocidade de 1 milímetro por segundo, o comprimento de onda associado é pequeno demais para ser detectado (menor do que um raio nuclear típico, o qual é menor do que \(10^{-14}\) metro). Este comprimento de onda é cerca de:",
 alts={k:r"\(\lambda = 6{,}6 \times 10^{-%s}\) m."%n for k,n in zip("ABCDE",("45","35","65","55","25"))})
L.e(18,"raízes das alternativas transcritas do recorte; '√' solto removido; enunciado com os segmentos AP = PQ = QC refeito; figura do triângulo mantida",
 full=r"(URCA/2022.1) Em triângulo retângulo ABC, retângulo em B com AB = x e BC = y, são dados os pontos P em AC e Q em BC de modo que"+"\n\n"+r"\(\overline{AP} = \overline{PQ} = \overline{QC}.\)"+"\n\n{{img:1}}\n\nNestas condições, o valor de x é",
 alts={"A":r"\(\sqrt{xy} - x - y\)","B":r"\(x + y - \sqrt{2xy}\)","C":r"\(x + y + \sqrt{2xy}\)","D":r"\(\sqrt{x^{2} + y^{2}}\)","E":r"\(x + y + \sqrt{xy}\)"})
L.fora(23,"a prova impressa traz 9 no numerador da 1ª fração (9/√(11−2√30) − 3/√(7−2√10) − 4/√(8+4√3)), que dá 8(√6+√5), valor que não está entre as alternativas; o gabarito oficial C (0) só fecha se o numerador for 1 (1/(√6−√5) = √6+√5; 3/(√5−√2) = √5+√2; 4/(√6+√2) = √6−√2; soma 0). Provável erro de impressão da prova: decisão do coordenador (não publicar ou publicar com aviso)")
L.e(29,"conferido no recorte: nada a mudar. Casamento com 1410205 (P9722-Q018, URCA 2022.2) é OUTRA questão: mesmo modelo, números diferentes (−3≤−x≤−2 e 1≤y≤5 contra −2≤−x≤−1 e 3≤y≤5); questão distinta de outra edição, não casar")
L.d["_nao_casa"]={"P9726-Q029":[1410205]}
L.e(30,"raízes das alternativas transcritas do recorte; '√' solto do enunciado removido",
 st=[("  \n√","")],
 alts={"A":r"28 + 18\(\sqrt{2}\)","B":r"28 + 12\(\sqrt{2}\)","C":r"24 + 12\(\sqrt{2}\)","D":r"24 + 2\(\sqrt{2}\)","E":r"24 + \(\sqrt{2}\)"})
L.e(37,"seta de equilíbrio (cid:10) transcrita do recorte (ADS + M ⇌ ADSM); na prova a alternativa A vem impressa como 'A) A) Reações…': removido o 'A)' repetido",
 st=[("ADS + M (cid:10) ADSM",r"\(ADS + M \rightleftharpoons ADSM\)")],
 alts={"A":"Reações exotérmicas são favorecidas quando o sistema reacional é aquecido."})
# fora das pendentes: achados na conferência geral
L.e(20,"conferência geral: vírgula perdida dentro da barra do segmento (VA,) corrigida: segmentos VA, VB e VC",
 full=r"(URCA/2022.1) Os segmentos \(\overline{VA}\), \(\overline{VB}\) e \(\overline{VC}\) são arestas de um cubo. Seja π o plano que divide o cubo em dois poliedros de mesmo volume, e que é paralelo ao plano que passa pelos pontos A, B e C. A interseção do plano π com o cubo é um")
L.e(25,"conferência geral: sistema linear (chave desenhada) escrito como sistema",
 full=r"(URCA/2022.1) Qual a condição necessária e suficiente para que a solução do sistema linear"+"\n\n"+r"\(\begin{cases} x - 5y = a \\ 3x + ky = b \end{cases}\)"+"\n\nseja um par de inteiros, quaisquer que sejam a e b inteiros?")
L.e(28,"conferência geral: frações com raiz das alternativas e π/2 do enunciado refeitos conforme o recorte da página; '√' soltos removidos",
 full=r"(URCA/2022.1) Seja α um ângulo que satisfaz \(0 < \alpha < \frac{\pi}{2}\) e \(\operatorname{sen} \alpha = a\). O valor de \(\tan(\pi - \alpha)\) é igual a",
 alts={"A":r"\(\frac{-a}{\sqrt{1 - a^{2}}}\)","B":r"\(\frac{a}{\sqrt{1 - a^{2}}}\)","C":r"\(\frac{\sqrt{1 - a^{2}}}{a}\)","D":r"\(\frac{-\sqrt{1 - a^{2}}}{a}\)","E":r"\(-\frac{1 + a^{2}}{a}\)"})
L.grava()

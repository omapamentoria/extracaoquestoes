import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca')
from _aj import Lote
L=Lote("P9722")
L.e(5,"símbolos (cid:48) = linha (′) de ε′ e r′, conferido no recorte",texto=[[r"<sup>\(cid:48\)</sup>","′"]])
L.e(6,"raiz quadrada das alternativas (cid:112) transcrita do recorte; símbolo solto no fim do enunciado removido",
    st=[("\n\n(cid:112)","")],
    alts={"A":r"\(\sqrt{(k/m)x^{2} - 2gh}\)","B":r"\(\sqrt{(k/m)x^{2} - gh}\)","C":r"\(\sqrt{(k/m)x^{2} - 3gh}\)","D":r"\(\sqrt{(k/m)x^{2} - 7gh}\)","E":r"\(\sqrt{(k/m)x^{2} - 4gh}\)"})
L.e(18,"conferido no recorte: texto sem erro. Casamento com 1410315 (P9726-Q029, URCA 2022.1) é OUTRA questão: mesmo modelo, números diferentes (−2≤−x≤−1 e 3≤y≤5 contra −3≤−x≤−2 e 1≤y≤5); questão distinta de outra edição, não casar",
    extra={"_nada":True} if False else None)
L.d["_nao_casa"]={"P9722-Q018":[1410315]}
L.e(22,"sistema linear (chave desenhada) transcrito do recorte; alternativa B conferida (S = {(0, 1/6, 1/6)})",
    full="(URCA/2022.2) Considere o sistema linear\n\n"+r"\(\begin{cases} 3x + 2y + 4z = 1 \\ 2x - y + z = 0 \\ x + 2y + 3z = 1 \end{cases}\)"+"\n\nO conjunto S formado pelas soluções (x, y, z) do sistema acima é dado por",
    alts={"A":r"S = {(1, 1, −1), (−\(\frac{1}{5}\), 0, \(\frac{2}{5}\))}","B":r"S = {(0, \(\frac{1}{6}\), \(\frac{1}{6}\))}","C":r"S = {(−\(\frac{1}{5}\), 0, \(\frac{2}{5}\))}","D":r"S = {(−\(\frac{1}{5}\), 0, \(\frac{2}{5}\)), (\(\frac{1}{4}\), \(\frac{1}{2}\), 0)}","E":"S = ∅"})
L.e(24,"alternativas B, C, D e E transcritas do recorte (frações e raiz que estavam embaralhadas)",
    alts={"A":r"−5 e \(\frac{1}{2}\)","B":r"\(\frac{5}{2}\) e −\(\frac{3}{2}\)","C":r"\(\frac{1}{2}\) e −7","D":r"\(\sqrt{2}\) e −5","E":r"−5 e \(\frac{\sqrt{2}}{2}\)"})
L.e(26,"alternativas com raiz/fração transcritas do recorte (E estava vazia); '√' solto do enunciado removido; figura do triângulo mantida",
    st=[("\n\n√","")],
    alts={"A":r"\(\sqrt{2}\)","B":r"\(\sqrt{3}\)","C":r"\(\frac{\sqrt{2}}{2}\)","D":r"\(\frac{\sqrt{3}}{2}\)","E":r"\(\frac{1}{2}\)"})
L.e(27,"fração 1/4 (alternativa A) estava solta no fim do enunciado e a alternativa E vazia: alternativas A–E refeitas do recorte (1/4, 1/5, 1/6, 1/7, 1/8)",
    st=[("\n\n"+r"\(\frac{1}{4}\)","")],
    alts={"A":r"\(\frac{1}{4}\)","B":r"\(\frac{1}{5}\)","C":r"\(\frac{1}{6}\)","D":r"\(\frac{1}{7}\)","E":r"\(\frac{1}{8}\)"})
L.e(28,"raízes das alternativas transcritas do recorte",
    alts={"A":"π","B":r"3\(\sqrt{2}\)","C":"9π","D":"3π","E":r"\(\sqrt{3}\)π"})
L.e(29,"raiz do enunciado e das alternativas transcritas do recorte; '√' solto removido",
    st=[("√\n\n",""),(r"2 \(\overline{2}\)x",r"2\(\sqrt{2}\)x")],
    alts={"A":"Im f = [2, +∞)","B":r"Im f = [2\(\sqrt{2}\), +∞)","C":r"Im f = (\(\sqrt{2}\), +∞)","D":r"Im f = [\(\sqrt{2}\), +∞)","E":"Im f = [0, +∞)"})
L.e(30,"raízes das alternativas transcritas do recorte; '√' solto removido; figura do cilindro mantida",
    st=[("\n\n√","")],
    alts={"A":r"96\(\sqrt{2}\)πcm<sup>3</sup>","B":r"96\(\sqrt{3}\)πcm<sup>3</sup>","C":r"98\(\sqrt{2}\)πcm<sup>3</sup>","D":r"98\(\sqrt{3}\)πcm<sup>3</sup>","E":"100πcm<sup>3</sup>"})
L.e(50,"conferido no recorte: as alternativas A e C são mesmo idênticas na prova (2 - 4 - 5 - 1 - 3); gabarito B. Último item ('bainha protetora') separado do anterior",
    st=[("embrião. ( ) bainha","embrião.\n\n( ) bainha")])
# fora das pendentes: achados na conferência geral
L.e(25,"conferência geral: razão 1/7 e a soma estavam fora de lugar (fração solta); refeito conforme o recorte da página",
 full=r"(URCA/2022.2) Considere a função afim \(f(x) = 2x - 3\) e a progressão aritmética \((a_{1}, a_{2}, a_{3}, \ldots, a_{50})\) de razão \(r = \frac{1}{7}\) e primeiro termo \(a_{1} = 3\). A soma"+"\n\n"+r"\(f(a_{1}) + f(a_{2}) + f(a_{3}) + \cdots + f(a_{50})\)"+"\n\né igual a")
L.e(36,"conferência geral: sinal de menos da alternativa B ('-126') trocado pelo sinal de menos tipográfico (−126), como na prova",alts={"B":"−126"})
L.grava()

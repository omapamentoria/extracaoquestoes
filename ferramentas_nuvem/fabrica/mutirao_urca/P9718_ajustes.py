# Correções das pendentes da P9718 (URCA 2021.1 dia 1), lidas nos recortes. Idempotente.
import os,sys,json,re
R='/home/user/extracaoquestoes'
D=R+'/ferramentas_nuvem/fabrica/correcoes_parciais_urca'
OUT=D+'/P9718.json'
json.dump({},open(OUT,'w'))
c={}
def full(o,st,alts=None,rem=None,mot="",extra=None):
    e={"motivo":mot or "enunciado/alternativas com fórmulas lidos no recorte e transcritos em KaTeX","statement_sub":[[r"(?s)\A.*\Z",st]]}
    if alts: e["alternativas"]=dict(zip("ABCDE",alts))
    if rem: e["remove_imagens"]=rem
    if extra: e["imagens_extra"]=extra
    c[o]=e
full('P9718-Q014',"(URCA/2021.1) Uma luz de laser (sabe-se que o laser é uma fonte de luz monocromática) se desloca sobre uma superfície de interface entre o ar e um líquido (a luz do laser sai do líquido para o ar). Sabendo que o índice de refração do líquido é igual \\(n_l = \\sqrt{2}\\) e do ar é aproximadamente \\(n_{Ar} = 1\\) marque a alternativa que representa o ângulo crítico, em graus, entre o ar e esse líquido.",
  mot="raiz quadrada do índice de refração (√2) lida no recorte; alternativas conferidas")
full('P9718-Q017',"(URCA/2021.1) Considere a equação matricial \\(\\begin{bmatrix} -1 & 0 & 1 \\\\ 2 & 3 & -1 \\\\ 1 & 4 & -1 \\end{bmatrix} X = \\begin{bmatrix} 3 \\\\ 1 \\\\ -1 \\end{bmatrix}\\). A soma dos elementos da matriz \\(X\\) é:",
  mot="matrizes (colchetes desenhados) lidas no recorte e transcritas; alternativas já corretas; conferido: soma = 17/2 (A)")
M=lambda a,b: "\\(S = \\left\\{x \\in \\mathbb{R} \\mid %s \\text{ ou } x = \\pm\\frac{\\pi}{%d} + 2k\\pi\\right\\}\\)"%(a,b)
full('P9718-Q023',"(URCA/2021.1) Para quais valores de \\(x\\) vale a igualdade \\(2\\cos^{2}x + \\cos x - 1 = 0\\)?",
  [M("x = \\pi + 2k\\pi",4),M("x = \\pi + 2k\\pi",3),M("x = 2k\\pi",3),M("x = \\pi + 2k\\pi",6),M("x = (k+1)\\pi",3)],
  mot="chaves de conjunto (cid) e símbolos lidos no recorte; alternativas A–E reescritas em KaTeX")
S="\\(S = \\left\\{x \\in \\mathbb{R} \\mid %s\\right\\}\\)"
full('P9718-Q026',"(URCA/2021.1) A solução da inequação exponencial \\(\\left(\\frac{1}{3}\\right)^{\\log_{2}(x-1)} \\le \\left(\\frac{1}{3}\\right)^{\\log_{1/2}(x-2)}\\) é:",
  [S%"x \\le \\frac{3-\\sqrt{5}}{2} \\text{ ou } x \\ge \\frac{3+\\sqrt{5}}{2}",S%"x \\le 1 \\text{ ou } x \\ge 2",S%"\\frac{3-\\sqrt{5}}{2} \\le x \\le \\frac{3+\\sqrt{5}}{2}",S%"1 \\le x \\le 2","\\(S = \\mathbb{R}\\)"],[1],
  "inequação e alternativas (raízes, chaves) lidas no recorte; imagem 1 (a própria inequação) removida por já estar em texto")
full('P9718-Q029',"(URCA/2021.1) Um tetraedro regular tem área total igual a \\(36\\sqrt{3}\\,cm^{2}\\). Determine sua altura.",
  ["\\(2\\sqrt{2}\\,cm\\)","\\(3\\sqrt{3}\\,cm\\)","\\(2\\sqrt{6}\\,cm\\)","\\(2\\sqrt{3}\\,cm\\)","\\(3\\sqrt{6}\\,cm\\)"],
  mot="raízes lidas no recorte; conferido: aresta 6, altura 2√6 (C)")
full('P9718-Q034',"(URCA/2021.1) Em uma aula prática de Química Orgânica foi solicitado aos alunos a obtenção do acetato de benzila, substância obtida da reação entre o ácido acético e o álcool benzílico. O acetato de benzila encontra aplicação tecnológica em diversos campos da indústria médica, farmacêutica e química. É um dos compostos aromáticos para atração de abelhas da espécie Euglossini na Mata Atlântica.\n\n{{img:1}}\n\nDentre as alternativas qual apresenta a fórmula do acetato de benzila.",
  ["{{imgx:%d}}"%k for k in range(1,6)],[2],
  "alternativas são estruturas químicas desenhadas: a imagem única das 5 foi recortada em 5 imagens (A–E), uma por alternativa; reação (imagem 1) mantida",
  [D+'/P9718_img/P9718_Q034_%s.png'%L for L in 'ABCDE'])
# ---- conferências gerais ----
full('P9718-Q028',"(URCA/2021.1) Determine o centro \\(C\\) e a excentricidade \\(e\\) da elipse \\(9x^{2} - 18x + 4y^{2} + 8y - 167 = 0\\).",
  ["\\(C = (1,-1)\\) e \\(e = \\frac{\\sqrt{5}}{3}\\)","\\(C = (1,-1)\\) e \\(e = \\frac{\\sqrt{5}}{2}\\)","\\(C = (1,-1)\\) e \\(e = \\frac{5}{4}\\)","\\(C = (1,-1)\\) e \\(e = \\frac{9}{4}\\)","\\(C = (-1,1)\\) e \\(e = \\frac{4}{9}\\)"],
  mot="(conferência geral) frações com raiz das alternativas A e B tinham se perdido ('3 √ 5', 'e = 2') e o √5 solto no fim do enunciado; refeito lendo a página; conferido: e = √5/3 (A)")
c['P9718-Q027']={"motivo":"(conferência geral) hífen de quebra de linha desfeito: 'SELE- TIVO' -> 'SELETIVO'","texto_sub":[[re.escape("SELE- TIVO"),"SELETIVO"]]}
c['_fora']={'P9718-Q041':"(conferência geral) o enunciado no PDF original NÃO tem a pergunta: termina em 'Veja a seguir, as informações contidas na bula...' + composição/dados, sem dizer o que calcular; as alternativas são pares de concentrações (mol/L) — não dá para saber que concentrações pedem (gabarito oficial B)"}
json.dump(c,open(OUT,'w'),ensure_ascii=False,indent=1)

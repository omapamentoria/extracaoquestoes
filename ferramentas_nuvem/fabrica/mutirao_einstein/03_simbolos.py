import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
from eins import add,crop
ALL=r"(?s)\A.*\Z"
add('P6064-Q040',motivo='vetor B (campo magnético) era desenho sem texto; lido no recorte; quebra de linha no meio da frase',
    statement_sub=[[r"Nessa\n\nregião atua um campo magnético uniforme , perpendicular","Nessa região atua um campo magnético uniforme \\(\\vec{B}\\), perpendicular"]])
add('P6096-Q041',motivo='fração 2/5 era desenho sem texto; lida no recorte',
    statement_sub=[[r"números de litros\n\nde sorvete de chocolate e de baunilha vendidos foi igual a \.","números de litros de sorvete de chocolate e de baunilha vendidos foi igual a \\(\\dfrac{2}{5}\\)."]])
add('P6096-Q042',motivo='fração 1/4 do enunciado e frações das alternativas (3/4, 8/9, 4/5, 5/8, 7/8) lidas no recorte',
    statement_sub=[[r"ser\n\nsorteado é igual a \. Para sortear um número de 1 a 8,\n\nPatrícia","ser sorteado é igual a \\(\\dfrac{1}{4}\\). Para sortear um número de 1 a 8, Patrícia"]],
    alternativas={'A':'\\(\\dfrac{3}{4}\\)','B':'\\(\\dfrac{8}{9}\\)','C':'\\(\\dfrac{4}{5}\\)','D':'\\(\\dfrac{5}{8}\\)','E':'\\(\\dfrac{7}{8}\\)'},remove_imagens=[1,2,3,4,5])
add('P6101-Q043',motivo='símbolo ℝ (conjunto dos reais) sem tradução no PDF; lido no recorte',
    statement_sub=[[r"A = \{x ∈  : \| x – 1\| < 4 \+ x\}","\\(A = \\{x \\in \\mathbb{R} : |x-1| < 4+x\\}\\)"],[r"B = \{x ∈  : x \+ \| x \| < 5\}","\\(B = \\{x \\in \\mathbb{R} : x+|x| < 5\\}\\)"]])
add('P6101-Q046',motivo='sistema linear (chave grande) e frações das alternativas lidos no recorte',
    statement_sub=[[ALL,"Seja α um número real para o qual o sistema linear \\(\\begin{cases}(\\operatorname{sen}\\alpha)\\cdot x - y = 0,\\\\ (\\cos\\alpha)\\cdot x + (\\operatorname{sen}\\alpha)\\cdot y = 0,\\end{cases}\\) nas variáveis x e y, possui infinitas soluções.\n\nNestas condições o valor de cos α é:"]],
    alternativas={'A':'\\(\\dfrac{\\sqrt{2}}{2}\\)','B':'\\(\\dfrac{1+\\sqrt{5}}{2}\\)','C':'\\(\\dfrac{-1+\\sqrt{5}}{2}\\)','D':'\\(\\dfrac{1-\\sqrt{5}}{2}\\)','E':'\\(\\dfrac{\\sqrt{3}}{2}\\)'})
KC='\\(K_c=[\\mathrm{CO_2}]\\)'; KC2='\\(K_c=\\dfrac{[\\mathrm{CaO}]\\cdot[\\mathrm{CO_2}]}{[\\mathrm{CaCO_3}]}\\)'
add('P6069-Q034',motivo='lacunas (traços) e fórmulas Kc das alternativas lidas no recorte; imagem 2 era só o recorte das fórmulas das alternativas',
    statement_sub=[[ALL,"As figuras 1 e 2 representam o equilíbrio ________ entre carbonato de cálcio (CaCO<sub>3</sub>), óxido de cálcio (CaO) e dióxido de carbono (CO<sub>2</sub>). Nesse equilíbrio, verifica-se que a pressão parcial do gás ________ da quantidade de sólidos presente no sistema e que a constante de equilíbrio para a decomposição do CaCO<sub>3</sub> é expressa por ________.\n\n{{img:1}}\n\n{{fonte:1}}\n\nAs lacunas do texto são preenchidas, respectivamente, por:"]],
    alternativas={'A':'heterogêneo; independe; '+KC,'B':'heterogêneo; independe; '+KC2,'C':'homogêneo; independe; '+KC,'D':'heterogêneo; depende; '+KC,'E':'homogêneo; depende; '+KC2},remove_imagens=[2])
# Q24 (2025): monções e cinco climogramas
O='P6088-Q024'
box={'info':(0,85,405,500),'A':(35,565,335,830),'B':(35,875,335,1135),'C':(446,0,735,255),'D':(446,300,735,560),'E':(446,610,735,870)}
ps=[crop(O,b,f'X_Q024_{k}.png') for k,b in box.items()]
add(O,motivo='enunciado e alternativas misturados pelo extrator; infográfico e os 5 climogramas recortados da página; fonte de cada climograma é a mesma (climate-data.org)',
    statement_sub=[[ALL,"Examine a imagem que apresenta o funcionamento das monções.\n\n{{imgx:1}}\n\nO climograma que representa as características das monções no Sul asiático é:"]],
    alternativas_lista=[['A','{{imgx:2}}'],['B','{{imgx:3}}'],['C','{{imgx:4}}'],['D','{{imgx:5}}'],['E','{{imgx:6}}']],remove_imagens=[1,2,3,4],imagens_extra=ps,apos_alternativas='',fontes=[])

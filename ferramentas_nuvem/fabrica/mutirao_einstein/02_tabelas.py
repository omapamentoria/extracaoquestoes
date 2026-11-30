import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
from eins import add,crop
ALL=r"(?s)\A.*\Z"
add('P6060-Q031',motivo='tabela conferida com o recorte: confere')
add('P6064-Q038',motivo='tabela de sen α estava vazia no extrator; transcrita do recorte (a figura já tem os raios); n_Ar solto no fim da frase',
    statement_sub=[[r"\|  \|  \|\n\|---\|---\|\n(?:\|  \|  \|\n)+\n?Considerando","| α | sen α |\n|---|---|\n| 25º | 0,43 |\n| 30º | 0,50 |\n| 35º | 0,57 |\n| 40º | 0,64 |\n| 45º | 0,70 |\n| 60º | 0,87 |\n| 90º | 1,00 |\n\nConsiderando"],
                   [r"n = 1, a medida do ângulo α indicado na figura é, aproximadamente,<sup>Ar</sup>","n<sub>Ar</sub> = 1, a medida do ângulo α indicado na figura é, aproximadamente,"]])
add('P6073-Q047',motivo='alternativas são frações desenhadas (A 6/5, B 2/3, C 8/15, D 1/2, E 2/5), lidas no recorte; tabela confere',
    alternativas={'A':'\\(\\dfrac{6}{5}\\)','B':'\\(\\dfrac{2}{3}\\)','C':'\\(\\dfrac{8}{15}\\)','D':'\\(\\dfrac{1}{2}\\)','E':'\\(\\dfrac{2}{5}\\)'},remove_imagens=[1,2,3,4,5])
add('P6078-Q031',motivo='tabela confere com o recorte; quebras de linha no meio das afirmações Y e Z',
    statement_sub=[[r"(?s)(?<=homogênea e seus componentes não podem)\s*\n\s*(?=ser separados)"," "],[r"(?s)(?<=heterogênea e seus componentes não podem)\s*\n\s*(?=ser separados)"," "]])
add('P6078-Q032',motivo='cabeçalho da tabela: fórmula K2Cr2O7 estava desmontada; transcrito do recorte',
    statement_sub=[[r"\| Tubo de Ensaio \| Volume de água adicionado a 20 oC \(mL\) \| Massa de K Cr O 2 2 7 adicionada\(g\) \|","| Tubo de Ensaio | Volume de água adicionado a 20 <sup>o</sup>C (mL) | Massa de K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> adicionada (g) |"]])
p=crop('P6101-Q039',(0,115,410,330),'X_Q039_1.png')
add('P6101-Q039',motivo='as duas ondas viraram tabelas vazias no extrator; figura recortada da página',
    statement_sub=[[ALL,"Por uma mesma corda elástica homogênea mantida sob tração constante, propagam-se, em situações distintas, uma onda 1, de frequência f<sub>1</sub>, e uma onda 2, de frequência f<sub>2</sub>, como mostra a figura.\n\n{{imgx:1}}\n\nMantidas as condições descritas, o valor da relação \\(\\dfrac{f_{1}}{f_{2}}\\) é:"]],
    alternativas={'A':'\\(\\dfrac{1}{4}\\)','B':'4','C':'\\(\\dfrac{1}{3}\\)','D':'2','E':'\\(\\dfrac{1}{2}\\)'},imagens_extra=[p])

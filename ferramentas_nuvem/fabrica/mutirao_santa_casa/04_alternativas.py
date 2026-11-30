# Alternativas desenhadas (estruturas, frações, pinturas) e figuras recortadas da página; lidas/recortadas do recorte. Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *
# P7053-Q060: estruturas (cada alternativa recortada inteira, com os O/OH que estavam soltos)
bx=dict(A=(30,92,170,128),B=(30,138,170,202),C=(30,208,150,272),D=(30,290,200,328),E=(30,342,170,398))
fs=[crop('P7053-Q060',b,f'X_Q060_{l}.png') for l,b in bx.items()]
add('P7053-Q060',motivo='alternativas são fórmulas estruturais desenhadas; cada uma recortada inteira da página (as imagens do extrator estavam sem os O/OH, que apareciam como texto solto)',
    remove_imagens=[1,2,3,4,5],imagens_extra=fs,alternativas={l:'{{imgx:%d}}'%(i+1) for i,l in enumerate('ABCDE')})
# P7067-Q010: obras de arte em duas colunas (C, D e E não tinham sido extraídas; A e B misturadas com o texto-base seguinte)
bx=dict(A=(36,196,252,410),B=(36,412,252,600),C=(258,16,480,205),D=(258,208,480,418),E=(258,420,480,556))
fs=[croppg('P7067',5,b,f'X_Q010_{l}.png') for l,b in bx.items()]
add('P7067-Q010',motivo='as cinco obras (A René Magritte, B August Schenck, C Andy Warhol, D Norman Rockwell, E Pablo Picasso) recortadas da página 5 com a legenda; o texto-base das questões 11–17 que estava dentro da alternativa B foi para as questões 11–17',
    remove_imagens=[1,2],imagens_extra=fs,alternativas={l:'{{imgx:%d}}'%(i+1) for i,l in enumerate('ABCDE')},fontes=['(Chris Baldick. *The Concise Oxford Dictionary of Literary Terms*, 2001. Adaptado.)'],
    statement_sub=[[r'\n\n\{\{fonte:2\}\}','']])
add('P7057-Q073',motivo='alternativas (áreas com raiz e π) desenhadas; lidas no recorte: 13 200+1700π; 9 300√2+1600π; 13 200+2 200π; 9 300√2+1700π; 13 200+1600π',remove_imagens=[2,3,4,5],
    alternativas={'A':r'\(13\,200+1700\pi\)','B':r'\(9\,300\sqrt{2}+1600\pi\)','C':r'\(13\,200+2\,200\pi\)','D':r'\(9\,300\sqrt{2}+1700\pi\)','E':r'\(13\,200+1600\pi\)'})
add('P7075-Q080',motivo='alternativas (áreas com raiz) desenhadas; lidas no recorte: 1560√13, 1540√11, 1520√19, 1580√15, 1600√17 cm²',remove_imagens=[2,3,4,5,6],
    alternativas={'A':r'\(1560\sqrt{13}\ \text{cm}^{2}\)','B':r'\(1540\sqrt{11}\ \text{cm}^{2}\)','C':r'\(1520\sqrt{19}\ \text{cm}^{2}\)','D':r'\(1580\sqrt{15}\ \text{cm}^{2}\)','E':r'\(1600\sqrt{17}\ \text{cm}^{2}\)'})
# P7048-Q079: matrizes (imagens) e duas telas verdes que o extrator transformou em tabelas vazias
g=[crop('P7048-Q079',(95,348,320,534),'X_Q079_1.png'),crop('P7048-Q079',(95,858,320,1044),'X_Q079_2.png')]
add('P7048-Q079',motivo='as duas representações gráficas (quadriculados verdes) viraram tabelas vazias no extrator; recortadas da página. Matrizes M e N mantidas como imagens. Alternativas (M^t, M^-1) reescritas',
    imagens_extra=g,statement_sub=[[ALL,"Observe a matriz M e sua representação gráfica na tela de um computador, com 0 representando pixel branco e 1 representando pixel verde.\n\n{{img:1}}\n\n{{imgx:1}}\n\nSeja N a matriz dada por:\n\n{{img:2}}\n\nConsidere a representação gráfica a seguir:\n\n{{imgx:2}}\n\nUma operação matricial que resulta nessa representação é"]],
    alternativas={'A':r'\(M^{t}-N\)','B':r'\(N-M^{t}\)','C':r'\(M^{-1}-N\)','D':r'\(M^{t}+N\)','E':r'\(M^{-1}+N\)'})
add('P7075-Q054',motivo='tabela de condições conferida com o recorte (T = 125 °C com o "o" sobrescrito, uma linha por dado); equações (imagem) conferidas',
    statement_sub=[[r"\| V = 10 L T = 125 oC P = 1,0 atm \| V = 2 L T = 125 oC P = 5,0 atm \|","| V = 10 L<br>T = 125 <sup>o</sup>C<br>P = 1,0 atm | V = 2 L<br>T = 5<br>P = 5,0 atm |".replace('T = 5<br>','T = 125 <sup>o</sup>C<br>')]])
# gabarito oficial "N" = anulada (conferido no PDF oficial da prova): só confirmam a leitura
add('P7048-Q012',motivo='gabarito oficial "12 - N" = anulada (PDF oficial, versão 3); questão conferida com o recorte (texto em inglês completo)')
add('P7048-Q073',motivo='gabarito oficial "73 - N" = anulada (PDF oficial, versão 3); questão e figura conferidas com o recorte')
addsub('P7057-Q077','fórmula T(t) = (T0 – TR)e^(–rt) + TR com marcação quebrada e "In" no lugar de "ln"; corrigidos pelo recorte',
    (r"\*e\*\*\*<sup>–</sup>\*\*<sup>rt</sup>","*e*<sup>–rt</sup>"),(r"\(T<sub>0</sub> – T<sub>R</sub>\)\*e\*<sup>–rt</sup>","(T<sub>0</sub> – T<sub>R</sub>)*e*<sup>–rt</sup>"),("In 0,225","ln 0,225"))

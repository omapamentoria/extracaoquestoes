# UFRGS 2014 Quimica (P9090): Q29 Cℓ; Q44 alternativas = 5 graficos (imagem unica dividida em 5 faixas iguais); Q45 tabela; Q46-48 setas/expoentes.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
from PIL import Image
qf,qs,por=prova("P9090"); D=os.path.dirname(qf)
def refaz(n,enun,A=None,fica=None):
    q=por[n]; q["enunciado"]=enun
    if fica is not None: q["imagens"]=[i for i in q["imagens"] if i["id"] in fica]
    if A: q["alternativas"]=[{"letra":L,"texto":t} for L,t in zip("ABCDE",A)]
q=por[29]
refaz(29,"O governo francês estabeleceu, no século XVIII, um prêmio para quem criasse um processo simples de transformação de sal comum em carbonato de sódio (barrilha). Assim, Nicolas Leblanc desenvolveu um processo que pode ser representado pela sequência de reações abaixo, já balanceadas.\n\n1 - 2 NaCℓ (s) + H<sub>2</sub>SO<sub>4</sub> (aq) → Na<sub>2</sub>SO<sub>4</sub> (s) + 2 HCℓ (g)  \n2 - Na<sub>2</sub>SO<sub>4</sub> (s) + 4 C (s) → **X** + 4 CO (g)  \n3 - Na<sub>2</sub>S (s) + CaCO<sub>3</sub> (s) → **Y** + CaS (s)\n\nNessa sequência de reações, os produtos **X** e **Y** são, respectivamente,")
motivo("P9090",29,"'Cℓ' (cloro) e setas das reações conferidos no recorte da pág. 3 (UFRGS/04)")
motivo("P9090",38,"estrutura do híbrido é figura (img 1); a legenda 'híbrido curcumin-talidomida' é texto do recorte da pág. 6 — conferido (UFRGS/04)")
q=por[44]; q["alternativas"]=[]; im=Image.open(D+"/img/Q044_img1.png"); w,h=im.size; b=h/5; q["imagens"]=[]
for i,L in enumerate("ABCDE"):
    im.crop((0,int(i*b),w,int((i+1)*b))).save(f"{D}/img/Q044_alt{L}.png"); n=add_img(q,f"Q044_alt{L}.png",8,(0,0,0,0)); q["alternativas"].append({"letra":L,"texto":"{{img:%d}}"%n})
q["enunciado"]="Um sistema constituído de gelo e água, em repouso a 0 °C, é aquecido gradualmente até que se obtenha apenas água líquida, na temperatura ambiente. Qual dos gráficos a seguir melhor representa a curva da temperatura em função do tempo?"
motivo("P9090",44,"alternativas A–E são 5 gráficos: imagem única da pág. 8 dividida em 5 faixas (UFRGS/04)")
refaz(45,"O tempo de meia-vida é definido como o tempo necessário para que a concentração inicial de reagente seja reduzida à metade. Uma reação química do tipo A → B tem a concentração do reagente A e a velocidade instantânea de decomposição monitoradas ao longo do tempo, resultando na tabela abaixo.\n\n| t (min) | [A] (mol L<sup>–1</sup>) | v (mol L<sup>–1</sup> min<sup>–1</sup>) |\n|---|---|---|\n| 0 | 1,20 | 0,0832 |\n| 5 | 0,85 | 0,0590 |\n| 10 | 0,60 | 0,0416 |\n| 15 | 0,42 | 0,0294 |\n| 20 | 0,30 | 0,0208 |\n\nA ordem dessa reação e o tempo de meia-vida do reagente A são, respectivamente,",fica=())
motivo("P9090",45,"tabela transcrita do recorte da pág. 9; conferida (primeira ordem, meia-vida 10 min = C) (UFRGS/04)")
refaz(46,"A reação global de oxidação do SO<sub>2</sub> é representada por\n\nSO<sub>2</sub> (g) + ½ O<sub>2</sub> (g) → SO<sub>3</sub> (g).\n\nNa presença de NO<sub>2</sub>, essa reação é processada em duas etapas que ocorrem no mesmo recipiente, conforme representado abaixo.\n\nNO<sub>2</sub> (g) + SO<sub>2</sub> (g) → SO<sub>3</sub> (g) + NO (g)  \nNO (g) + ½ O<sub>2</sub> (g) → NO<sub>2</sub> (g)\n\nAssinale a alternativa que preenche corretamente as lacunas do enunciado abaixo, na ordem em que aparecem.\n\nEm relação à reação global, o NO<sub>2</sub> é um ........ e sua concentração ........ com o tempo.",fica=())
motivo("P9090",46,"setas das reações conferidas no recorte da pág. 9 (UFRGS/04)")
refaz(47,"Abaixo estão mostradas duas reações em fase gasosa, com suas respectivas constantes de equilíbrio.\n\nCO (g) + H<sub>2</sub>O (g) → CO<sub>2</sub> (g) + H<sub>2</sub> (g)  K = 0,23  \nCH<sub>4</sub> (g) + H<sub>2</sub>O (g) → CO (g) + 3 H<sub>2</sub> (g)  K = 0,20\n\nPode-se concluir que, nessas mesmas condições, a constante de equilíbrio para a reação\n\nCH<sub>4</sub> (g) + 2 H<sub>2</sub>O (g) → CO<sub>2</sub> (g) + 4 H<sub>2</sub> (g)\n\né de",fica=())
motivo("P9090",47,"setas das reações conferidas no recorte da pág. 9 (UFRGS/04)")
E="10<sup>–%s</sup>"
refaz(48,"Uma solução diluída de HCℓ, utilizada para limpeza, apresenta pH igual a 3,0.\n\nQuais são as concentrações de OH<sup>–</sup> e Cℓ<sup>–</sup>, em mol L<sup>–1</sup>, respectivamente, nessa solução?",
 [f"11,0 × {E%7} e 3,0 × {E%7}",f"1,0 × {E%7} e 1,0 × {E%3}",f"1,0 × {E%11} e 1,0 × {E%3}",f"11,0 × {E%12} e 1,0 × {E%3}",f"1,0 × {E%7} e 3,0 × {E%1}"],fica=())
motivo("P9090",48,"expoentes das alternativas transcritos do recorte da pág. 9; conferido (OH⁻=1,0×10⁻¹¹ e Cℓ⁻=1,0×10⁻³ = C) (UFRGS/04)")
salva(qf,qs)

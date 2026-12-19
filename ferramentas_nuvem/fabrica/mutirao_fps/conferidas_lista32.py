FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13643 (Odontologia 2020.1 dia 1) e P13645 (dia 2) -- uma coluna em todas as páginas (NAO_DIVIDE)
ok("P13643-Q027",motivo="figura do sistema endócrino conferida; 'Adaptado de' é o crédito")
ok("P13643-Q029",motivo="órgãos do corpo conferidos; 'Adaptado de' é o crédito")
ok("P13643-Q031",motivo="estrela-do-mar conferida; 'Adaptado de' é o crédito")
ok("P13643-Q034",motivo="figura da respiração celular conferida; 'Adaptado de' é o crédito")
ok("P13643-Q036",motivo="figura da membrana plasmática conferida; 'Adaptado de' é o crédito")
ok("P13643-Q048",motivo="fotografia do relevo conferida; 'Fonte' é o crédito")
ok("P13643-Q049",motivo="figura da bacia hidrográfica conferida; 'Fonte' é o crédito")
ok("P13643-Q051",motivo="ilustração da zona de subdução conferida; 'Adaptado de' é o crédito")
ok("P13645-Q017",motivo="tabela nutricional (imagem) conferida no recorte: 360 g ÷ 15 g por biscoito = 24")
full(L,"P13645-Q025","O Sr. João sai de casa caminhando com velocidade escalar constante de 3,6 km/h, para ir à padaria que está a uma distância de 1,8 km. Depois de transcorridos 10 minutos, seu filho Joãozinho sai de casa correndo para levar o cartão de crédito que seu pai havia esquecido. Joãozinho encontra o seu pai no instante em que este chega à padaria. Determine a velocidade escalar média de Joãozinho.",
     alts=["5,0 km/h","5,4 km/h","5,8 km/h","6,0 km/h","6,5 km/h"],remove=[1,2,3,4,5],
     motivo="as 5 alternativas (valores com km/h) eram imagens soltas: lidas no recorte e transcritas como texto (1,8 km em 20 min = 5,4 km/h)")
full(L,"P13645-Q027","No sistema mostrado abaixo, o corpo de massa **M** desliza sobre a superfície horizontal de uma mesa sem atrito, puxado pelo corpo de massa **m** que se desloca verticalmente. Os corpos **M** e **m** estão conectados entre si por uma corda inextensível de massa desprezível, que passa por uma polia de massa também desprezível. Sabe-se que **M** = 4**m** e que a aceleração da gravidade no local é \\(g = 10\\ m/s^2\\). Determine a aceleração do conjunto dos dois blocos.\n\n{{img:2}}",
     remove=[1],motivo="a aceleração da gravidade (g = 10 m/s²) era uma imagem pequena solta e a frase ficou cortada: lida no recorte e transcrita em KaTeX; figura da mesa mantida")
full(L,"P13645-Q028","Um mol de um gás monoatômico ideal sofre a transformação \\(A \\to B \\to C\\) mostrada no diagrama P-V abaixo. Determine a relação entre as temperaturas nos estados A e C.\n\n{{imgx:1}}",
     alts=["\\(T_A = 0{,}5 \\times T_C\\)","\\(T_A = 1{,}0 \\times T_C\\)","\\(T_A = 1{,}5 \\times T_C\\)","\\(T_A = 2{,}0 \\times T_C\\)","\\(T_A = 2{,}5 \\times T_C\\)"],remove=[1,2,3,4,5],extra=[FG+"P13645_Q028_diagrama.png"],
     motivo="as alternativas e a transformação A→B→C eram imagens soltas, e o diagrama P×V estava fora do enunciado: alternativas lidas no recorte (KaTeX), diagrama recortado da página 12 (A: 3×2 = 6; C: 1×3 = 3 → T_A = 2 T_C)")
full(L,"P13645-Q030","A quinta corda de um violão afinado emite vibrações sonoras no modo fundamental com frequência de 220 Hz (a nota musical lá). Determine a frequência emitida no modo fundamental quando o violonista prende a quinta corda na metade do seu comprimento. Suponha que a velocidade do som permanece constante em ambas as situações.",
     alts=["110 Hz","220 Hz","330 Hz","440 Hz","550 Hz"],remove=[1,2,3,4,5],
     motivo="as 5 alternativas (110 Hz … 550 Hz) eram imagens soltas: lidas no recorte e transcritas como texto")
full(L,"P13645-Q032","A figura abaixo mostra uma barra horizontal metálica de comprimento \\(L = 10\\ cm\\) e massa \\(m\\), através da qual flui uma corrente elétrica DC \\(I = 1{,}0\\ A\\). A barra está submetida a um campo magnético \\(B = 10\\ T\\) que aponta para fora da página.\n\n{{img:2}}\n\nDetermine a massa da barra metálica para que a força resultante sobre ela seja nula. Considere que os fios verticais que injetam a corrente na barra horizontal possuem massa desprezível e que a aceleração da gravidade é \\(g = 10\\ m/s^2\\).",
     remove=[1],motivo="L, m, I, B e g (letras e valores com itálico/unidade) estavam fora do texto, em imagens pequenas: lidos no recorte e transcritos em KaTeX; figura da barra mantida (B·I·L = 1 N = m·g → m = 0,1 kg)")
full(L,"P13645-Q033","Um capacitor de \\(20\\ mF\\) e tensão de 30 V está totalmente carregado. A energia deste capacitor é utilizada para acionar um motor sem atrito que levanta um tijolo de 0,5 kg de massa. Determine a altura \\(h\\) alcançada pelo tijolo, após o capacitor descarregar totalmente. Dê a resposta em metros. A energia armazenada em um capacitor ideal é dada por \\(U = \\frac{1}{2} C V^2\\). Considere \\(g = 10\\ m/s^2\\).\n\n{{imgx:1}}",
     alts=["1,8 m","1,6 m","1,4 m","1,2 m","1,0 m"],remove=[1,2,3,4,5,6],extra=[FG+"P13645_Q033_motor.png"],
     motivo="a capacitância, a fórmula da energia e as alternativas eram imagens soltas (e a figura do motor estava colada na alternativa E): tudo relido no recorte; figura do motor recortada da página 13 (U = 9 J; h = 9/(0,5·10) = 1,8 m)")
full(L,"P13645-Q034","A figura (A) abaixo mostra que o olho míope de uma determinada pessoa enxerga perfeitamente um objeto localizado à distância \\(O\\). Porém se o objeto estiver no infinito, objeto \\(O'\\), a imagem se forma antes da retina, como mostra a figura (B). Determine a distância focal que a lente divergente deve ter para corrigir este defeito de visão, como mostra a figura (C). O objeto \\(O'\\) passa a ter a sua imagem localizada a uma distância de 40 cm à esquerda da lente.\n\n{{img:1}}",
     alts=["+ 40 cm","+ (1/40) cm","− 40 cm","− (1/40) cm","− 80 cm"],
     motivo="as alternativas não tinham sido extraídas e a figura estava antes do enunciado: alternativas lidas no recorte (A + 40 cm; B + 1/40 cm; C − 40 cm; D − 1/40 cm; E − 80 cm), figura (olho míope A, B, C) colocada depois do texto")

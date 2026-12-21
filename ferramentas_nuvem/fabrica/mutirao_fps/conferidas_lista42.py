# FPS 2026.1 (P13701 Medicina d1, P13703 Medicina d2, P13705 Grupo 1 d2) — pendentes lidos nos recortes
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
ok("P13701-Q006",motivo="tabela das empresas A e B conferida na página (médias, medianas e desvios-padrão iguais)")
full(L,"P13701-Q007","Durante um treinamento com carro no pátio de uma autoescola, uma aluna-condutora deve passar por dois semáforos em seu percurso. Um deles fica vermelho por 10 segundos e volta a ficar vermelho após 15 segundos; o outro semáforo, de modo independente do primeiro, também fica vermelho por 10 segundos e volta a ficar vermelho depois de 15 segundos. Qual a probabilidade de a aluna ter encontrado ao menos um semáforo vermelho durante o percurso?",
     alts=[r"\(\frac{9}{25}\)",r"\(\frac{4}{25}\)",r"\(\frac{16}{25}\)",r"\(\frac{12}{25}\)",r"\(\frac{20}{25}\)"],
     motivo="a fração da alternativa A tinha ido parar no enunciado: refeito como na página 2")
ok("P13701-Q042",motivo="figura da usina geotérmica conferida; 'Disponível em' é o crédito")
ok("P13701-Q045",motivo="três pirâmides etárias (México, Estados Unidos, Canadá) conferidas; 'populationpyramid' é o crédito")
raw("P13703-Q024","expoente da constante (10²⁸) tinha virado '1028': corrigido conforme a página",statement_sub=[[r"2,0 x 1028","2,0 x 10<sup>28</sup>"]])
ok("P13705-Q033",motivo="equação nuclear (figura) e símbolos das alternativas conferidos na página")
full(L,"P13705-Q034","Uma determinada amostra de gás oxigênio, utilizado em terapia respiratória, passa por um aquecimento à pressão constante, acarretando variação de seu volume. Assinale o gráfico que representa essa transformação.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4,5],extra=[FG+"P13705_Q034_%s.png"%x for x in "ABCDE"],
     motivo="os 5 gráficos estavam desordenados e o B faltava: cada gráfico recortado da página 13 (sem a letra) e posto na sua alternativa")
full(L,"P13705-Q035","O consumo excessivo de gorduras trans, presentes em produtos industrializados, como margarinas, biscoitos e frituras, está associado ao aumento do risco de doenças cardiovasculares, como aterosclerose e infarto do miocárdio. Indique, entre as estruturas abaixo, aquela que constitui um exemplo de gordura trans.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4],extra=[FG+"P13705_Q035_%s.png"%x for x in "ABCDE"],
     motivo="as estruturas A e B estavam numa imagem junto do enunciado: as 5 estruturas recortadas da página 13 (sem a letra), cada uma na sua alternativa")
ok("P13705-Q047",motivo="tabela de razões trigonométricas de 14° conferida (seno 0,24; cosseno 0,97; tangente 0,25)")
_c=_carrega(L); _c.setdefault("_casa",{}).update({
 "P13701-Q033":[7719,"mesma questão do banco antigo (Tipo 01, alternativas na mesma ordem, gabarito A); o antigo tinha a alternativa C cortada"],
 "P13703-Q024":[7675,"mesma questão do banco antigo (Tipo 01, alternativas na mesma ordem, gabarito B)"],
 "P13705-Q033":[7721,"mesma questão do banco antigo (Tipo 01, alternativas na mesma ordem, gabarito B)"],
 "P13705-Q047":[7782,"mesma questão do banco antigo (Tipo 01, alternativas na mesma ordem, gabarito E)"]}); _grava(L,_c)
# ---- P13703 (Medicina 2026.1 dia 2): correções lidas na página (Q1 sem a proposta de redação)
raw("P13703-Q001","item 4 estava colado ao item 3 na mesma linha: separado como na página 5 (a proposta de redação com os Textos 1–4 foi tirada: não faz parte da questão)",statement_sub=[[r"carbono\. 4\)","carbono.\n\n4)"]])
raw("P13703-Q012","frase cortada em dois parágrafos ('9 e / 22'): emendada",statement_sub=[[r"9 e\n\n22\.","9 e 22."]])
raw("P13703-Q029","fórmula C₆H₁₂ saiu como 'C6H <sup>,</sup>': corrigida conforme a página 12",statement_sub=[[r"C6H <sup>,</sup>","C<sub>6</sub>H<sub>12</sub>"]])
full(L,"P13703-Q030","Dentre as teorias ácido-base, a teoria de Lewis é a mais abrangente. Nesse sentido, todo ácido de Arrhenius ou de Bronsted-Lowry é também um ácido de Lewis. Considere as moléculas abaixo que podem atuar como ácidos.\n\n{{img:1}}\n\nAssinale a alternativa cujo diagrama categoriza as moléculas dadas dentro das três teorias.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[2,3,4,5,6],extra=[FG+"P13703_Q030_%s.png"%x for x in "ABCDE"],
     motivo="os diagramas das alternativas vinham cortados na borda esquerda: cada um recortado inteiro da página 13 (sem a letra) e posto na sua alternativa")
raw("P13703-Q034","unidade do coeficiente de dilatação saiu desmontada ('−5 −1 ... α = 1,1 × 10 K'): refeita como na página 14",
    statement_sub=[[r"\(Dado: coeficiente\s+−5 −1 de dilatação linear do aço: α = 1,1 × 10 K \)","(Dado: coeficiente de dilatação linear do aço: α = 1,1 × 10<sup>−5</sup> K<sup>−1</sup>)"]])
raw("P13703-Q036","'1 litro = 10⁻³ m³' tinha ficado quebrado em duas linhas: refeito como na página 14",
    statement_sub=[[r"1\s+-3 3 litro = 10 m \.","1 litro = 10<sup>-3</sup> m<sup>3</sup>."]])
raw("P13703-Q037","expoentes das alternativas B, C e D (10², 10⁰, 10¹) tinham saído como '102', '100', '101': corrigidos como na página 14",
    alt_sub={"B":[r"10 ?2\b","10<sup>2</sup>"],"C":[r"10 ?0\b","10<sup>0</sup>"],"D":[r"10 ?1\b","10<sup>1</sup>"]})
# ---- P13705 (Grupo 1 2026.1 dia 2)
raw("P13705-Q026","'2n' (número diploide) saiu com espaço ('2 n') nas alternativas: corrigido",
    alternativas={"A":"2n = 46, 2n = 47 e 2n = 45.","B":"2n = 45, 2n = 48 e 2n = 45.","C":"2n = 92, 2n = 93 e 2n = 91.","D":"2n = 4, 2n = 3 e 2n = 1","E":"2n = 92, 2n = 47 e 2n = 45."})

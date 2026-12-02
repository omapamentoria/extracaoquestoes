# Gera ferramentas_nuvem/fabrica/correcoes/claretiano.json (correções do mutirão: figuras conferidas, fórmulas transcritas do recorte da página).
import json
ALL=r"(?s)\A.*\Z"
C={"_soft_hifen":True,"_junta_linhas_global":True}
def fr(a,b): return "\\(\\frac{%s}{%s}\\)"%(a,b)
def add(o,motivo,**k): C[o]=dict(motivo=motivo,**k)
def alts(*ts): return dict(zip("ABCDE",ts))
FIG="figura conferida no recorte da página: o texto curto solto é a fonte da figura (legenda), mantida no enunciado; nada alterado"
add("P6042-Q001",FIG)
add("P6048-Q024",FIG); add("P6048-Q028",FIG); add("P6048-Q031",FIG)
add("P6053-Q020",FIG+" ('fora de escala' é nota da figura)"); add("P6053-Q028",FIG); add("P6053-Q040",FIG)
add("P6053-Q001","hífen incerto era do conto 'Um apólogo' (texto-base das questões 2–9): en-rolada → enrolada, pa-pel → papel (quebras de linha); texto-base corrigido no 01_textos_base.py")
sq=lambda n:"\\(\\sqrt{%s}\\) m."%n
add("P6042-Q017","alternativas desenhadas (raízes) transcritas do recorte da página; resolução confere com o gabarito oficial",
    alternativas=alts(sq("6{,}5"),sq("8{,}2"),sq("5{,}6"),sq("16{,}8"),sq("22{,}4")),remove_imagens=[2,3,4,5,6])
add("P6045-Q013","alternativas desenhadas (frações) transcritas do recorte da página",
    alternativas=alts(fr(225,7),"28",fr(180,7),"22",fr(450,7)),remove_imagens=[2,3,4,5,6])
OV=lambda s:"\\(\\overline{%s}\\)"%s
add("P6045-Q014","enunciado incompleto (traços sobre HQ, PQ e PR desenhados): frase completa transcrita do recorte da página; alternativas transcritas",
    statement_sub=[[ALL,"Uma formiga de tamanho desprezível desloca-se sobre o chão retilíneo e perpendicular a um prédio, do ponto P até o ponto Q. A altura "+OV("HQ")+" do prédio é de 50 m. Em seu caminho retilíneo sobre "+OV("PQ")+", a formiga percorre, com velocidade constante, a distância "+OV("PR")+" em 5 horas.\n\n{{img:1}}\n\nDe acordo com os dados indicados na figura e sabendo que velocidade é a razão entre distância e tempo, a velocidade da formiga no trecho "+OV("PR")+", em metros por hora, foi de"]],
    alternativas=alts(*["%d\\(\\left(\\sqrt{3}-1\\right)\\)"%n for n in (10,15,18,30,50)]),remove_imagens=[2,3,4,5,6,7])
add("P6048-Q013","fração do enunciado (3/5) e alternativas desenhadas transcritas do recorte da página",
    statement_sub=[["vencer Marcos é\\n\\nde \\.","vencer Marcos é "+fr(3,5)+"."]],
    alternativas=alts(fr(1,5),fr(1,25),fr(3,80),fr(1,75),fr(1,16)),remove_imagens=[1,2,3,4,5])
add("P6048-Q015","alternativas desenhadas transcritas do recorte da página (a B–E estavam vazias)",
    alternativas=alts(fr(1,2),"1","2","4","3"),remove_imagens=[2])
add("P6048-Q016","alternativas desenhadas transcritas do recorte da página",
    alternativas=alts("\\(234\\pi\\) m<sup>3</sup>","\\(78\\pi\\) m<sup>3</sup>","\\(\\frac{250\\pi}{3}\\) m<sup>3</sup>","\\(\\frac{500\\pi}{3}\\) m<sup>3</sup>","\\(250\\pi\\) m<sup>3</sup>"),remove_imagens=[2,3,4,5,6])
add("P6048-Q038","alternativas desenhadas (relações com L e α) transcritas do recorte da página",
    alternativas=alts("\\(\\dfrac{L_x}{\\alpha_x} = 2\\,\\dfrac{L_y}{\\alpha_y}\\)","\\(L_x \\cdot \\alpha_x = 2\\,L_y \\cdot \\alpha_y\\)","\\(2\\,L_x \\cdot \\alpha_x = L_y \\cdot \\alpha_y\\)","\\(\\dfrac{\\alpha_x}{L_x} = 2\\,\\dfrac{\\alpha_y}{L_y}\\)","\\(4\\,L_x \\cdot \\alpha_x = L_y \\cdot \\alpha_y\\)"),remove_imagens=[2,3,4,5,6])
add("P6053-Q014","traço sobre AB (imagem solta no começo) levado para o lugar, no texto; 'fora de escala' é nota da figura",
    statement_sub=[[r"\A\{\{img:1\}\}\n\n",""],["o lado\\n\\nno ponto E","o lado "+OV("AB")+" no ponto E"]],remove_imagens=[1])
add("P6053-Q017","alternativas desenhadas (frações) transcritas do recorte da página",
    alternativas=alts(fr(1,6),fr(1,2),fr(1,5),fr(1,4),fr(1,3)),remove_imagens=[1,2,3,4,5])
add("P6053-Q018","traço sobre AC (imagem solta no começo) levado para o lugar, no texto",
    statement_sub=[[r"\A\{\{img:1\}\}\n\n",""],["do segmento pode ser","do segmento "+OV("AC")+" pode ser"]],remove_imagens=[1])
add("P6053-Q036","fração 2π/3 rad do enunciado e alternativas desenhadas transcritas do recorte da página",
    statement_sub=[[ALL,"A porta giratória de um banco permite a entrada de, no máximo, 18 clientes por minuto e, para cada cliente que entra no banco, essa porta gira 120° ("+fr("2\\pi",3)+" rad). Supondo que essa porta esteja operando na capacidade máxima e girando continuamente, sua velocidade angular média será"]],
    alternativas=alts(fr("\\pi",5)+" rad/s",fr("2\\pi",5)+" rad/s","5π rad/s","12π rad/s",fr("\\pi",2)+" rad/s"),remove_imagens=[1,2,3,4,5,6])
add("P6042-Q019","a primeira linha do enunciado saiu como imagem (faixa do cabeçalho recortada junto) e o texto ficou cortado; frase completa transcrita do recorte da página, imagem da faixa removida; figura mantida",
    statement_sub=[[ALL,"A figura indica o paralelogramo ABCD, de lados "+OV("AB")+" e "+OV("DC")+" paralelos ao eixo x de um sistema cartesiano de eixos ortogonais.\n\n{{img:2}}\n\nA equação geral da reta que passa pelos vértices A e C desse paralelogramo é"]],remove_imagens=[1])
for o in ("P6045-Q007","P6045-Q008"):
    add(o,"itálico partido no título do romance (texto-base 7–8): *Memórias de um sargento de* *milícias* → um só itálico",texto_sub=[[r"\*Memórias de um sargento de\*\s*\*mil[^*]{1,3}cias\*","*Memórias de um sargento de milícias*"]])
json.dump(C,open("/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/claretiano.json","w"),ensure_ascii=False,indent=1)
print(len(C)-2,"correções")

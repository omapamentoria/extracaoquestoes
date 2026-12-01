# UFJF 2024 PISM 1 dia 1 = P8775: Q4 alt. E, Q12 (reta real, intervalos), Q16 (fórmulas iônicas), Q5/Q10/Q20 (figuras descartadas eram de outras questões / aviso das discursivas).
import re,sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8775")
por[4]["alternativas"][4]["texto"]="saudar os dias sem o militante, podendo substituir o termo “ab” por “ave”."; motivo("P8775",4,"alternativa E lida no recorte (UFJF/05)")
q=por[12]; q["enunciado"]="- Considere os números \\(m, n\\) e \\(p\\) representados, respectivamente, pelos pontos \\(M, N\\) e \\(P\\) na reta real abaixo:\n\n{{img:1}}\n\nO número \\(m \\cdot n - p\\) pertence ao intervalo"
for a,t in zip(q["alternativas"],["\\(]-\\infty,-1[\\)","\\(]-1,0[\\)","\\(]0,1[\\)","\\(]1,2[\\)","\\(]2,+\\infty[\\)"]): a["texto"]=t
motivo("P8775",12,"enunciado e intervalos lidos no recorte; reta real mantida como figura (UFJF/05)")
q=por[16]; A=q["alternativas"]
A[0]["texto"]="O amônio é um cátion de fórmula NH<sub>4</sub><sup>+</sup>, formado por quatro átomos de hidrogênio e um átomo de nitrogênio e possuindo carga elétrica positiva igual a +1."
A[1]["texto"]="O bicarbonato é um ânion de fórmula HCO<sub>3</sub><sup>-</sup>, formado por três elementos químicos diferentes e possuindo carga elétrica igual a -1."
A[4]["texto"]="O sulfato é um ânion de fórmula SO<sub>4</sub><sup>2-</sup>, constituído de 4 átomos de sódio e possuindo carga elétrica igual a -2."
motivo("P8775",16,"fórmulas NH4+, HCO3-, SO4 2- lidas no recorte (UFJF/05)")
motivo("P8775",5,"figura 'descartada' é a da Q6 (já nela); Q5 não tem figura (UFJF/05)")
por[10]["apos_alternativas"]=""; motivo("P8775",10,"gráfico da Q10 conferido; cabeçalho 'Questões de 11 a 15' apagado (UFJF/05)")
q=por[20]; q["apos_alternativas"]=""; q["alternativas"][4]["texto"]=re.sub(r"\s*\n?\*\*QUESTÕES DISCURS.*","",q["alternativas"][4]["texto"],flags=re.S).strip()
print(q["alternativas"][4]["texto"]); motivo("P8775",20,"tubos de ensaio conferidos; sobra das questões discursivas apagada da alt. E (UFJF/05)")
salva(qf,qs)

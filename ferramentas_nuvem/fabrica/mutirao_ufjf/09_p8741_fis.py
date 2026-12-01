# UFJF P8741 Q11 (t e o gráfico ao lado), Q13 (θ, cos45°); Q10/Q20 conferidas.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8741")
q=por[11]; q["enunciado"]=q["enunciado"].replace("(cid:1)","\\(t\\)"); motivo("P8741",11,"símbolo t e gráfico conferidos no recorte (UFJF/09)")
q=por[13]; q["enunciado"]=q["enunciado"].replace("(cid:19)","\\(\\theta\\)").replace("C(cid:24)S45<sup>o</sup> = √2⁄2","\\(\\cos 45^{\\circ} = \\sqrt{2}/2\\)").replace("g = 10 m⁄s<sup>2</sup>","\\(g = 10\\,\\mathrm{m/s^{2}}\\)"); print(q["enunciado"][100:400]); motivo("P8741",13,"θ e cos45° lidos no recorte (UFJF/09)")
por[20]["apos_alternativas"]=""; motivo("P8741",20,"questão conferida; aviso das discursivas apagado (UFJF/09)")
motivo("P8741",10,"figura (esquema de planta) é a da própria questão; a 'figura descartada' era o logo/rodapé (UFJF/09)")
salva(qf,qs)

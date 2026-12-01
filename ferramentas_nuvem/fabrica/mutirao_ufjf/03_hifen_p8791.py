# UFJF: hifens conferidos (palavras compostas reais) + P8791 (2024 PISM 3 dia 2): Q4 (formula da contracao lida no recorte), Q5 (so a tabela periodica, ja texto-base).
import re,sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
for pid,n,t in (("P8739",7,"infra-estrutura, pré-pandemia"),("P8741",18,"agrário-exportadora, mão-de-obra, norte-americano"),("P8747",8,"anti-iluministas"),("P8783",9,"só pronomes oclíticos"),("P8791",16,"biológico-genético, nacional-socialismo")):
    motivo(pid,n,"hífens conferidos: "+t+" são palavras compostas reais (UFJF/03)")
qf,qs,por=prova("P8791"); q=por[4]
q["enunciado"]=re.sub(r"Contrações relativísticas ocorrem por[\s\S]*?\n\nQual é","Contrações relativísticas ocorrem por um fator de \\\\(\\\\sqrt{1-v^{2}/c^{2}}\\\\).\n\nQual é",q["enunciado"])
q["enunciado"]=re.sub(r"aparente da\s*\n+\\\(.*?\)\s*\n\.\s*\n?primeira para o observador fixo\.","aparente da primeira para o observador fixo.",q["enunciado"],flags=re.S)
print(q["enunciado"][-420:]); salva(qf,qs)
motivo("P8791",4,"fórmula \\sqrt{1-v^2/c^2} lida no recorte da pág. 4; enunciado reconstituído (UFJF/03)")
motivo("P8791",5,"figura descartada era a Tabela Periódica de Química (Q6–10), agora texto-base das Q6–10 (UFJF/02); Q5 não tem figura")

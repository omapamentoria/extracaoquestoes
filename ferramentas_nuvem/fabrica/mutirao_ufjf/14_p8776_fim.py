import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8776")
motivo("P8776",8,"quadro das organelas conferido célula a célula com o recorte (UFJF/14)")
motivo("P8776",10,"questão e figura conferidas no recorte (UFJF/14)")
q=por[15]; q["enunciado"]=q["enunciado"].replace("(cid:19)(cid:20)","\\(\\vec{F}\\)")
for a in q["alternativas"]: a["texto"]=re.sub(r"\s*\{\{img:2\}\}","",a["texto"]).strip()
q["imagens"]=[i for i in q["imagens"] if i["id"]==1]; motivo("P8776",15,"vetor F e figura das polias lidos no recorte; a 'imagem 2' era o letreiro HISTÓRIA da página, retirada (UFJF/14)")
q=por[20]
for a in q["alternativas"]: a["texto"]=re.sub(r"\s*\{\{img:\d\}\}","",a["texto"]).strip()
q["enunciado"]=re.sub(r"\{\{img:\d\}\}\n*","",q["enunciado"]); q["imagens"]=[]; motivo("P8776",20,"texto de Delumeau conferido; imagem solta era o letreiro das questões discursivas, retirada (UFJF/14)")
salva(qf,qs)

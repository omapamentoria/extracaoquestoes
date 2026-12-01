import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8760"); q=por[9]; q["enunciado"]=q["enunciado"].replace("porta- hepático","porta-hepático"); motivo("P8760",9,"quadro conferido célula a célula com o recorte; 'porta-hepático' corrigido (UFJF/11)")
q=por[20]; q["fontes"]=q["fontes"][:1]; q["enunciado"]=q["enunciado"].replace("{{fonte:2}}\n\n",""); q["apos_alternativas"]=""; motivo("P8760",20,"fonte do texto das discursivas (Gonçalves Dias) tirada; questão conferida no recorte (UFJF/11)")
salva(qf,qs)

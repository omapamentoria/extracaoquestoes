# UFJF: fontes de textos das discursivas que o extrator colou na Q20 (P8741 fonte 3, P8743 fonte 2, P8776 fonte 2).
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
for pid,k in (("P8741",3),("P8743",2),("P8776",2)):
    qf,qs,por=prova(pid); q=por[20]
    if len(q["fontes"])>=k:
        q["fontes"]=q["fontes"][:k-1]; q["enunciado"]=q["enunciado"].replace("{{fonte:%d}}\n\n"%k,""); salva(qf,qs); print(pid,"ok")

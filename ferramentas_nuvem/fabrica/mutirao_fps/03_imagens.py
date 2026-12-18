#!/usr/bin/env python3
# Recortes de imagens extraidas (sobra de pagina junto da figura). Idempotente: parte do original em img/_orig_<nome>.
import os,shutil
from PIL import Image
R="/home/user/extracaoquestoes/_banco/questoes/FPS/"
def corta(ano,pid,nome,box,motivo=""):
    """box = (esq, topo, dir, base) em pixels do ORIGINAL; None = ate a borda"""
    d=f"{R}{ano}/{pid}/img/"; o=d+"_orig_"+nome
    if not os.path.exists(o): shutil.copy(d+nome,o)
    im=Image.open(o); w,h=im.size; b=[box[0] or 0,box[1] or 0,box[2] or w,box[3] or h]
    im.crop(tuple(b)).save(d+nome); print("recortada",pid,nome,(w,h),"->",tuple(b),motivo)
corta("2018","P13623","Q028_img1.png",(0,0,None,600),"tira a linha 'Cálculos' da página")
corta("2018","P13619","Q033_img1.png",(0,0,None,600),"tira a linha 'Cálculos' da página")

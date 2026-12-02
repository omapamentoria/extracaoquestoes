# UNITINS: o extrator pega como imagem as faixas "QUESTAO n" (86x32 pt), as barras azuis de disciplina (HISTORIA, MATEMATICA...) e fiapos de 7-10 pt de altura; nada disso faz parte de questao.
from PIL import Image
import numpy as np
def azul(path):
    a=np.array(Image.open(path).convert("RGB")).astype(int)
    return ((abs(a[:,:,0]-178)<18)&(abs(a[:,:,1]-205)<14)&(abs(a[:,:,2]-210)<14)).mean()
def banner(b,path=None):
    w=b[2]-b[0]; h=b[3]-b[1]
    if h<=10 or (abs(w-86)<=6 and abs(h-32)<=3) or (abs(w-90)<=5 and abs(h-29)<=3): return True
    return bool(path) and w>=150 and h<=95 and azul(path)>0.25

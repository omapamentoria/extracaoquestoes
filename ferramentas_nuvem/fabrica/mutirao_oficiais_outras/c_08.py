from cu import *
o='P0797-Q010'
f=crop(o,5,(100,628,250,690),'fig')
bx=[(100,762,222,905),(395,762,530,880),(100,965,245,1088),(398,952,525,1078),(722,980,870,1042)]
gs=[crop(o,5,b,'alt%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'Seja \\(\\alpha\\) o plano que contém a figura plana a seguir.\n\n{{imgx:1}}\n\nApós deslizar a figura pelo plano \\(\\alpha\\), isto é, realizar translação ou rotação da figura no plano \\(\\alpha\\), pode-se obter',
 ['{{imgx:%d}}'%i for i in range(2,7)],remove=[1,2,3,4,5,6],extra=[f]+gs,motivo='figura (logo Fatec) e as 5 alternativas desenhadas (logo girado/espelhado) recortadas uma a uma da página 5 na ordem A–E; as 6 imagens do extrator estavam fora de ordem e saíram; gabarito C bate com o logo apenas girado (sem espelhar)')

from PIL import Image
for n,(wx,wy) in {'alt1':(118,40),'alt3':(118,62)}.items():
    p=f'{IMG}/{o}_{n}.png'; im=Image.open(p).convert('RGB'); k=200/130
    for x in range(0,int((wx-100)*k)):
        for y in range(0,int(wy*k)): im.putpixel((x,y),(255,255,255))
    im.save(p)

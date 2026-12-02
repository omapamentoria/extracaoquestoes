#!/usr/bin/env python3
# Lê o destaque amarelo dos PDFs "com gabarito" 2023/2024 (gab_pucrj.py) e grava gabaritos/<PID da prova>.json.
# Prova (sem marca) -> PDF com gabarito do mesmo grupo (o catálogo liga errado alguns: conferido pelo nome do arquivo).
import sys,os,json
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica"]
from catalogo import CAT
import gab_pucrj
AQUI=os.path.dirname(os.path.abspath(__file__))
# prova: (PDF com marca, nº de questões esperado)
MAPA={"P6777":("P6776",45),"P6778":("P6779",35),"P6781":("P6780",45),"P6783":("P6782",45),"P6785":("P6784",50),
      "P6789":("P6789",45),"P6791":("P6790",45),"P6793":("P6792",45),"P6795":("P6794",50)}
for pid,(g,n) in MAPA.items():
    ok,duv=gab_pucrj.final(R+"/"+CAT[g]["caminho"],range(1,n+1))
    if pid=="P6795": ok[6]="anulada"; duv.pop(6,None)   # carimbo QUESTÃO ANULADA no PDF com gabarito
    json.dump({"pid":pid,"fonte":g,"gab":{str(k):v for k,v in sorted(ok.items())},"duvidosas":{str(k):v for k,v in duv.items()},"origem":"alternativa destacada em amarelo no PDF 'com gabarito' do próprio vestibular"},open(AQUI+f"/gabaritos/{pid}.json","w"),ensure_ascii=False,indent=1)
    print(pid,"<-",g,"lidas",len(ok),"/",n,"duvidosas",{k:v for k,v in duv.items()})

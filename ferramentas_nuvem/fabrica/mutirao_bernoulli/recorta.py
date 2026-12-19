#!/usr/bin/env python3
# recorta.py <PID> <origem Pxxxx-Qnnn> <x0> <y0> <x1> <y1> <saida.png>: recorta do PDF, em pixels do PNG do pendente (110 dpi), uma regiao da questao (1 pagina)
import sys,json,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
pid,o,x0,y0,x1,y1,out=sys.argv[1:8]; x0,y0,x1,y1=map(float,(x0,y0,x1,y1))
q=[x for x in json.load(open(f"{R}/_banco/questoes/{CAT[pid]['vestibular']}/{CAT[pid]['ano']}/{pid}/questoes.json")) if x["id"]==o][0]
pg,cx=sorted(q["caixas"].items(),key=lambda kv:int(kv[0]))[0]
bx=max(0,min(b[0] for b in cx)-6); by=max(0,min(b[1] for b in cx)-6); s=110/72
X0=bx+x0/s; Y0=by+y0/s; X1=bx+x1/s; Y1=by+y1/s; D=150/72
subprocess.run(["pdftoppm","-r","150","-f",pg,"-l",pg,"-x",str(int(X0*D)),"-y",str(int(Y0*D)),"-W",str(int((X1-X0)*D)),"-H",str(int((Y1-Y0)*D)),"-png","-singlefile",R+"/"+CAT[pid]["caminho"],out[:-4]])

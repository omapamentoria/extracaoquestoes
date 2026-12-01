# Uso: crop_questao.py <prova.pdf> <questoes.json> <n> <saida.png>   recorta a área da questão (caixas do extrator) da página, 110 dpi
import json,sys,subprocess
from PIL import Image
pdf,qj,n,out=sys.argv[1:5]; n=int(n)
q=[q for q in json.load(open(qj)) if q['numero']==n][0]; pg=q['paginas'][0]; bs=q['caixas'][str(pg)]
x0=min(b[0] for b in bs)-6; x1=max(b[2] for b in bs)+6; y0=min(b[1] for b in bs)-30; y1=max(b[3] for b in bs)+8
s=110/72
subprocess.run(['pdftoppm','-f',str(pg),'-l',str(pg),'-r','110','-x',str(int(max(0,x0)*s)),'-y',str(int(max(0,y0)*s)),'-W',str(int((x1-x0)*s)),'-H',str(int((y1-y0)*s)),'-png','-singlefile',pdf,out[:-4]],check=True)

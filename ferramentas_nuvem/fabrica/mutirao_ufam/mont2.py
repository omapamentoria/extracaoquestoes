import sys,glob,json,subprocess,os
from PIL import Image
R="/home/user/extracaoquestoes"; D="/tmp/claude-0/ufam"
def crop(spec,dpi=110):
    pid,n=spec.split(":"); f=glob.glob(f"{R}/_banco/questoes/UFAM/*/{pid}/questoes.json")[0]
    q=[x for x in json.load(open(f)) if x["numero"]==int(n) and not x.get("idioma")][0]; ims=[]
    for p,bs in q["caixas"].items():
        x0=min(b[0] for b in bs)-6; y0=min(b[1] for b in bs)-6; x1=max(b[2] for b in bs)+6; y1=max(b[3] for b in bs)+6; k=dpi/72
        out=f"{D}/c_{pid}_{n}_{p}"
        subprocess.run(["pdftoppm","-r",str(dpi),"-f",p,"-l",p,"-x",str(int(x0*k)),"-y",str(int(y0*k)),"-W",str(int((x1-x0)*k)),"-H",str(int((y1-y0)*k)),"-png","-singlefile",D+"/"+pid+".pdf",out])
        ims.append(Image.open(out+".png"))
    return ims
ims=[i for s in sys.argv[2:] for i in crop(s)]
W=max(i.width for i in ims); H=sum(i.height+8 for i in ims); M=Image.new("RGB",(W,H),"white"); y=0
for i in ims: M.paste(i,(0,y)); y+=i.height+8
M.save(sys.argv[1]); print(M.size)

import sys,glob,os
from PIL import Image
R="/home/user/extracaoquestoes/_banco/questoes/UFAM"
def crop(spec):
    pid,n=spec.split(":"); d=glob.glob(f"{R}/*/{pid}/revisao/Q{int(n):03d}_p*.jpg")
    return [Image.open(f) for f in sorted(d)]
def main(specs,out,larg=int(os.environ.get("W","900"))):
    ims=[]
    for s in specs:
        for im in crop(s):
            k=larg/im.width; ims.append(im.resize((larg,int(im.height*k))))
    H=sum(i.height for i in ims)+10*len(ims); M=Image.new("RGB",(larg,H),"white"); y=0
    for i in ims: M.paste(i,(0,y)); y+=i.height+10
    M.save(out); print(out,M.size)
main(sys.argv[2:],sys.argv[1])

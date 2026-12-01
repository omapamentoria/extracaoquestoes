# Famema 2016-2020: gabarito escaneado (1 pagina, tabela 4x10 "n – L"). Duas leituras independentes por OCR (tesseract):
#   le   : a tabela inteira (psm 6, ampliada 3x), numeros e letras por regex
#   le_b : celula por celula (grade achada pelas linhas da tabela, psm 7)
# Quem usa confere as duas entre si e com a imagem (a sessao le a imagem uma vez).
import re,subprocess,tempfile,os,cv2,numpy as np
def _img(pdf):
    d=tempfile.mkdtemp(); subprocess.run(["pdftoppm","-r","200","-gray","-f","1","-l","1","-png",pdf,d+"/p"],check=True)
    return cv2.imread([d+"/"+f for f in os.listdir(d)][0],0)
def _tess(im,psm,wl=None):
    f=tempfile.mktemp(suffix=".png"); cv2.imwrite(f,im)
    cfg=["--psm",str(psm)]+(["-c","tessedit_char_whitelist="+wl] if wl else [])
    return subprocess.run(["tesseract",f,"-","-l","por"]+cfg,capture_output=True,text=True).stdout
def _tabela(im):
    b=(im<140).astype(np.uint8)
    hk=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,120),np.uint8)); vk=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((60,1),np.uint8))
    ys=np.where(hk.sum(axis=1)>0)[0]; xs=np.where(vk.sum(axis=0)>0)[0]
    def grupos(v):
        g=[]; 
        for a in v:
            if g and a-g[-1][-1]<=4: g[-1].append(a)
            else: g.append([a])
        return [int(np.mean(x)) for x in g]
    return grupos(ys),grupos(xs)
BOX={2016:(80,495,668,592)}    # (x0,y0,x1,y1) da tabela na pagina a 90 dpi; padrao dos outros anos abaixo
def _crop(pdf,k=3):
    ano=int(re.search(r"(20\d\d)",os.path.basename(pdf)).group(1)); x0,y0,x1,y1=BOX.get(ano,(80,384,668,500))
    d=tempfile.mkdtemp(); subprocess.run(["pdftoppm","-r",str(90*k),"-gray","-f","1","-l","1","-png",pdf,d+"/p"],check=True)
    im=cv2.imread([d+"/"+f for f in os.listdir(d)][0],0); return cv2.copyMakeBorder(im[y0*k:y1*k,x0*k:x1*k],30,30,30,30,cv2.BORDER_CONSTANT,value=255)
def _ler(t,psm):
    g={}
    for n,l in re.findall(r"(\d{1,2})\s*[-–—_.:]\s*([A-EN])\b",_tess(t,psm)): g.setdefault((int(n),None),"anulada" if l=="N" else l)
    return g
def le(pdf,cor=None): return _ler(_crop(pdf,3),6)
def le_b(pdf,cor=None):
    # segunda leitura: outra resolucao e outro modo do tesseract (psm 4), com a tabela binarizada
    t=_crop(pdf,4); t=cv2.threshold(t,150,255,cv2.THRESH_BINARY)[1]; return _ler(t,4)

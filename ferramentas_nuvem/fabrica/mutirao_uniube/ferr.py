#!/usr/bin/env python3
# Ajudantes do mutirão UNIUBE (só a parte objetiva de cada prova: PUNI21..25 = recortes das páginas 7-17 dos PDFs originais).
#   ferr.py pagina PUNIxx <n> [dpi=85]                  -> grava /tmp/uni/pag_<PUNIxx>_<n>.png (n = página do PDF recortado; abra com Read)
#   ferr.py corta PUNIxx <n> x0 y0 x1 y1 <nome>         -> recorta a figura (coordenadas em PONTOS do PDF = pixel*72/dpi) e grava
#                                                          _banco/questoes/Uniube/<ano>/PUNIxx/img/<nome>.png; imprime o caminho p/ "imagens_extra"
import sys,os,subprocess
R="/home/user/extracaoquestoes"
F={"PUNI21":("2021","2021/uniube_2021_1"),"PUNI22":("2021","2021/uniube_2021_2"),"PUNI23":("2022","2022/uniube_2022_1"),"PUNI24":("2022","2022/uniube_2022_2"),"PUNI25":("2025","2025/2025.1/UNIUBE 2025-1 aplicada em 05-10-24")}
a=sys.argv[1:]; pid=a[1]; y,f=F[pid]; pdf=f"{R}/DRIVE NOVO/Privadas/Uniube/{f}_objetiva.pdf"; os.makedirs("/tmp/uni",exist_ok=True)
if a[0]=="pagina":
    dpi=a[3] if len(a)>3 else "85"; out=f"/tmp/uni/pag_{pid}_{a[2]}"
    subprocess.run(["pdftoppm","-r",dpi,"-f",a[2],"-l",a[2],"-png","-singlefile",pdf,out],check=True); print(out+".png")
else:
    n,x0,y0,x1,y1,nome=a[2:8]; k=200/72; D=f"{R}/_banco/questoes/Uniube/{y}/{pid}/img"; os.makedirs(D,exist_ok=True); out=f"{D}/{nome}"
    subprocess.run(["pdftoppm","-r","200","-f",n,"-l",n,"-x",str(int(float(x0)*k)),"-y",str(int(float(y0)*k)),"-W",str(int((float(x1)-float(x0))*k)),"-H",str(int((float(y1)-float(y0))*k)),"-png","-singlefile",pdf,out],check=True)
    print(os.path.relpath(out+".png",R))

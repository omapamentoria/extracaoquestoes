# recorta uma região da página (pontos PDF) em PNG 200 dpi: recorta.py PID pagina x0 y0 x1 y1 nome
import sys,subprocess;sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_sao_camilo'); import sc
def recorta(pid,pg,x0,y0,x1,y1,nome,dpi=200):
    k=dpi/72; out=f'{sc.R}/ferramentas_nuvem/fabrica/correcoes/sao_camilo_img/{nome}'
    subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(pg),'-l',str(pg),'-x',str(int(x0*k)),'-y',str(int(y0*k)),'-W',str(int((x1-x0)*k)),'-H',str(int((y1-y0)*k)),'-png','-singlefile',sc.R+'/'+sc.CAT[pid]['caminho'],out[:-4]],check=True); return out
if __name__=='__main__':
    a=sys.argv; print(recorta(a[1],int(a[2]),*[float(x) for x in a[3:7]],a[7]))

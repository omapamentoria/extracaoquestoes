#!/usr/bin/env python3
# UNITINS: as questoes 46-50 existem em INGLES e ESPANHOL (mesmos numeros). O extrator guarda so a 1a (inglesa). Aqui: cria a fatia
# "<PID>S" = PDF sem as paginas inglesas (ING), extraida a parte; 02_junta_idiomas.py junta as espanholas. Depois de rodar este script:
#   python3 _banco/codigo/06_extrair.py U<n>S   (para cada fatia)
import sys,os,re,json,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
ING={"P9659":[27,28,29],"P9661":[27,28,29],"P9663":[24,25],"P9665":[23,24,25],"P9667":[23,24,25],"P9657":[16]}
LAST={"P9659":32,"P9661":32,"P9663":27,"P9665":27,"P9667":28}   # ultima pagina de questao (depois vem a Redacao, que nao entra)
CROP={"P9667":(26,"Espanhol"),"P9657":(17,"ESPANHOLA")}   # pagina compartilhada: a fatia fica so com a parte de baixo, a partir do rotulo do idioma
if __name__=="__main__":
    novos=[]
    for pid,pgs in ING.items():
        c=CAT[pid]; pdf=R+"/"+c["caminho"]
        if os.path.exists(f"{R}/_norm/{pid}.pdf"): pdf=f"{R}/_norm/{pid}.pdf"   # sem a capa (2019/2020: a lista de instrucoes numerada virava questao)
        n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1))
        keep=[i for i in range(1,min(n,LAST.get(pid,n))+1) if i not in pgs]; sid=pid+"S"; out=f"{R}/_fabrica_tmp/unitins/{sid}.pdf"
        import pypdf; r=pypdf.PdfReader(pdf); w=pypdf.PdfWriter(); [w.add_page(r.pages[i-1]) for i in keep]; 
        if pid in CROP:
            import pdfplumber
            pn,rot=CROP[pid]; pl=pdfplumber.open(pdf).pages[pn-1]; y=[x for x in pl.extract_words() if x["text"]==rot][0]["top"]-2; H=float(pl.height)
            idx=keep.index(pn); pg=w.pages[idx]; pg.mediabox.upper_right=(pg.mediabox.upper_right[0],H-y); pg.cropbox=pg.mediabox
        w.write(out)
        novos.append({**c,"id":sid,"caminho":os.path.relpath(out,R),"papel":"prova","paginas":None,"gabarito_ids":""})
    f=R+"/_banco/catalogo_drive2/9unitins_slices.json"
    d={x["id"]:x for x in (json.load(open(f)) if os.path.exists(f) else [])}
    for x in novos: d[x["id"]]=x
    json.dump(list(d.values()),open(f,"w"),ensure_ascii=False,indent=1); print("ok",list(d))

#!/usr/bin/env python3
# FCM-MG: corrige o catálogo automático (ano/edição/ligações), corta os gabaritos de duas páginas (Enfermagem + Medicina)
# em um PDF por curso e grava _banco/catalogo_drive2/2030_fcm_mg_ajustes.json. Rode uma vez (idempotente).
import json,os,subprocess,copy
R="/home/user/extracaoquestoes"; D=json.load(open(R+"/_banco/catalogo_drive2/drive2_fcm_mg.json")); C={x["id"]:x for x in D}
BASE="DRIVE NOVO/Privadas/FCM-MG/"
def baixa(pid):
    c=C[pid]; f=R+"/"+c["caminho"]
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f),exist_ok=True)
        subprocess.run(["curl","-sL","--retry","3",f"https://drive.usercontent.google.com/download?id={c['drive_id']}&export=download&confirm=t","-o",f],check=True)
    return f
out={}
def prova(pid,ano,edicao,gab,curso,dup=None):
    x=copy.deepcopy(C[pid]); x.update(ano=str(ano),edicao=edicao,gabarito_ids=gab,curso=curso,duplicata_de="",status="a extrair"); out[pid]=x
def gabnovo(pid,orig,pagina,ano,nome):
    f=baixa(orig); dest=BASE+f"{ano}/{nome}"; os.makedirs(os.path.dirname(R+"/"+dest),exist_ok=True)
    subprocess.run(["qpdf",f,"--pages",".",str(pagina),"--","--empty",R+"/"+dest] if False else ["pdfseparate","-f",str(pagina),"-l",str(pagina),f,R+"/"+dest],check=True)
    x=copy.deepcopy(C[orig]); x.update(id=pid,ano=str(ano),caminho=dest,arquivo=nome,drive_id="",paginas=1,md5="",duplicata_de="",gabarito_ids="",status="apoio (usado com a prova)")
    out[pid]=x
for p in C: baixa(p)
gabnovo("P9970","P6235",1,2015,"FCMMG_2015_Enfermagem_Gabarito.pdf"); gabnovo("P9971","P6235",2,2015,"FCMMG_2015_Medicina_Gabarito.pdf")
gabnovo("P9972","P6238",1,2016,"FCMMG_2016_Enfermagem_Gabarito.pdf"); gabnovo("P9973","P6238",2,2016,"FCMMG_2016_Medicina_Gabarito.pdf")
prova("P6236",2015,"Enfermagem","P9970","enfermagem"); prova("P6239",2016,"Enfermagem","P9972","enfermagem"); prova("P6245",2017,"Enfermagem","P6244","enfermagem")
prova("P6237",2015,"regular","P9971","medicina"); prova("P6240",2016,"regular","P9973","medicina"); prova("P6247",2017,"regular","P6246","medicina")
prova("P6249",2018,"1º semestre","P6248","medicina"); prova("P6251",2019,"1º semestre","P6250","medicina")
prova("P6257",2021,"1º semestre","P6256","medicina"); prova("P6255",2021,"2º semestre","P6254","medicina")
prova("P6261",2022,"1º semestre","P6260","medicina"); prova("P6259",2022,"2º semestre","P6258","medicina")
prova("P6267",2023,"1º semestre","P6266","medicina"); prova("P6263",2023,"2º semestre","P6262","medicina")
prova("P6265",2023,"Odontologia 1º semestre","P6264","odontologia")
for g in ("P6235","P6238"): x=copy.deepcopy(C[g]); x.update(status="ignorar (cortado em P99xx)"); out[g]=x
json.dump(list(out.values()),open(R+"/_banco/catalogo_drive2/2030_fcm_mg_ajustes.json","w"),ensure_ascii=False,indent=1)
print(len(out),"entradas")

#!/usr/bin/env python3
# UESB: corta os PDFs do Drive e grava o catálogo (_banco/catalogo_drive2/2098_uesb_ajustes.json).
#  - 2020 (dia 1 e 2): a última página é o gabarito definitivo (numérico 01-05) -> prova + gabarito em arquivos separados
#  - 2023: o PDF de 172 págs. junta os cadernos Prova 01-04 dos 2 dias; fica só o "Prova 01" de cada dia (o gabarito oficial traz uma tabela por Prova)
#  - 2022: Prova 01 (capa) dos 2 dias; 2024: caderno oficial com "(Correta: X)" depois de cada questão
import os,json,subprocess,copy,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
RAW={d["id"]:d for d in json.load(open(R+"/_banco/catalogo_drive2/drive2_uesb.json"))}   # P8690 colide com o UERJ (2083): usar o catalogo bruto da UESB
CAT=dict(CAT,**RAW)
B=R+"/DRIVE NOVO/Públicas/UESB"
def corta(src,pags,dst):
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    subprocess.run(["pdfseparate","-f",str(pags[0]),"-l",str(pags[1]),src,"/tmp/_us_%d.pdf"],check=True)
    ps=[f"/tmp/_us_{i}.pdf" for i in range(pags[0],pags[1]+1)]
    subprocess.run(["pdfunite",*ps,dst],check=True) if len(ps)>1 else os.replace(ps[0],dst)
    for p in ps:
        if os.path.exists(p): os.remove(p)
def novo(base,pid,arq,papel,ano,dia,gab="",pags=None,edicao="regular"):
    c=copy.deepcopy(CAT[base]); c.update(id=pid,papel=papel,ano=str(ano),dia=str(dia),edicao=edicao,gabarito_ids=gab,vestibular="UESB",grupo="UESB",status="a extrair" if papel=="prova" else "apoio (usado com a prova)",
        arquivo=os.path.basename(arq),caminho=os.path.relpath(arq,R),paginas=pags,duplicata_de="",texto="ok",paginas_sem_texto=0,triagem_motivos=[],drive_id="")
    return c
def pg(p): return int([l for l in subprocess.run(["pdfinfo",p],capture_output=True,text=True).stdout.split("\n") if l.startswith("Pages")][0].split()[1])
out=[]
f=lambda base: R+"/"+CAT[base]["caminho"]
# 2020
for base,dia,np,gp in (("P8684",1,21,22),("P8685",2,16,17)):
    s=f(base); p=f"{B}/2020/UESB_2020_dia{dia}_prova.pdf"; g=f"{B}/2020/UESB_2020_dia{dia}_gabarito.pdf"
    corta(s,(1,np),p); corta(s,(gp,gp),g)
    gid={"P8684":"P99501","P8685":"P99502"}[base]
    out+= [novo(base,base,p,"prova",2020,dia,gid,np),novo(base,gid,g,"gabarito",2020,dia,"",1)]
# 2022: capa (pag. 1, instrucoes "1. ... 9.") cortada: o extrator lia as instrucoes como questoes 1-8
for base,dia,gid,pid,np in (("P8687",1,"P8686","P99506",24),("P8689",2,"P8688","P99507",17)):
    p=f"{B}/2022/UESB_2022_dia{dia}_prova_sem_capa.pdf"; corta(f(base),(2,np),p)
    out.append(novo(base,pid,p,"prova",2022,dia,gid,np-1))
    g=copy.deepcopy(CAT[gid]); g.update(vestibular="UESB",grupo="UESB",ano="2022",dia=str(dia),edicao="regular",gabarito_ids="",duplicata_de="",status="apoio (usado com a prova)"); out.append(g)
    c=copy.deepcopy(CAT[base]); c.update(status="apoio (cortado em %s)"%pid,papel="apoio",gabarito_ids="",vestibular="UESB"); out.append(c)
# 2023
s=f("P8691")
p1=f"{B}/2023/UESB_2023_dia1_prova01.pdf"; p2=f"{B}/2023/UESB_2023_dia2_prova01.pdf"
corta(s,(2,26),p1); corta(s,(106,121),p2)
out+=[novo("P8691","P99503",p1,"prova",2023,1,"P99505",25),novo("P8691","P99504",p2,"prova",2023,2,"P8692",16)]
for gid,dia,nid in (("P8690",1,"P99505"),("P8692",2,"P8692")):
    g=copy.deepcopy(CAT[gid]); g.update(id=nid,vestibular="UESB",grupo="UESB",ano="2023",dia=str(dia),edicao="regular",gabarito_ids="",duplicata_de="",status="apoio (usado com a prova)"); out.append(g)
# 2024
for base,dia in (("P8693",1),("P8694",2)):
    c=copy.deepcopy(CAT[base]); c.update(vestibular="UESB",grupo="UESB",ano="2024",dia=str(dia),edicao="regular",gabarito_ids=base,duplicata_de="",status="a extrair",paginas_sem_texto=0,texto="ok",triagem_motivos=[]); out.append(c)
# 8691 (172 págs.) sai do fluxo
c=copy.deepcopy(CAT["P8691"]); c.update(status="apoio (cortado em P99503/P99504)",papel="apoio"); out.append(c)
json.dump(out,open(R+"/_banco/catalogo_drive2/2098_uesb_ajustes.json","w"),ensure_ascii=False,indent=1)
for x in out: print(x["id"],x["papel"],x["ano"],x["dia"],x["gabarito_ids"],x["arquivo"][:45])

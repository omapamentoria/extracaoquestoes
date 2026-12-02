# USCS: cabeçalhos/figuras que o extrator deixou de fora em questões "prontas" (P7336-Q1/Q2, P7354-Q1, P7359-Q1..3). Grava em correcoes/uscs_d.json.
import sys,os,json,re,subprocess
R="/home/user/extracaoquestoes"
CF=R+"/ferramentas_nuvem/fabrica/correcoes/uscs_d.json"; IMG=R+"/ferramentas_nuvem/fabrica/mutirao_uscs/img_c/"
c={}
def sub(o,a,b,mot,extra=None):
    e=c.setdefault(o,{}); e.setdefault("statement_sub",[]).append([a,b]); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+mot
    if extra: e["imagens_extra"]=extra
pdf=R+"/DRIVE NOVO/Privadas/USCS/2022/2022.1/CADERNO2_USCS_2022.pdf"
subprocess.run(["pdftoppm","-f","2","-l","2","-r","200","-png",pdf,"/tmp/claude-0/uscs/c7336"],check=True)
from PIL import Image
im=Image.open("/tmp/claude-0/uscs/c7336-02.png"); s=200/80
im.crop((int(55*s),int(85*s),int(330*s),int(278*s))).save(IMG+"P7336_charge_Q01_02.png")
H="Para responder às questões de números **01** e **02**, examine a charge do cartunista Tim O’Brien, publicada no Instagram por CartoonStock, em 27.05.2021.\n\n{{imgx:1}}\n\n"
for o in ("P7336-Q001","P7336-Q002"):
    sub(o,r"\A",H,"cabeçalho e charge (figura + legenda) das questões 01 e 02, que o extrator não pegou, recortados da página 2 e recolocados",[IMG+"P7336_charge_Q01_02.png"])
sub("P7354-Q001",re.escape("para responder às questões **01** e **02**."),"Leia a tirinha *robertinho idealista*, publicada pelo cartunista André Dahmer em seu perfil no Instagram em 19.10.2023, para responder às questões **01** e **02**.","início do cabeçalho da tirinha que faltava (igual ao da Q02)")
for q in (1,2,3):
    sub("P7359-Q%03d"%q,re.escape("Analise-a para"),"A tirinha a seguir faz parte de uma coletânea de histórias das personagens Calvin e Haroldo, criadas por Bill Waterson. Analise-a para","primeira frase do cabeçalho da tirinha, que faltava")
json.dump(c,open(CF,"w"),ensure_ascii=False,indent=1)
m=json.load(open(R+"/ferramentas_nuvem/fabrica/correcoes/uscs.json"))
for k,v in c.items():
    if k in m:
        e=m[k]; e["statement_sub"]=e.get("statement_sub",[])+v["statement_sub"]; e["motivo"]=e.get("motivo","")+"; "+v["motivo"]
        if "imagens_extra" in v: e["imagens_extra"]=v["imagens_extra"]
    else: m[k]=v
json.dump(m,open(R+"/ferramentas_nuvem/fabrica/correcoes/uscs.json","w"),ensure_ascii=False,indent=1)

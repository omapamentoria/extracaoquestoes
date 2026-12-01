# UFJF 2022 PISM 1 dia 1 = P8739: print do Instagram (Q5) como texto-base; Q4 sem a sobra; Matemática Q11-15; Química Q18, Q20; Q10 conferida.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
tb_recortes("P8739","T5","",[(9,86,491)],(5,5),extra="")
qf,qs,por=prova("P8739"); tf=os.path.dirname(qf)+"/textos_base.json"; tb=json.load(open(tf))
t=[x for x in tb if x["id"]=="P8739-T5"][0]; t["texto"]="A seguir, há um *print* feito durante uma live da cantora inglesa Adele que circulou pelas redes sociais. Leia-o para responder à questão 5.\n\n{{img:1}}"; json.dump(tb,open(tf,"w"),ensure_ascii=False,indent=1)
q=por[4]; q["alternativas"][4]["texto"]="Greg Krustin."; q["fontes"]=[]; q["enunciado"]=q["enunciado"].replace("{{fonte:1}}\n\n","")
por[5]["alternativas"][4]["texto"]=re.sub(r"\s*\*\*Questões de.*","",por[5]["alternativas"][4]["texto"]).strip()
for q in qs:
    for a in q["alternativas"]: a["texto"]=re.sub(r"\s*\*\*(Questões de \d+ a \d+|MATEMÁTICA|QUÍMICA|FÍSICA|BIOLOGIA|GEOGRAFIA|HISTÓRIA)\*\*\s*$","",a["texto"]).strip()
por[10]["apos_alternativas"]=""
salva(qf,qs)

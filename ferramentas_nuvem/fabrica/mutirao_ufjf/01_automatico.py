# UFJF: resolve sem olhar o recorte os pendentes que sao so (a) figura "descartada" que e apenas o logo do cabecalho,
# (b) texto depois da alternativa E que e so cabecalho de secao ou o aviso "Lembre-se: este Caderno..." (apaga apos_alternativas).
# Idempotente. Grava "motivo" em correcoes/ufjf.json. Uso: 01_automatico.py (usa _banco/pendentes/ufjf)
import json,glob,re,sys,fitz,warnings; warnings.filterwarnings("ignore")
R="/home/user/extracaoquestoes"; CF=R+"/ferramentas_nuvem/fabrica/correcoes/ufjf.json"
sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT
C=json.load(open(CF)); sobra=[]
LIXO=re.compile(r"^\s*(\*\*)?(questões de \d+ a \d+|matemática|química|física|biologia|geografia|história|língua portuguesa|literaturas?|questões discursivas|questões objetivas)(\*\*)?\s*$|lembre-se: este caderno",re.I)
for f in sorted(glob.glob(R+"/_banco/pendentes/ufjf/*.json")):
    p=json.load(open(f)); o=p["origem"]; pid=o.split("-")[0]
    if o in C: continue
    qf=glob.glob(R+f"/_banco/questoes/UFJF/*/{pid}/questoes.json")[0]; qs=json.load(open(qf)); q=([x for x in qs if x["id"]==o] or [None])[0]
    if q is None: sobra.append(o); continue
    ok=[]; res=True
    for m in p["motivos"]:
        t=m["tipo"]; tx=m["texto"]
        if t=="figura" and "depois da alternativa E foi descartada" in tx:
            pg=int(re.search(r"pág\. (\d+)",tx).group(1)); d=fitz.open(R+"/"+CAT[pid]["caminho"])[pg-1]
            grandes=[i for i in d.get_image_info() if i["bbox"][2]-i["bbox"][0]>24 and not (i["bbox"][1]<60 and i["bbox"][0]>480)]
            # imagens grandes abaixo da alternativa E da questao? so aceita se nenhuma imagem grande existe na pagina alem do logo
            if grandes: res=False
            else: ok.append("figura descartada era só o logo do cabeçalho (pág. %d)"%pg)
        elif t=="texto depois das alternativas":
            ap=q["apos_alternativas"]; linhas=[l for l in re.split(r"\n+",ap) if l.strip()]
            if linhas and all(LIXO.search(l) for l in linhas[:1]) and (len(linhas)==1 or LIXO.search(linhas[0])):
                if re.search(r"questões discursivas|lembre-se",ap,re.I) or len(linhas)==1: q["apos_alternativas"]=""; ok.append("sobra de cabeçalho/aviso depois da alternativa E apagada"); continue
            res=False
        else: res=False
    if res and ok:
        C[o]={"motivo":"; ".join(sorted(set(ok)))+" — conferido (UFJF/01_automatico)"}; json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1)
    else: sobra.append(o)
json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1)
print("resolvidos:",len([k for k in C if not k.startswith("_")]),"restam:",len(sobra)); print(" ".join(sobra))

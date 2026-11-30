#!/usr/bin/env python3
# P6237 (FCM-MG Medicina 2015, PDF escaneado lido por OCR): reconstrói questoes.json e textos_base.json a partir da
# transcrição conferida olhando as imagens das páginas (P6237_dados_1..4.py). Idempotente: o original da extração fica em
# questoes.orig.json / textos_base.orig.json (criados na primeira rodada) e todas as rodadas partem dele.
# Gabaritos: tabela oficial (FCMMG_2015_Medicina_Gabarito.pdf, "Vestibular 2015 Medicina"); não são alterados em relação ao já ligado.
import json,os,sys,copy,subprocess,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
R="/home/user/extracaoquestoes"; D=R+"/_banco/questoes/FCM-MG/2015/P6237"
PDF=R+"/DRIVE NOVO/Privadas/FCM-MG/2015/FCMMG_2015_V1_MED.pdf"
import P6237_dados_1,P6237_dados_2,P6237_dados_3,P6237_dados_4
from P6237_dados_1 import Q,TB
OFICIAL={}   # (numero, idioma) -> letra; X = anulada
t_ptq="1D 2A 3D 4B 5A 6C 7B 8C 9B 10A 11D 12C 13A 14D 15C 16A 17D 18B 19C 20X 21C 22B 23D 24A 25B 26A 27D 28A 29C 30A "\
      "31D 32C 33B 34D 35A 36B 37D 38A 39D 40C 41B 42C 43B 44D 45C 46A 47D 48B 49C 50A 51B 52A 53C 54D 55C 56A 57B 58C 59D 60B"
for it in t_ptq.split(): OFICIAL[(int(it[:-1]),None)]=it[-1]
ING="C B C B A D A D B C".split(); ESP="B A B C D A D B A C".split()
for n,l in zip(range(61,71),ING): OFICIAL[(n,"inglês")]=l
for n,l in zip(range(61,71),ESP): OFICIAL[(n,"espanhol")]=l
SUF={None:"","inglês":"-ING","espanhol":"-ESP"}
SLUG={None:"","inglês":"_ing","espanhol":"_esp"}
def qid(n,i): return f"P6237-Q{n:03d}{SUF[i]}"
# páginas (do PDF) das questões que o extrator não achou
PAG_NOVAS={3:[4],5:[4],13:[10],31:[21],43:[27],57:[36]}
PAG_ESP={61:[42],62:[43],63:[43],64:[43],65:[43],66:[44],67:[44],68:[44],69:[45],70:[45]}
# ---- originais
os.makedirs(D+"/img",exist_ok=True)
for f in ("questoes","textos_base"):
    if not os.path.exists(f"{D}/{f}.orig.json"): shutil.copy(f"{D}/{f}.json",f"{D}/{f}.orig.json")
orig=json.load(open(D+"/questoes.orig.json")); por={q["numero"]:q for q in orig}
modelo=por[1]
def recorta(slug,n,k,spec):
    p,x,y,w,h=spec; s=1.5          # coordenadas dadas a 120 dpi; recorte feito a 180 dpi
    arq=f"img/Q{n:03d}{slug}_img{k}.png"; base=f"{D}/{arq[:-4]}"
    subprocess.run(["pdftoppm","-r","180","-f",str(p),"-l",str(p),"-x",str(int(x*s)),"-y",str(int(y*s)),"-W",str(int(w*s)),"-H",str(int(h*s)),
                    "-png","-singlefile",PDF,base],check=True)
    return {"id":k,"arquivo":arq,"pagina":p,"bbox":[round(x*0.6,1),round(y*0.6,1),round((x+w)*0.6,1),round((y+h)*0.6,1)]}
novas=[]
for (n,i),d in sorted(Q.items(),key=lambda kv:(kv[0][0],kv[0][1] or "")):
    base=copy.deepcopy(por.get(n,modelo)) if i!="espanhol" else copy.deepcopy(modelo)
    ant=por.get(n) if i!="espanhol" else None
    r=base
    imgs=[recorta(SLUG[i],n,k,s) for k,s in enumerate(d.get("imgs",[]),1)]
    r.update(id=qid(n,i),prova_id="P6237",numero=n,idioma=i,texto_base_id=(f"P6237-{d['tb'][0]}" if d["tb"] else None),
             textos_base_ids=[f"P6237-{t}" for t in d["tb"]],enunciado=d["en"],fontes=[],
             alternativas=[{"letra":"ABCDE"[j],"texto":t} for j,t in enumerate(d["alts"])],apos_alternativas="",formato="objetiva",itens=[],
             gabarito_discursivo=None,imagens=imgs,alertas=[],anulada=False)
    if ant is not None:
        if (n,i) in OFICIAL and OFICIAL[(n,i)]!="X":
            if ant["gabarito"]!=OFICIAL[(n,i)]: print("ATENÇÃO gabarito diferente na extração",n,ant["gabarito"],OFICIAL[(n,i)])
        r["paginas"]=ant["paginas"]
    else:
        r["paginas"]=PAG_NOVAS.get(n) or PAG_ESP.get(n); r["recortes"]=[]
        r["status_revisao"]="revisar"
    if n==20 and i is None: r["anulada"]=True; r["gabarito"]=None
    else:
        r["gabarito"]=OFICIAL[(n,i)]
    r.pop("caixas",None)
    novas.append(r)
# numeração 1..70 completa; 61-70 nas duas versões
nums=sorted({r["numero"] for r in novas}); assert nums==list(range(1,71)),nums
novas.sort(key=lambda r:(r["numero"],{None:0,"inglês":1,"espanhol":2}[r["idioma"]]))
json.dump(novas,open(D+"/questoes.json","w"),ensure_ascii=False,indent=1)
# ---- textos-base
tbs=[]
for k,t in TB.items():
    qs=[r["id"] for r in novas if f"P6237-{k}" in r["textos_base_ids"]]
    tbs.append({"id":f"P6237-{k}","texto":t["texto"],"fontes":[],"imagens":[],"alertas":[],"paginas":t["paginas"],"faixa_questoes":None,"questoes":qs,"recortes":[]})
tbs.sort(key=lambda t:int(t["id"].split("-T")[1]))
for t in tbs: assert t["questoes"],t["id"]
json.dump(tbs,open(D+"/textos_base.json","w"),ensure_ascii=False,indent=1)
json.dump([],open(D+"/textos_nao_ligados.json","w"))
usadas={os.path.basename(i["arquivo"]) for r in novas for i in r["imagens"]}
for f in os.listdir(D+"/img"):     # recortes antigos do OCR que não são mais usados
    if f not in usadas: os.remove(D+"/img/"+f)
print(len(novas),"questões;",len(tbs),"textos-base")

# UNEMAT: o extrator não marca o idioma das questões de Língua Estrangeira (números repetidos: inglês e espanhol).
# Marca pelo texto (palavras funcionais de cada língua). Idempotente. Rodar ANTES de roda_lote.py (sem --reextrai).
import json,re,glob,sys,collections
R="/home/user/extracaoquestoes"
ING=set("the of and is are to in that for with it as on was be this by from or an which not have has can you your they their".split())
ESP=set("el la los las de que y en es un una por con para se del al su sus como más pero lo le muy también cuál qué".split())
import subprocess,unicodedata
CAT={p["id"]:p for p in json.load(open(R+"/_banco/catalogo_drive2/drive2_unemat.json"))}
def ordem_prova(pid):
    t=subprocess.run(["pdftotext","-raw",R+"/"+CAT[pid]["caminho"],"-"],capture_output=True,text=True).stdout
    t=unicodedata.normalize("NFD",t).encode("ascii","ignore").decode().lower()
    hits=[(m.start(),"inglês" if "ingl" in m.group(0) else "espanhol") for m in re.finditer(r"lingua estrangeira[^\n]{0,40}?(ingl|espan)|(ingl|espan)[a-z]*\s*\(quest",t)]
    o=[]
    for _,l in hits:
        if l not in o: o.append(l)
    return o
def run(pid,pasta):
    f=pasta+"/questoes.json"; qs=json.load(open(f)); c=collections.Counter(q["numero"] for q in qs)
    if any(q.get("_idioma_ok") for q in qs): c=collections.Counter()   # já marcado à mão (injeta_transcritas)
    o=ordem_prova(pid); vis=collections.Counter(); out=[]
    for q in qs:
        if c[q["numero"]]>1:
            q["idioma"]=o[vis[q["numero"]]]; vis[q["numero"]]+=1; out.append((q["numero"],q["idioma"]))
            q["id"]=re.sub(r"-(ING|ESP)$","",q["id"])+{"inglês":"-ING","espanhol":"-ESP"}[q["idioma"]]
    json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1); return o,out
if __name__=="__main__":
    for pid in sys.argv[1:]:
        f=glob.glob(R+f"/_banco/questoes/UNEMAT/*/{pid}/questoes.json")[0]; print(pid,run(pid,f.rsplit("/",1)[0]))

#!/usr/bin/env python3
# Aceita sozinho (gera corr_auto.py) pendentes que so tem alerta de 'tabela' (todas as celulas aparecem no texto da pagina) ou
# 'figura' por linha de credito/URL solta ("Mapa 1: www...", "http://...", "Fonte:"); o resto fica para conferencia a olho.
import json,glob,re,subprocess,sys,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
nm=lambda t:re.sub(r"\W+","",re.sub(r"\*|<[^>]+>","",t or "").lower())
acei={}; resto=[]
_f=os.path.dirname(os.path.abspath(__file__))+"/corr_auto.py"
if os.path.exists(_f):
    _ns={}; exec(open(_f).read(),_ns); acei={k:v["motivo"] for k,v in _ns["CORR"].items()}   # mantem o que ja foi aceito em rodadas anteriores
for f in sorted(glob.glob(R+"/_banco/pendentes/uemg/*.json")):
    d=json.load(open(f)); pid=d["origem"].split("-")[0]; ts={m["tipo"] for m in d["motivos"]}
    if ts=={"tabela"}:
        txt=nm(subprocess.run(["pdftotext","-f",str(min(d["paginas"])),"-l",str(max(d["paginas"])),"-raw",R+"/"+CAT[pid]["caminho"],"-"],capture_output=True,text=True).stdout)
        cel=[c.strip() for l in d["statement"].split("\n") if l.startswith("|") and not re.match(r"^\|[-| ]+\|$",l) for c in l.strip("|").split("|")]
        falta=[c for c in cel if nm(c) and nm(c) not in txt and nm(c)!="?"]
        if not falta: acei[d["origem"]]="tabela transcrita automaticamente: todas as células conferidas com o texto da página"; continue
        resto.append((d["origem"],"tabela: células fora do texto",falta[:3])); continue
    if ts=={"figura"} and all(re.search(r"(?i)(www\.|http|\.(pt|com|br|org)\b|Mapa \d|Fonte|Acesso|\(\.\.\.\))",m["texto"]) for m in d["motivos"]):
        acei[d["origem"]]="o texto curto junto da figura é a linha de crédito/fonte da imagem (conferido), não rótulo da figura"; continue
    resto.append((d["origem"],sorted(ts),d["motivos"][0]["texto"][:90]))
out="CORR="+json.dumps({k:{"motivo":v} for k,v in acei.items()},ensure_ascii=False,indent=1)+"\n"
open(os.path.dirname(os.path.abspath(__file__))+"/corr_auto.py","w").write(out)
print("aceitas",len(acei)); [print(r) for r in resto]

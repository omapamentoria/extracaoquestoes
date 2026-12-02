#!/usr/bin/env python3
# Aceita sozinho (gera corr_auto.py) pendentes que so tem alerta de 'tabela' (todas as celulas aparecem no texto da pagina) ou
# 'figura' por linha de credito/URL solta ("Mapa 1: www...", "http://...", "Fonte:"); o resto fica para conferencia a olho.
import json,glob,re,subprocess,sys,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
nm=lambda t:re.sub(r"\W+","",re.sub(r"\*|<[^>]+>","",t or "").lower())
acei={}; extra={}; _old_extra={}; resto=[]
_f=os.path.dirname(os.path.abspath(__file__))+"/corr_auto.py"
if os.path.exists(_f):
    _ns={}; exec(open(_f).read(),_ns); acei={k:v["motivo"] for k,v in _ns["CORR"].items() if set(v)=={"motivo"}}; _old_extra={k:v for k,v in _ns["CORR"].items() if set(v)!={"motivo"}}   # mantem o que ja foi aceito em rodadas anteriores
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
    # regra C: o 9 da fonte de alguns PDFs (2008) vira o caractere \x18; e "texto depois das alternativas" que e so numero de pagina/titulo de prova
    todo=d["statement"]+" ".join(a["texto"] for a in d["alternativas"])+(d.get("apos_alternativas") or "")
    apos=d.get("apos_alternativas") or ""; cor={}
    if "\x18" in todo: cor["texto_sub"]=[["(?<=\\d)\x18|\x18(?=\\d)","9"],["\x18",""]]
    if apos.strip() and not re.sub(r"\*\*\d+\*\*|\*\*PROVA DE [^*]+\*\*|[\d\x18]+|\s","",apos) : cor["apos_alternativas"]=""
    if cor.get("apos_alternativas")=="" and d["alternativas"] and re.search(r"\s*\*\*PROVA DE [^*]+\*\*\s*\Z",d["alternativas"][-1]["texto"]): cor["alt_sub"]={d["alternativas"][-1]["letra"]:["\\s*\\*\\*PROVA DE [^*]+\\*\\*\\s*\\Z",""]}
    simb={"símbolo","transcrição"}; so_nums=all("\x18" in m["texto"] or "\\x18" in m["texto"] or "texto depois" in m["tipo"] or m["tipo"] in("símbolo","transcrição","outro") and "\x18" in todo for m in d["motivos"])
    if cor and ts<= {"símbolo","transcrição","texto depois das alternativas","figura"} and "(cid:" not in todo and (("\x18" in todo) or ts=={"texto depois das alternativas"}) and not re.search(r"[A-Za-z]{3,} [A-Za-z]{3,} [A-Za-z]{3,}", apos[:60]+""):
        cor["motivo"]="o '9' de alguns números saiu como caractere de controle no PDF (corrigido para 9) e/ou o 'texto depois das alternativas' era só número de página e título da próxima prova"
        extra[d["origem"]]=cor; continue
    resto.append((d["origem"],sorted(ts),d["motivos"][0]["texto"][:90]))
allc={k:{"motivo":v} for k,v in acei.items()}
for k,v in _old_extra.items(): allc[k]=v
allc.update(extra)
out="CORR="+json.dumps(allc,ensure_ascii=False,indent=1)+"\n"
open(os.path.dirname(os.path.abspath(__file__))+"/corr_auto.py","w").write(out)
print("aceitas",len(acei)); [print(r) for r in resto]

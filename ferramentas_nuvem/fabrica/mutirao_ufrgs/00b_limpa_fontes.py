# "Fontes" que sao so o rodape da pagina ("UFRGS – CV/2023 – FÍSICA 9") saem das questoes e dos textos-base; renumera {{fonte:N}}. Uso: 00b_limpa_fontes.py PID...
import sys,json,glob,re
RX=re.compile(r"^\W*UFRGS\s*[–-]\s*CV\s*/?\s*\d{4}")
def limpa(obj,campos):
    fs=obj.get("fontes") or []
    if not any(RX.match(f) for f in fs): return 0
    novo={}; lista=[]
    for i,f in enumerate(fs,1):
        if not RX.match(f): lista.append(f); novo[i]=len(lista)
    def ren(t):
        t=re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%d}}"%novo[int(m.group(1))] if int(m.group(1)) in novo else "",t or "")
        return re.sub(r"\n{3,}","\n\n",t).strip()
    for c in campos: 
        if c in obj: obj[c]=ren(obj[c])
    if "alternativas" in obj:
        for a in obj["alternativas"]: a["texto"]=ren(a["texto"])
    obj["fontes"]=lista; return 1
n=0
for pid in sys.argv[1:]:
    qf=glob.glob(f"/home/user/extracaoquestoes/_banco/questoes/UFRGS/*/{pid}/questoes.json")[0]; tf=qf.replace("questoes.json","textos_base.json")
    qs=json.load(open(qf)); tb=json.load(open(tf))
    k=sum(limpa(q,("enunciado","apos_alternativas")) for q in qs)+sum(limpa(t,("texto",)) for t in tb)
    json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1); json.dump(tb,open(tf,"w"),ensure_ascii=False,indent=1); print(pid,k,end="; ")

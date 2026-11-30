# Ajudantes comuns dos ajustes FCM-MG (edição idempotente de questoes.json / textos_base.json de uma prova)
import json,re,glob
R="/home/user/extracaoquestoes"
class Prova:
    def __init__(s,pid):
        s.pid=pid; s.d=glob.glob(f"{R}/_banco/questoes/FCM-MG/*/{pid}")[0]
        s.q=json.load(open(s.d+"/questoes.json")); s.t=json.load(open(s.d+"/textos_base.json"))
        s.por={x["numero"]:x for x in s.q}; s.tb={x["id"]:x for x in s.t}
    def save(s):
        json.dump(s.q,open(s.d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(s.t,open(s.d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    def alt(s,n,L): return [a for a in s.por[n]["alternativas"] if a["letra"]==L][0]
    def rep(s,n,campo,old,new):
        """campo: 'enunciado','apos' ou letra da alternativa; troca texto literal (idempotente)"""
        x=s.por[n]
        if campo=="enunciado": h,k=x,"enunciado"
        elif campo=="apos": h,k=x,"apos_alternativas"
        else: h,k=s.alt(n,campo),"texto"
        if old in h[k]: assert h[k].count(old)==1,(n,campo,old); h[k]=h[k].replace(old,new)
        else: assert new in h[k],(n,campo,"nao achou",old)
    def setf(s,n,campo,new):
        x=s.por[n]
        if campo=="enunciado": x["enunciado"]=new
        elif campo=="apos": x["apos_alternativas"]=new
        else: s.alt(n,campo)["texto"]=new
    def tbrep(s,tid,old,new):
        h=s.tb[tid]
        if old in h["texto"]: assert h["texto"].count(old)==1,(tid,old); h["texto"]=h["texto"].replace(old,new)
        else: assert new in h["texto"],(tid,"nao achou",old)
    def liga(s,tid,nums):
        t=s.tb[tid]
        for n in nums:
            x=s.por[n]; ids=x.get("textos_base_ids") or []
            if tid not in ids: ids.append(tid)
            x["textos_base_ids"]=ids; x["texto_base_id"]=ids[0]
            qid=x["id"]
            if qid not in t["questoes"]: t["questoes"].append(qid)
        t["questoes"].sort()
    def desliga_apaga(s,tid):
        t=s.tb.pop(tid,None)
        if t: s.t=[y for y in s.t if y["id"]!=tid]
        for x in s.q:
            ids=[i for i in (x.get("textos_base_ids") or []) if i!=tid]
            if len(ids)!=len(x.get("textos_base_ids") or []): x["textos_base_ids"]=ids; x["texto_base_id"]=ids[0] if ids else ""
    def junta(s):
        def j(t):
            t=re.sub(r"([A-Za-zÀ-ÿ])-\n\n([A-Z][a-zà-ÿ])",r"\1-\2",t)   # nome composto partido (Garcia-\n\nAlbéniz)
            ps=(t or "").split("\n\n"); out=[]
            for p in ps:
                if out and len(out[-1].split("\n")[-1])>=40 and not re.search(r"[.:;!?”\")»…\]>}]$",out[-1].rstrip()) and re.match(r"[a-zà-ú]",p) and not out[-1].rstrip().endswith("  "): out[-1]=out[-1].rstrip()+" "+p
                else: out.append(p)
            return "\n\n".join(out)
        for x in s.q:
            x["enunciado"]=j(x["enunciado"])
        for t in s.t: t["texto"]=j(t["texto"])

def quita_imgs(P,n,arquivos,novo_enunciado=None,novas_alts=None):
    """tira imagens (por nome de arquivo) da questão n, renumerando as demais; se dado, antes põe o texto novo (com a numeração antiga). Idempotente."""
    x=P.por[n]
    if not any(i["arquivo"] in arquivos for i in x["imagens"]): return False
    if novo_enunciado is not None: x["enunciado"]=novo_enunciado
    for L,t in (novas_alts or {}).items(): P.alt(n,L)["texto"]=t
    fica=[i for i in x["imagens"] if i["arquivo"] not in arquivos]; mp={}
    for k,i in enumerate(fica,1): mp[str(i["id"])]=str(k); i["id"]=k
    ren=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%s}}"%mp.get(m.group(1),m.group(1)) if m.group(1) in mp else "",t or "")
    x["imagens"]=fica; x["enunciado"]=ren(x["enunciado"]); x["apos_alternativas"]=ren(x.get("apos_alternativas"))
    for a in x["alternativas"]: a["texto"]=ren(a["texto"])
    return True

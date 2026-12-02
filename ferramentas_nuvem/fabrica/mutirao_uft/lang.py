# Seções de língua estrangeira (UFT manhã): lê o fluxo de colunas do PDF e devolve, por idioma, as questões 17-24 e o "pré-material" (texto-base/intro/fonte) de cada uma.
import re,sys,json,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
R="/home/user/extracaoquestoes"
LAB=re.compile(r"^\*{0,2}(QUESTION|PREGUNTA|QUESTÃO|QUESTAO)\s+(\d+)\*{0,2}\.?\s*$",re.I)
ALT=re.compile(r"^\*{0,2}\(([A-D])\)\*{0,2}\s*(.*)$")
def nome(pid): return pid
def fluxo_secoes(pid,pg_ini,pg_fim):
    F=[]
    for p in range(pg_ini,pg_fim+1): F+=lib.linhas_pag(pid,p)
    secs={}; cur=None
    for p,t,ind,top in F:
        s=re.sub(r"\*+","",t).strip()
        m=re.match(r"(?i)PROVA DE L[ÍI]NGUA (INGLESA|ESPANHOLA)",s)
        if m: cur="inglês" if m.group(1).upper().startswith("ING") else "espanhol"; secs.setdefault(cur,[]); continue
        if re.match(r"(?i)(PROVA DE )?MATEM[ÁA]TICA E SUAS",s): continue
        ml=LAB.match(re.sub(r"\s+"," ",t).strip())
        if ml and int(ml.group(2))>24: cur=None
        if cur: secs[cur].append((t,ind))
    return secs
def junta(ls):
    out=""
    for x in ls:
        x=x.strip()
        if not out: out=x
        elif re.search(r"https?://\S*-$",out) or (re.search(r"\S-$",out) and " " not in x and "http" in out): out+=x
        elif re.search(r"[A-Za-zÀ-ú]-$",out) and x[:1].islower() and not re.search(r"\b(?:de|la|las)-$",out): out=out[:-1]+x
        else: out+=" "+x
    return re.sub(r"\*\* \*\*"," ",out)
def paras(linhas):
    out=[];cur=[]
    for t,ind in linhas:
        todo_b=t.startswith("**") and t.endswith("**") and t.count("**")==2
        prev_b=bool(cur) and cur[-1].startswith("**") and cur[-1].endswith("**") and cur[-1].count("**")==2
        if cur and ((ind>6 and not (todo_b and prev_b)) or (todo_b and not prev_b) or (prev_b and not todo_b)): out.append(junta(cur)); cur=[]
        cur.append(t)
    if cur: out.append(junta(cur))
    return out
def parse(pid,idioma,S):
    """S: [(texto,ind)] da seção. -> {num:{pre:[paragrafos],enun:[par],alts:{L:txt}}}"""
    qs={}; pre=[]; i=0; cur=None; ult=None; alts=None
    # marca quebras: label de questao
    blocos=[]; atual=None
    for t,ind in S:
        m=LAB.match(re.sub(r"\s+"," ",t).strip())
        if m:
            atual={"n":int(m.group(2)),"pre":list(pre),"lin":[]}; pre=[]; blocos.append(atual); continue
        if atual is not None:
            ma=ALT.match(t.strip())
            if ma or atual.get("alt"):
                if ma: atual.setdefault("alt",[]).append([ma.group(1),[ma.group(2)]]); continue
                # continuacao de alternativa ou pre-material da proxima?
                if atual["alt"] and len(atual["alt"])==4 and ind<=0 and (re.match(r"^\*{0,2}(Read|Lee|Observa|Responde|Leia|Analise)",t.strip()) or t.strip().startswith("**")) : pre.append((t,ind)); atual=None; continue
                if atual["alt"] and len(atual["alt"])==4 and ind==0 and atual["alt"][-1][1] and len(atual["alt"][-1][1])>=1 and not ALT.match(t.strip()) and atual.get("fim") : pre.append((t,ind)); continue
                atual["alt"][-1][1].append(t.strip()); continue
            atual["lin"].append((t,ind))
        else: pre.append((t,ind))
    for b in blocos:
        qs[b["n"]]={"pre":paras(b["pre"]),"enun":paras(b["lin"]),"alts":{L:junta(v) for L,v in b.get("alt",[])}}
    return qs
if __name__=="__main__":
    pid=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
    for idi,S in fluxo_secoes(pid,a,b).items():
        qs=parse(pid,idi,S); print("=====",idi)
        for n,q in qs.items():
            print(n,"PRE",[x[:50] for x in q["pre"]],"ENUN",[x[:50] for x in q["enun"]],"ALTS",{k:v[:25] for k,v in q["alts"].items()})

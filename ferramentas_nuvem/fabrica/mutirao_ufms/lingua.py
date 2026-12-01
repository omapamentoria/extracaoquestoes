import sys,re,json,collections; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem",os.path.dirname(os.path.abspath(__file__)) if (os:=__import__("os")) else ""]
from lib import *
HEAD=re.compile(r"\s*L[ÍI]NGUA ESTRANGEIRA( MODERNA)?\s*[–-]\s*(INGL[ÊE]S|ESPANHOL|FRANC[ÊE]S)",re.I)
NOVA_BASE=re.compile(r"^\*{0,2}(As quest|Leia|Lea|Lee |Responda|Considere o texto|Observe)",re.I)
def junta(ls):
    out=""
    for x in ls:
        x=x.strip()
        if not out: out=x
        elif re.search(r"[A-Za-zÀ-ú]-$",out) and x[:1].islower(): out+=x
        else: out+=" "+x
    return out
def limpa(t):
    for _ in range(4):
        t=re.sub(r"\*\* \*\*"," ",t)
        t=re.sub(r"(?<!\*)\*([^*\n]+?)\* \*([^*\n]+?)\*(?!\*)",r"*\1 \2*",t)
        t=re.sub(r"(?<!\*)\*\*([^*\n]+?)\*\* \*\*([^*\n]+?)\*\*(?!\*)",r"**\1 \2**",t)
    t=re.sub(r"(\*+) ([:;,.!?”)\]])",r"\1\2",t); t=re.sub(r"([“(\[]) +",r"\1",t); t=re.sub(r" +([”)\]])",r"\1",t)
    t=re.sub(r"Fonte: \. (\S+)",r"Fonte: \1.",t)
    return t.strip()
def _tit(F,k):
    t=F[k][1].replace("*","")
    if re.match(r"\s*L[ÍI]NGUA ESTRANGEIRA( MODERNA)?\s*([–-]\s*)?$",t,re.I) and k+1<len(F): return t+" "+F[k+1][1].replace("*","")
    return t
def secao(pid,idioma):
    F=fluxo(pid); ehead=lambda k: re.match(r"\s*L[ÍI]NGUA ESTRANGEIRA( MODERNA)?\s*[–-]?\s*(INGL[ÊE]S|ESPANHOL|FRANC[ÊE]S)",_tit(F,k).replace("Ê","E"),re.I) is not None
    i=next(k for k in range(len(F)) if ehead(k) and idioma in _tit(F,k).upper().replace("Ê","E"))
    j=next((k for k in range(i+2,len(F)) if ehead(k)),len(F))
    # corta na primeira questao fora da faixa 01-05 (ex.: "06 - ...")
    fim=next((k for k in range(i+2,j) if re.match(r"\*{0,2}0?([6-9])\s*[-–]\*{0,2}\s+\S",F[k][1])),j)
    return F[i+(2 if _tit(F,i)!=F[i][1].replace("*","") else 1):fim]
def parseia(pid,idioma,nums):
    S=secao(pid,idioma); qpos=[]; vistos=[]
    for k,(p,t,ind,top) in enumerate(S):
        m=re.match(r"\*{0,2}(\d{1,2})\s*[-–.]\*{0,2}\s+\S",t)
        if m and int(m.group(1)) in nums and int(m.group(1)) not in vistos: vistos.append(int(m.group(1))); qpos.append(k)
    paras=lambda linhas:_paras(linhas)
    base=paras([(t,ind>6) for p,t,ind,top in S[:qpos[0]]]); qs={}; extra=[]   # extra: parágrafos soltos depois das alternativas (texto-base seguinte)
    for a,k in enumerate(qpos):
        fim=qpos[a+1] if a+1<len(qpos) else len(S); seg=S[k:fim]
        ia=[t for t,(p,tx,ind,top) in enumerate(seg) if re.match(r"\*{0,2}[A-E]\)",tx)]
        enun=[(re.sub(r"^\*{0,2}\d+\s*[-–.]\*{0,2}\s+","",seg[0][1]),seg[0][2]>6)]+[(x[1],x[2]>6) for x in seg[1:ia[0]]]
        alts={};cur=None;resto=[]
        for p,tx,ind,top in seg[ia[0]:]:
            m=re.match(r"\*{0,2}([A-E])\)\s*(.*)",tx)
            if m and m.group(1).upper() not in alts and (cur is None or ord(m.group(1))==ord(cur.lower())+1): cur=m.group(1).upper(); alts[cur]=m.group(2)
            elif cur=="E" and (NOVA_BASE.match(tx) or resto): resto.append((tx,ind>6))
            elif cur and tx.strip(): alts[cur]=junta([alts[cur],tx])
        qs[vistos[a]]={"enun":limpa(junta([x for x,_ in enun])),"alts":{k_:limpa(v) for k_,v in alts.items()},"p":seg[0][0],"resto":paras(resto)}
    return base,qs
def _paras(linhas):
    out=[];cur=[]
    for t,ind in linhas:
        todo_b=t.startswith("**") and t.endswith("**")
        prev_b=bool(cur) and cur[-1].startswith("**") and cur[-1].endswith("**")
        if cur and ((ind and not (todo_b and prev_b)) or (todo_b and not prev_b) or (prev_b and not todo_b) or NOVA_BASE.match(t)): out.append(junta(cur)); cur=[]
        cur.append(t)
    if cur: out.append(junta(cur))
    return [limpa(x) for x in out]
if __name__=="__main__":
    pid,idi=sys.argv[1],sys.argv[2]; nums=set(int(x) for x in sys.argv[3].split(","))
    base,qs=parseia(pid,idi,nums)
    print("BASE:"); [print(" ¶",x[:110],"…",x[-60:]) for x in base]
    for n,q in qs.items(): print(f"--- {n} (p{q['p']}) {q['enun'][:130]}"); [print("  ",k,v[:70]) for k,v in q["alts"].items()]; [print("  RESTO:",r[:80]) for r in q["resto"]]

def pos(t):
    t=re.sub(r"\*+","",t)
    t=re.sub(r"(?<=[“(\[]) +","",t); t=re.sub(r" +(?=[”)\]:;,.!?])","",t); return t
def grupos(pid,idioma,nums):
    base,qs=parseia(pid,idioma,nums); G=[]; cur=None
    def novo(p):
        nonlocal cur
        t=re.sub(r"\*+","",p); m=re.search(r"quest(?:ões|ão)\s+(?:de\s+)?(\d+)(?:\s*(?:a|e|à)\s*(\d+))?",t)
        a=int(m.group(1)) if m else None; b=int(m.group(2)) if m and m.group(2) else a
        cur={"faixa":(a,b),"paras":[p],"qs":[]}; G.append(cur)
    stream=[("p",x) for x in base]
    for n,q in qs.items(): stream+= [("q",n)]+[("p",x) for x in q["resto"]]
    for k,v in stream:
        if k=="p":
            if cur is None or NOVA_BASE.match(v): novo(v)
            else: cur["paras"].append(v)
        else:
            cur["qs"].append(v) if cur else None
    return G,qs
if __name__=="__main__" and len(sys.argv)>4:
    G,qs=grupos(pid,idi,nums)
    for g in G: print("GRUPO",g["faixa"],"qs",g["qs"],"paras",len(g["paras"]),[x[:50] for x in g["paras"][:2]])

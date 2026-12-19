#!/usr/bin/env python3
# Reinsere palavras curtas (a, o, e, é, as, os, um, de, do, da, em, no, na, ao, à, que) que a extracao perdeu em paginas divididas em colunas.
# So age quando o par de palavras da questao NAO existe no PDF mas existe com UMA palavra curta no meio (candidato unico).
# Uso: conserta_perdidas.py <pasta banco> <PID> <pdf relativo a DRIVE NOVO/FPS>   (idempotente; rodar depois do roda_tudo)
import sys,json,glob,re,subprocess,collections
banco,pid,pdf=sys.argv[1:4]
CURTAS={"a","o","e","é","as","os","um","de","do","da","em","no","na","ao","à","que","se","por","com"}
txt=subprocess.check_output(["pdftotext","/home/user/extracaoquestoes/DRIVE NOVO/FPS/"+pdf,"-"]).decode()
W=r"[\wÀ-ÿ]+"; tok=lambda t:re.findall(W,t.lower())
T=tok(txt); bi={(T[i],T[i+1]) for i in range(len(T)-1)}; gap=collections.defaultdict(set)
for i in range(len(T)-2): gap[(T[i],T[i+2])].add(T[i+1])
def conserta(t):
    n=0
    # percorre pares de palavras vizinhas em texto limpo de marcacao, preservando-a: trabalha por regex sobre o texto original
    pat=re.compile(r"(?<![\wÀ-ÿ])("+W+r")((?:\s|</?[ubi]>|\*|\.|,|\))+)("+W+r")(?![\wÀ-ÿ])",re.I)
    pos=0;out=[];
    for m in pat.finditer(t):
        pass
    def rep(m):
        nonlocal n
        x,sep,y=m.group(1),m.group(2),m.group(3)
        if "{{" in sep: return m.group(0)
        k=(x.lower(),y.lower())
        if k not in bi and k in gap and len(gap[k])==1:
            c=next(iter(gap[k]))
            if c in CURTAS and not re.search(r"[:;]",sep) :
                if "." in sep: c=c.capitalize()
                n+=1
                s1=re.sub(r"^((?:\s|</?[ubi]>|\*|\.)*?)(\s+)$",r"\1\2",sep)
                return x+sep+c+" "+y
        return m.group(0)
    return pat.sub(rep,t),n
tot=0
for f in glob.glob(banco+"/final/partes/*.json"):
    Q=json.load(open(f)); ch=False
    for q in Q:
        if not str(q.get("origem_texto","")).startswith(pid): continue
        for obj,k in [(q,"statement")]+[(a,"texto") for a in q["alternativas"]]:
            nt,n=conserta(obj[k])
            if n: obj[k]=nt; ch=True; tot+=n; print(q["origem_texto"],n,"|",nt[:0])
    if ch:
        raw=open(f).read(); json.dump(Q,open(f,"w"),ensure_ascii=False,separators=(",",":") if raw.count("\n")<=1 else None)
print("palavras reinseridas:",tot)

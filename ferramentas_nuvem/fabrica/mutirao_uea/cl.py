# ajuda da conferência da classificação: cl.py <PID> "001 A092-01 009ESP A103-01 ..." acrescenta em correcoes/uea_classif.txt
import sys,re
F='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/uea_classif.txt'
pid,txt=sys.argv[1],sys.argv[2]; t=txt.split(); assert len(t)%2==0
cur={}
for L in open(F):
    if L.strip() and not L.startswith('#'): a,b=L.split(); cur[a]=b
for i in range(0,len(t),2):
    n,c=t[i],t[i+1]; m=re.match(r"(\d+)(ING|ESP)?$",n); assert m and re.match(r"A\d{3}-\d\d$",c),(n,c)
    cur[f"{pid}-Q{int(m.group(1)):03d}"+(f"-{m.group(2)}" if m.group(2) else "")]=c
head=open(F).readline()
open(F,'w').write(head+"".join(f"{k} {v}\n" for k,v in sorted(cur.items())))
print(len(cur))

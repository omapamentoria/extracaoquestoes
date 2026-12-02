#!/usr/bin/env python3
# Insper: confere se cada questao extraida traz TODAS as palavras que o PDF mostra no bloco "QUESTAO NN" (pdftotext por coluna).
# Palavras do PDF que nao estao na questao (nem nos textos-base) = texto perdido pelo extrator. Uso: confere_texto.py [pids...]
import json,re,subprocess,sys,unicodedata
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
P=[(p,CAT[p]) for p in (sys.argv[1:] or ["P6505","P6508","P6511","P6514"])]
norm=lambda s:unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
tok=lambda s:set(w for w in re.findall(r"[a-z0-9]{4,}",norm(re.sub(r"<[^>]+>|\{\{[^}]+\}\}|\\\(|\\\)|\\[a-z]+","  ",s))))
def corrige(pid,corr): return None
for pid,c in P:
    pdf=R+"/"+c["caminho"]; pages=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1))
    D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/"
    qs=json.load(open(D+"questoes.json")); tb={t["id"]:t for t in json.load(open(D+"textos_base.json"))}
    alltb=set().union(*[tok(t["texto"]) for t in tb.values()]) if tb else set()
    stream=[]
    for p in range(1,pages+1):
        for x,w in ((0,297),(297,298)):
            t=subprocess.run(["pdftotext","-layout","-f",str(p),"-l",str(p),"-x",str(x),"-y","20","-W",str(w),"-H","780",pdf,"-"],capture_output=True,text=True).stdout
            stream.append(t)
    full="\n".join(stream)
    parts=re.split(r"QUEST[ÃA]O\s+(\d+)",full)
    blocks={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
    print("==",pid,len(blocks),"blocos")
    for q in qs:
        n=q["numero"]; b=blocks.get(n)
        if b is None: print(" Q%d sem bloco"%n); continue
        b=re.sub(r"Confidencial até.*|INSP\d+.*|\n\s*\d+\s*\n","\n",b); b=re.sub(r"[-\u00ad]\s*\n\s*(?=[a-zà-ú])","",b)
        pool=tok(q["enunciado"]+" "+" ".join(a["texto"] for a in q["alternativas"])+" "+(q.get("apos_alternativas") or "")+" "+" ".join(q.get("fontes") or [])
                 +" ".join(tb[i]["texto"] for i in q.get("textos_base_ids",[]) if i in tb))|alltb
        falta=sorted(tok(b)-pool-set(w for w in tok(b) if any(w in x for x in pool)))
        if falta: print(" Q%d falta:"%n,falta[:14],len(falta))

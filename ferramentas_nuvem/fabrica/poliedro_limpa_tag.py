# Tira o codigo interno do item Poliedro do inicio do enunciado nos arquivos de parte ja gravados. Uso: poliedro_limpa_tag.py <arquivo.json>...
import json,re,sys
RX=re.compile(r"\A\s*_ ?\d{2}_\w*ENEM_[A-Za-z0-9_]+[ \t]*\n*")
tot=0
for f in sys.argv[1:]:
    raw=open(f).read(); compact=raw.count("\n")<=1; d=json.loads(raw); n=0
    for q in d:
        if str(q.get("origem_texto","")).startswith("P") and q.get("instituicao")=="Poliedro" or str(q.get("edicao","")).startswith("Simulado Poliedro"):
            s=RX.sub("",q["statement"])
            if s!=q["statement"]: q["statement"]=s; n+=1
    if n:
        json.dump(d,open(f,"w"),ensure_ascii=False) if compact else json.dump(d,open(f,"w"),ensure_ascii=False,indent=0)
    tot+=n; print(f.split("/")[-1],n)
print("total",tot)

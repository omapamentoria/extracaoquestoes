#!/usr/bin/env python3
# UNIMONTES: confere cada questao extraida (enunciado + alternativas) contra o texto do layout do PDF (duas leituras do mesmo PDF).
# Lista as que diferem (letras e numeros normalizados). Uso: 03_confere.py [PID...]
import sys,os,re,json,difflib
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem",os.path.dirname(os.path.abspath(__file__))]
import lay
from catalogo import CAT
R="/home/user/extracaoquestoes"
norm=lambda s:re.sub(r"[\W_\d]+","",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|[*\\]|\\\(|\\\)","",s or "").lower())
def sem_fonte(ls):
    out=[];f=False
    for l in ls:
        if re.match(r"^\s*(Fonte|Disponível|FONTE)\b",l): f=True
        elif not l.strip(): f=False
        if not f: out.append(l)
    return out
def run(pid,lim=0.985):
    c=CAT[pid]; Q=json.load(open(f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/questoes.json")); pre,segs=lay.parse(R+"/"+c["caminho"]); out=[]
    for q,s in zip(Q,segs):
        a=norm(q["enunciado"]+"".join(x["texto"] for x in q["alternativas"]))
        lay_txt=" ".join(l for l in sem_fonte(s["enun"])+[re.sub(r"^\s*[A-E]\)\s*","",l) for l in s["alts"]])
        b=norm(lay_txt)
        r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio() if a!=b else 1.0
        if r<lim: out.append((q["id"],round(r,3),len(a),len(b)))
    return out
if __name__=="__main__":
    for pid in (sys.argv[1:] or ["P9608","P9609","P9610","P9611","P9612","P9613","P9614","P9615","P9618","P9619","P9622"]):
        o=run(pid); print(pid,len(o),o)

#!/usr/bin/env python3
# FPS: depois de uma rodada (que gera _fabrica_tmp/fps/int_<PID>.json), marca como _nao_casa toda questao casada com registro do banco
# antigo cujas alternativas estao em OUTRA ORDEM (registro de outro tipo de caderno: casar corrompe o gabarito). Idempotente.
# Uso: nao_casa_auto.py <pasta do banco> PID [PID...]
import sys,json,glob,re
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica"]
from mutirao_util import _carrega,_grava
L="fps"; banco=sys.argv[1]
old={}
for f in glob.glob(banco+"/final/partes/*.json"):
    for q in json.load(open(f)): old[q["id"]]=q
norm=lambda t: re.sub(r"\W+","",re.sub(r"<[^>]+>|\{\{[^}]+\}\}","",t or "").lower())
c=_carrega(L); nc=c.setdefault("_nao_casa",{}); n=0
for pid in sys.argv[2:]:
    I=json.load(open(f"/home/user/extracaoquestoes/_fabrica_tmp/fps/int_{pid}.json"))
    for k in I["casadas"]:
        o=old.get(k["id_banco"])
        if not o: continue
        a=[norm(x["texto"]) for x in o["alternativas"]]; b=[norm(x["texto"]) for x in k["registro"]["alternativas"]]
        if a!=b and k["origem_texto"] not in nc:
            nc[k["origem_texto"]]=[k["id_banco"]]; c.setdefault(k["origem_texto"],{"motivo":"o registro parecido do banco antigo é de outro tipo de caderno (alternativas em outra ordem): não casar, entra como questão nova do Tipo A/1"}); n+=1
            print(pid,k["origem_texto"],k["id_banco"],"alternativas em outra ordem -> _nao_casa")
_grava(L,c); print("marcadas",n)

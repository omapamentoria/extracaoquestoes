#!/usr/bin/env python3
# UERJ: depois da extracao e antes do gabarito do roda_lote. Numeros repetidos (lingua estrangeira) viram versoes
# espanhol/francês/inglês pela ORDEM em que aparecem (a ordem do caderno = ordem do gabarito oficial), id com -ESP/-FRA/-ING,
# gabarito vindo do oficial (gab_uerj.py). Francês fica fora (decisão do Matheus: francês não é aceito): vai em _fora.
# Uso: uerj_prepara.py PID...   (idempotente)
import json,sys,collections
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica"]
from catalogo import CAT
import gab_uerj
CF=R+"/ferramentas_nuvem/fabrica/correcoes/uerj.json"; C=json.load(open(CF)); fora=C.setdefault("_fora",{})
TODAS={"P8599"}
ORDEM=["espanhol","francês","inglês"]; SUF={"espanhol":"ESP","francês":"FRA","inglês":"ING"}
for pid in sys.argv[1:]:
    c=CAT[pid]; f=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/questoes.json"; qs=json.load(open(f))
    g=c["gabarito_ids"].split()[0]; gu=gab_uerj.le(R+"/"+CAT[g]["caminho"])
    langn=collections.defaultdict(int)
    for x in qs:
        if (x["numero"],"espanhol") in gu:
            if x.get("idioma"): continue
            i=langn[x["numero"]]; langn[x["numero"]]+=1
            if i>=3: print(pid,"número repetido demais",x["numero"]); continue
            L=ORDEM[i]; x["idioma"]=L; x["id"]=f"{pid}-Q{x['numero']:03d}-{SUF[L]}"
    for x in qs:
        o=gu.get((x["numero"],x.get("idioma")))
        if o is not None and (x.get("idioma") or pid in TODAS or (x.get("gabarito") is None and not x.get("anulada"))):   # TODAS: a extração leu o gabarito errado (P8599: o Drive só tinha o do 1º exame)
            x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada"); x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
        if x.get("idioma")=="francês": fora[x["id"]]="francês não é aceito no banco (decisão do Matheus): fica fora"
    json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1)
    print(pid,len(qs),collections.Counter(x.get("idioma") for x in qs))
json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1)

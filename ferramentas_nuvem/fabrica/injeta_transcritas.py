#!/usr/bin/env python3
# Questao que o extrator nao achou (numero ilegivel, pagina escaneada...) transcrita lendo a imagem da pagina.
# _banco/transcricoes/<PID>.json -> "_novas": {"5": {"modelo": 4, "enunciado": "...", "alternativas": {"A": "..",..}, "fontes": [], "apos_alternativas": "",
#                                               "imagens": [{"id": 1, "arquivo": "img/Q005_img1.png"}]  (recortes feitos com recorta.py), "nota": "..."}}
# "modelo" = numero de uma questao vizinha ja extraida (copia area, textos-base, idioma, edicao...). O gabarito vem do PDF oficial (gab_upe).
# Roda depois do extrator (roda_lote.py chama); idempotente: troca a questao se ja existir.
import json,os,re,sys,copy,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
def run(pid):
    tp=f"{R}/_banco/transcricoes/{pid}.json"
    if not os.path.exists(tp): return 0
    T=json.load(open(tp)).get("_novas") or {}
    if not T: return 0
    c=CAT[pid]; pasta=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"; qs=json.load(open(pasta+"/questoes.json"))
    import gab_upe
    g=gab_upe.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    n=0
    for num,t in T.items():
        num=int(num); idi=t.get("idioma")
        mod=[q for q in qs if q["numero"]==t.get("modelo") and q.get("idioma")==idi] or [q for q in qs if q["numero"]==t.get("modelo")]
        q=copy.deepcopy(mod[0]); suf={"inglês":"-ING","espanhol":"-ESP",None:""}[idi]
        o=g.get((num,idi)) or g.get((num,None))
        q.update(id=f"{pid}-Q{num:03d}"+suf,numero=num,idioma=idi,enunciado=t["enunciado"],fontes=t.get("fontes",[]),
                 alternativas=[{"letra":k,"texto":v} for k,v in sorted(t["alternativas"].items())],apos_alternativas=t.get("apos_alternativas",""),
                 imagens=[dict(i,pagina=i.get("pagina"),bbox=i.get("bbox")) for i in t.get("imagens",[])],gabarito=None if o in (None,"anulada") else o,anulada=(o=="anulada"),alertas=["ajuste à mão: "+t.get("nota","transcrita lendo a imagem da página")],
                 status_revisao="transcrita à mão",recortes=[])
        if "paginas" in t: q["paginas"]=t["paginas"]
        qs=[x for x in qs if not (x["numero"]==num and x.get("idioma")==idi)]+[q]; n+=1
    qs.sort(key=lambda x:(x["numero"],x.get("idioma") or ""))
    json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1); return n
if __name__=="__main__":
    for p in sys.argv[1:]: print(p,run(p),"questão(ões) injetada(s)")

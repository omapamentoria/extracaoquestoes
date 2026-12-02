# ajudante compartilhado dos scripts <PID>_ajustes.py (mutirao URCA): monta correcoes_parciais_urca/<PID>.json e valida simulando corr._aplica_q
import json,re,sys,os,copy
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem")
import corr as C
class Lote:
    def __init__(s,pid): s.pid=pid; s.d={}; s.out=f"{R}/ferramentas_nuvem/fabrica/correcoes_parciais_urca/{pid}.json"
    def e(s,n,motivo,st=None,full=None,alts=None,apos=None,texto=None,rmimg=None,extra=None):
        k=f"{s.pid}-Q{n:03d}"; x={"motivo":motivo}
        if full is not None: x["statement_sub"]=[["(?s)\\A.*\\Z",full]]
        if st: x.setdefault("statement_sub",[]).extend([[re.escape(a),b] for a,b in st])
        if alts: x["alternativas"]=alts
        if apos is not None: x["apos_alternativas"]=apos
        if texto: x["texto_sub"]=texto
        if rmimg: x["remove_imagens"]=rmimg
        if extra: x.update(extra)
        s.d[k]=x
    def fora(s,n,motivo): s.d.setdefault("_fora",{})[f"{s.pid}-Q{n:03d}"]=motivo
    def grava(s):
        # valida: toda pendente tem entrada; simula aplicacao
        import glob
        pend=sorted(os.path.basename(f)[:-5] for f in glob.glob(f"{R}/_banco/pendentes/urca/{s.pid}-Q*.json"))
        faltam=[p for p in pend if p not in s.d and p not in s.d.get("_fora",{})]
        for k,x in s.d.items():
            if k.startswith("_"): continue
            f=f"{R}/_banco/pendentes/urca/{k}.json"
            if not os.path.exists(f): continue
            p=json.load(open(f)); r={"origem_texto":k,"statement":p["statement"],"alternativas":copy.deepcopy(p["alternativas"]),"apos_alternativas":p.get("apos_alternativas",""),"imagens_src":list(p.get("imagens") or []),"fontes":[]}
            C._aplica_q(r,{k:x})
            if "(cid:" in r["statement"]+"".join(a["texto"] for a in r["alternativas"]): print("AVISO cid restante",k)
        os.makedirs(os.path.dirname(s.out),exist_ok=True)
        json.dump(s.d,open(s.out,"w"),ensure_ascii=False,indent=1)
        print(s.pid,"entradas",len([k for k in s.d if not k.startswith('_')]),"fora",len(s.d.get("_fora",{})),"pendentes sem entrada:",faltam)

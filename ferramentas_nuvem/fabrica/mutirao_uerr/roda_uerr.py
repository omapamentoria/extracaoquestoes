#!/usr/bin/env python3
# Roda o roda_lote.py para a UERR sem mexer nele: leitor de gabarito gab_uerr (A grava, B confere) e idioma das questoes 10-18
# (2022, 2023-1 e 2024-1: 1o bloco do caderno = ingles, 2o bloco = espanhol; ids ...-ING / ...-ESP).
# Uso: ID_BASE=1470000 PARTE=103 python3 roda_uerr.py --lote uerr --banco <clone> --paralelo 3 PID...
import sys,runpy,os,json,re
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_uerr,gab_enem,gab_generico,injeta_transcritas
from catalogo import CAT
def _uerr(p): return "/UERR/" in p
_a=gab_enem.le; _b=gab_generico.le
gab_enem.le=lambda p,c=None,*a,**k: gab_uerr.le(p) if _uerr(p) else _a(p,c,*a,**k)
gab_generico.le=lambda p,c=None,*a,**k: gab_uerr.le_b(p) if _uerr(p) else _b(p,c,*a,**k)
_run=injeta_transcritas.run
BLOCO_IDIOMA={"P8683","P8681","P8677"}   # provas com ingles (1o bloco) e espanhol (2o bloco) nas questoes 10-18
def run(pid):
    c=CAT[pid]
    if c.get("vestibular")!="UERR": return _run(pid)
    qp=f"{R}/_banco/questoes/UERR/{c['ano']}/{pid}/questoes.json"; qs=json.load(open(qp))
    if pid in BLOCO_IDIOMA:
        vis={}
        for x in qs:
            n=x["numero"]
            if 10<=n<=18 and not x.get("idioma"):
                k=vis.get(n,0); vis[n]=k+1
                x["idioma"]=["inglês","espanhol"][k]; x["id"]=re.sub(r"(-ING|-ESP)?$","-ING" if k==0 else "-ESP",x["id"])
        json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    r=_run(pid)
    gp=R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"]
    g=gab_uerr.le(gp)
    if g!=gab_uerr.le_b(gp): return r
    qs=json.load(open(qp))
    for x in qs:
        o=g.get((x["numero"],x.get("idioma"))) or g.get((x["numero"],None))
        if o is not None:
            x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
            x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
    json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    return r
injeta_transcritas.run=run
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/roda_lote.py"
runpy.run_path(R+"/ferramentas_nuvem/fabrica/roda_lote.py",run_name="__main__")

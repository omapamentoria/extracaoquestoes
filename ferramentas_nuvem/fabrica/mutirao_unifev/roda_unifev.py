#!/usr/bin/env python3
# Roda o roda_lote.py para a UNIFEV: leitor gab_unifev (A grava, B confere); 2025: tira as 8 dissertativas (numeros 1-8).
# Uso: ID_BASE=1490000 PARTE=104 python3 roda_unifev.py --lote unifev --banco <clone> --paralelo 2 P7435 P7437
import sys,runpy,json
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_unifev,gab_enem,gab_generico,injeta_transcritas
from catalogo import CAT
_a=gab_enem.le; _b=gab_generico.le
gab_enem.le=lambda p,c=None,*a,**k: gab_unifev.le(p) if "/Unifev/" in p else _a(p,c,*a,**k)
gab_generico.le=lambda p,c=None,*a,**k: gab_unifev.le_b(p) if "/Unifev/" in p else _b(p,c,*a,**k)
_run=injeta_transcritas.run
def run(pid):
    c=CAT[pid]
    if c.get("vestibular")!="UNIFEV": return _run(pid)
    qp=f"{R}/_banco/questoes/UNIFEV/{c['ano']}/{pid}/questoes.json"; qs=json.load(open(qp))
    if c["ano"]=="2025": qs=[x for x in qs if x["numero"]>=9]
    json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    r=_run(pid)
    g=gab_unifev.le(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"])
    if g!=gab_unifev.le_b(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"]): return r
    qs=json.load(open(qp))
    for x in qs:
        o=g.get((x["numero"],None))
        if o is not None:
            x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
            x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
    json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    return r
injeta_transcritas.run=run
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/roda_lote.py"
runpy.run_path(sys.argv[0],run_name="__main__")

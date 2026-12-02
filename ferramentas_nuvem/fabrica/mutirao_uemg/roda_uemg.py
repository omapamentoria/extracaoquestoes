#!/usr/bin/env python3
# Roda o roda_lote.py para a UEMG sem mexer nele: liga o leitor gab_uemg (leitura A grava, leitura B pdfplumber confere).
# Uso: ID_BASE=1310000 PARTE=95 python3 roda_uemg.py --lote uemg --banco <clone> --paralelo 3 PID...
import sys,runpy,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_uemg,gab_upe,gab_enem,gab_generico,injeta_transcritas
from catalogo import CAT
def _uemg(p): return "/UEMG/" in p
for m in (gab_upe,gab_enem,gab_generico):   # leitor independente (B) no lugar dos genericos, so para arquivos da UEMG
    _o=m.le
    m.le=(lambda o: (lambda p,c=None,*a,**k: gab_uemg.le_b(p) if _uemg(p) else o(p,c,*a,**k)))(_o)
_run=injeta_transcritas.run
def run(pid):
    import json
    c=CAT[pid]
    tp=f"{R}/_banco/transcricoes/{pid}.json"
    if c.get("vestibular")=="UEMG" and os.path.exists(tp):
        J=json.load(open(tp)); f_=J.get("_uemg_faixa")
        if f_ and any(isinstance(v,dict) and v.get("idioma") for v in (J.get("_novas") or {}).values()):   # o extrator le so uma das lingua(s) sem marcar o idioma: sai, entram as transcritas
            qp=f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}/questoes.json"; qs=json.load(open(qp))
            qs=[x for x in qs if not (f_[0]<=x["numero"]<=f_[1] and not x.get("idioma"))]; json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    r=_run(pid)
    if c.get("vestibular")=="UEMG":
        import json
        g_id=(c.get("gabarito_ids") or "").split()
        if not g_id: return r
        f=R+"/"+CAT[g_id[0]]["caminho"]
        try: a=gab_uemg.le(f); b=gab_uemg.le_b(f)
        except SystemExit: return r
        if a!=b: return r   # leituras diferentes: nao grava (a prova fica vermelha)
        pasta=f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}"; qs=json.load(open(pasta+"/questoes.json"))
        for x in qs:
            if x.get("idioma") in ("inglês","espanhol") and not x.get("area"): x["area"]="Língua Estrangeira"
            o=a.get((x["numero"],x.get("idioma"))) or a.get((x["numero"],None))
            if o is not None:
                x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
        json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1)
    return r
injeta_transcritas.run=run
import subprocess as _sp
_sr=_sp.run
def _run2(cmd,*a,**k):   # verifica_lote.py com o leitor da UEMG
    if isinstance(cmd,list) and len(cmd)>1 and str(cmd[1]).endswith("/verifica_lote.py"): cmd=[cmd[0],os.path.dirname(os.path.abspath(__file__))+"/verifica_uemg.py"]+cmd[2:]
    return _sr(cmd,*a,**k)
_sp.run=_run2
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/roda_lote.py"
runpy.run_path(sys.argv[0],run_name="__main__")

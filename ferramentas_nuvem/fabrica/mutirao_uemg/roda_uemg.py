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
    if c.get("vestibular")=="UEMG":   # linha partida no meio da frase ("\n\n" no lugar do espaco): junta quando a de cima e longa, nao fecha frase e a de baixo comeca minuscula
        import re
        def _j(t):
            if not t: return t
            out=[]
            for p_ in t.split("\n\n"):
                if out and len(out[-1].split("\n")[-1])>=60 and not re.search(r"[.:;!?”\")»…\]>}|]$",out[-1].rstrip()) and re.match(r"[a-zà-ú]",p_) and not out[-1].endswith("  "): out[-1]=out[-1].rstrip()+" "+p_
                else: out.append(p_)
            return "\n\n".join(out)
        qp=f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}/questoes.json"
        if os.path.exists(qp):
            qs_=json.load(open(qp))
            for x in qs_:
                x["enunciado"]=_j(x.get("enunciado")); x["apos_alternativas"]=_j(x.get("apos_alternativas"))
                for a_ in x.get("alternativas",[]): a_["texto"]=_j(a_["texto"])
            json.dump(qs_,open(qp,"w"),ensure_ascii=False,indent=1)
    if pid=="P8519":   # 2026: as questoes 7-12 aparecem duas vezes (primeiro espanhol, depois ingles) sem marca de idioma
        qp_=f"{R}/_banco/questoes/UEMG/2026/{pid}/questoes.json"; qs_=json.load(open(qp_)); vis={}
        for x in qs_:
            if 7<=x["numero"]<=12 and not x.get("idioma"):
                k=vis.get(x["numero"],0); vis[x["numero"]]=k+1; x["idioma"]=["espanhol","inglês"][k]; x["id"]=f"{pid}-Q{x['numero']:03d}-"+("ESP","ING")[k]
        import re as _re
        for x in qs_: x["enunciado"]=_re.sub(r"^\.?\*\*\s*","",x["enunciado"]) if x["enunciado"].startswith((".**","**.")) else x["enunciado"]   # sobra do cabecalho "Questão NN." do 2026
        json.dump(qs_,open(qp_,"w"),ensure_ascii=False,indent=1)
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

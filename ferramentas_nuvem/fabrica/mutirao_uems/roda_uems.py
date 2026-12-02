#!/usr/bin/env python3
# Roda o roda_lote.py para a UEMS sem mexer nele: leitor de gabarito gab_uems (A grava, B confere), idioma das questoes 1-5
# (1o bloco do caderno = espanhol, o ingles entra por transcricao em _banco/transcricoes/<PID>.json "_novas") e limpeza do 2022
# (itens 1-9 das instrucoes da capa lidos como questoes).
# Uso: ID_BASE=1450000 PARTE=102 python3 roda_uems.py --lote uems --banco <clone> --paralelo 3 PID...
import sys,runpy,os,json,re
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_uems,gab_upe,gab_enem,gab_generico,injeta_transcritas
from catalogo import CAT
def _uems(p): return "/UEMS/" in p
_a=gab_enem.le; _b=gab_generico.le
gab_enem.le=lambda p,c=None,*a,**k: gab_uems.le(p) if _uems(p) else _a(p,c,*a,**k)
gab_generico.le=lambda p,c=None,*a,**k: gab_uems.le_b(p) if _uems(p) else _b(p,c,*a,**k)
_run=injeta_transcritas.run
INSTR=("Leia atentamente as instruções","Para fazer esta prova","Ao receber autorização","Verifique, no cartão","As questões objetivas contêm","Não faça rasuras","Procure responder","Durante a prova, não se admite","É expressamente proibido")
def run(pid):
    c=CAT[pid]
    if c.get("vestibular")!="UEMS": return _run(pid)
    qp=f"{R}/_banco/questoes/UEMS/{c['ano']}/{pid}/questoes.json"; qs=json.load(open(qp))
    qs=[x for x in qs if not (x["numero"]<=9 and x["enunciado"].lstrip("*# \n").startswith(INSTR))]   # 2022: instrucoes da capa
    for x in qs:   # Q1-5: o 1o bloco do caderno (extraido) e o espanhol, salvo se _novas trouxer o espanhol transcrito
        if x["numero"]<=5 and not x.get("idioma") and x["enunciado"] is not None:
            tp=f"{R}/_banco/transcricoes/{pid}.json"; T=(json.load(open(tp)).get("_novas") or {}) if os.path.exists(tp) else {}
            if not any(isinstance(v,dict) and v.get("idioma")=="espanhol" and int(str(k).split("-")[0])==x["numero"] for k,v in T.items()) and not (c["ano"]=="2022" and False):
                x["idioma"]="espanhol"; x["id"]=re.sub(r"(-ESP)?$","-ESP",x["id"])
    json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    r=_run(pid)
    g=gab_uems.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    if g!=gab_uems.le_b(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"]): return r
    qs=json.load(open(qp))
    for x in qs:   # area pela numeracao fixa da UEMS (1-15 linguagens, 16-30 matematica, 31-45 natureza, 46-60 humanas)
        n=x["numero"]; x["area"]="LINGUAGENS, CÓDIGOS E SUAS TECNOLOGIAS" if n<=15 else "MATEMÁTICA E SUAS TECNOLOGIAS" if n<=30 else "CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS" if n<=45 else "CIÊNCIAS HUMANAS E SUAS TECNOLOGIAS"
        o=g.get((x["numero"],x.get("idioma"))) or g.get((x["numero"],None))
        if o is not None:
            x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
            x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
    json.dump(qs,open(qp,"w"),ensure_ascii=False,indent=1)
    return r
injeta_transcritas.run=run
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/roda_lote.py"
runpy.run_path(R+"/ferramentas_nuvem/fabrica/roda_lote.py",run_name="__main__")

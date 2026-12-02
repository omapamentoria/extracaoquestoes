#!/usr/bin/env python3
# UNITINS (lote unitins_a): questoes de texto puro que o extrator montou errado (alternativas perdidas, frase final no outro bloco, texto de outra questao
# colado depois da E). Releitura coluna por coluna (_leitor.py) e troca do enunciado/alternativas inteiros por correcao. Roda depois de 22_faixas.py.
import sys,os,json,re
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unitins']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
import mutirao_util as U
from _leitor import *
L="unitins_a"; ANO={"P9659":2021,"P9661":2022,"P9665":2022,"P9667":2023}
BL={}
def rebuild(pid,n,troca=(),pre="",fontes=None,motivo="relida coluna por coluna do PDF (o extrator perdeu alternativas ou misturou texto de outra questão)"):
    if pid not in BL: BL[pid]=blocos(pid)
    ls,_=corta_base(BL[pid][n]); r=monta(ls); st=r["statement"]
    for a,b in troca:
        assert st.count(a)==1,(pid,n,a,st.count(a)); st=st.replace(a,b)
    assert len(r["alternativas"])==5,(pid,n,len(r["alternativas"]))
    o=f"{pid}-Q{n:03d}"; q=[x for x in json.load(open(f"{R}/_banco/questoes/UNITINS/{ANO[pid]}/{pid}/questoes.json")) if x["id"]==o][0]
    from _banners import banner
    real=[i["id"] for i in q["imagens"] if not banner(i["bbox"],f"{R}/_banco/questoes/UNITINS/{ANO[pid]}/{pid}/"+i["arquivo"])]
    assert not real,(o,"tem figura de verdade",real)
    c=U._carrega(L); e=c.get(o,{}); e.pop("alt_sub",None); e.pop("statement_sub",None)
    e["statement_sub"]=[["(?s)\\A.*\\Z",pre+st]]; e["alternativas_lista"]=[[l,t] for l,t in r["alternativas"]]; e["apos_alternativas"]=""
    e["remove_imagens"]=[i["id"] for i in q["imagens"]]; e["fontes"]=fontes if fontes is not None else r["fontes"]
    e["motivo"]=motivo; c[o]=e; U._grava(L,c)
def so_apos(o,motivo):
    c=U._carrega(L); e=c.get(o,{}); e["apos_alternativas"]=""; e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo; c[o]=e; U._grava(L,c)
rebuild("P9659",19)
rebuild("P9659",27)
rebuild("P9661",16)
rebuild("P9665",16)
rebuild("P9667",11,troca=[("H MrO e o HMç podem\n\n{{fonte:1}}\n\nser chamadas","H<sub>2</sub>MrO<sub>3</sub> e o HMç podem ser chamadas")],fontes=[],motivo="relida coluna por coluna (o extrator só achou a alternativa A); fórmulas H2MrO3 e HMç conferidas")
rebuild("P9667",25)
rebuild("P9667",26)
so_apos("P9661-Q015","texto depois das alternativas era a questão 16 (A–E da 16); a 16 foi refeita à parte")
so_apos("P9665-Q015","texto depois das alternativas era a questão 16; a 16 foi refeita à parte")
so_apos("P9667-Q010","texto depois das alternativas era a questão 11 (alternativas B–E); a 11 foi refeita à parte")

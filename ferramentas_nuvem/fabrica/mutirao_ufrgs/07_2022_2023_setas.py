# UFRGS 2022/2023: seta de reacao (U+F0E0, fonte de simbolos) -> "→" em todas as questoes das provas; conferido nos recortes (2022 dia 2 Q42/Q45; 2023 dia 2 Q34/Q40/Q43).
import sys,json,glob; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
for pid,ns in (("P9159",(42,45)),("P9161",(34,40,43))):
    qf,qs,por=prova(pid)
    for q in qs:
        q["enunciado"]=q["enunciado"].replace("","→"); q["apos_alternativas"]=(q.get("apos_alternativas") or "").replace("","→")
        for a in q["alternativas"]: a["texto"]=a["texto"].replace("","→")
    for n in ns: motivo(pid,n,"seta de reação (caractere de fonte de símbolos) trocada por → e conferida no recorte da página (UFRGS/07)")
    salva(qf,qs)
motivo("P9159",54,"tabela conferida com o recorte da página (UFRGS/07)")

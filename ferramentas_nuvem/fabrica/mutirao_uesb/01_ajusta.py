#!/usr/bin/env python3
# UESB: ajustes nas questoes extraidas (rodar DEPOIS de 06_extrair.py e ANTES de roda_lote.py; idempotente: refaz a partir de questoes.orig.json).
#  1. tira "**" sem par (negrito que o extrator abriu/fechou fora do lugar)
#  2. textos-base: tira titulo "Lingua Estrangeira - ...", junta linhas partidas, liga o texto em ingles a TODAS as questoes da faixa, descarta
#     o texto em frances (nao aceito) que o extrator ligou a uma questao de Matematica
#  3. inclui a Lingua Estrangeira - ESPANHOL (16-25), que o extrator nao guarda: lida direto do PDF (espanhol.py), ids ...-ESP, idioma "espanhol"
#     (o ingles vira ...-ING pelo _banco/transcricoes/<PID>.json "_idioma"). Frances fica fora (decisao do Matheus: nao aceito).
import sys,os,re,json,glob,copy,shutil
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_uesb"]
from catalogo import CAT
import espanhol
CFG={
 "P99506":{"esp":(13,15),"ing":"P99506-T2","ing_faixa":(16,25),"descarta":["P99506-T3"]},
 "P99503":{"esp":(14,18),"ing_tb":{"P99503-T2":(21,22),"P99503-T3":(23,24)},"descarta":["P99503-T1","P99503-T4"]},
}
def pasta(pid): return glob.glob(f"{R}/_banco/questoes/UESB/*/{pid}")[0]
def sem_negrito_solto(t):
    return t.replace("**","") if t and t.count("**")%2 else t
def junta_linhas(t):
    # linha partida no meio da frase (\n\n no lugar do espaco): junta quando a de cima nao fecha frase e a de baixo comeca em minuscula
    return re.sub(r"(?<=[^\n.!?:;”\")\]>}|*_ ])\n\n(?=[a-zà-ú])"," ",t or "")
def titulo_junto(t):
    # "**A day in the life of (almost) every vending**\n\n**machine in the world**" -> uma linha
    return re.sub(r"\*\*\n\n\*\*"," ",t)
def run(pid):
    c=CFG.get(pid,{}); d=pasta(pid)
    for f in ("questoes","textos_base"):
        if not os.path.exists(f"{d}/{f}.orig.json"): shutil.copy(f"{d}/{f}.json",f"{d}/{f}.orig.json")
    Q=json.load(open(d+"/questoes.orig.json")); T=json.load(open(d+"/textos_base.orig.json"))
    for q in Q:
        q["enunciado"]=sem_negrito_solto(q["enunciado"]); q["apos_alternativas"]=sem_negrito_solto(q.get("apos_alternativas",""))
        for a in q["alternativas"]: a["texto"]=sem_negrito_solto(a["texto"])
    TB={t["id"]:t for t in T}; byn={q["numero"]:q for q in Q}
    for tid in c.get("descarta",[]):
        for qid in TB[tid]["questoes"]:
            for q in Q:
                if q["id"]==qid: q["textos_base_ids"]=[x for x in q["textos_base_ids"] if x!=tid]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
        del TB[tid]
    def liga(tid,a,b):
        t=TB[tid]; t["questoes"]=[q["id"] for q in Q if a<=q["numero"]<=b]; t["faixa_questoes"]=[a,b]
        for q in Q:
            if a<=q["numero"]<=b:
                if tid not in q["textos_base_ids"]: q["textos_base_ids"]=[tid]+q["textos_base_ids"]
                q["texto_base_id"]=q["textos_base_ids"][0]
    if c.get("ing"):
        t=TB[c["ing"]]; t["texto"]=re.sub(r"^\*\*Língua Estrangeira – Inglês\*\*\s*","",t["texto"]); liga(c["ing"],*c["ing_faixa"])
    for tid,(a,b) in c.get("ing_tb",{}).items(): liga(tid,a,b)
    for t in TB.values():
        t["texto"]=re.sub(r"\\\(\\frac\{fiery\}\{man\}\\\)","fiery man",junta_linhas(titulo_junto(sem_negrito_solto(t["texto"]))))   # "fiery man" lido como fracao pelo extrator (conferido no recorte)
    # espanhol
    if c.get("esp"):
        r=espanhol.le(R+"/"+CAT[pid]["caminho"],c["esp"][0],c["esp"][1])
        textos=r["textos"]; assert len(r["questoes"])==10 and sorted(r["questoes"])==list(range(16,26)),sorted(r["questoes"])
        faixas=[(16,21),(22,25)] if len(textos)==2 else [(16,25)]
        novos=[]
        for k,(tx,(a,b)) in enumerate(zip(textos,faixas),1):
            tid=f"{pid}-TESP{k}"; txt=junta_linhas(tx["texto"].replace("\n\n","\n\n"))
            TB[tid]={"id":tid,"texto":txt,"fontes":[],"imagens":[],"alertas":["ajuste à mão: texto em espanhol lido do PDF por coluna (espanhol.py)"],"paginas":[],"caixas":{},"faixa_questoes":[a,b],"questoes":[f"{pid}-Q{n:03d}-ESP" for n in range(a,b+1)],"recortes":[]}
        for n,qq in sorted(r["questoes"].items()):
            m=copy.deepcopy(byn[n]); tid=next(f"{pid}-TESP{k}" for k,(a,b) in enumerate(faixas,1) if a<=n<=b)
            m.update(id=f"{pid}-Q{n:03d}-ESP",idioma="espanhol",enunciado=qq["enunciado"],fontes=[],apos_alternativas="",imagens=[],recortes=[],caixas={},
                     alternativas=[{"letra":k,"texto":v} for k,v in sorted(qq["alternativas"].items())],textos_base_ids=[tid],texto_base_id=tid,gabarito=None,anulada=False,
                     alertas=["ajuste à mão: questão de Língua Estrangeira (Espanhol) lida direto do PDF (espanhol.py); sublinhado = <u>"],status_revisao="transcrita à mão")
            assert len(m["alternativas"])==5,(pid,n)
            novos.append(m)
        Q=[q for q in Q if not (q["id"].endswith("-ESP"))]+novos
        Q.sort(key=lambda q:(q["numero"],q.get("idioma") or ""))
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(list(TB.values()),open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,len(Q),"questões;",len(TB),"textos-base")
if __name__=="__main__":
    for pid in sys.argv[1:]: run(pid)

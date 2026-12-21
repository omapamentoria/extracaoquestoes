#!/usr/bin/env python3
# FPS: textos-base que o extrator ligou so a 1a questao da faixa (ou que a capa/pag. 2 escondia, caso do Text 1 em ingles): liga as questoes certas.
# Rodar DEPOIS do 01_prepara.py e ANTES do roda_lote.py. Idempotente. Textos lidos no recorte da pagina em textos/<PID>_T0.md.
import json,os,sys
R="/home/user/extracaoquestoes"; D=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
# pid: lista de (arquivo do texto, faixa de questoes, pagina)  ;  LIGA: pid: {texto-base existente: faixa}
NOVOS={"P13707":[("P13707_T9.md",range(29,32),11)],"P13621":[("P13621_T0.md",range(1,10),2)],"P13627":[("P13627_T0.md",range(1,5),2)],"P13633":[("P13633_T0.md",range(1,8),2)],"P13639":[("P13639_T0.md",range(1,9),2)],"P13657":[("P13657_T12.md",range(12,14),4),("P13657_T16.md",range(16,18),5)],"P13615":[("P13615_T0.md",range(1,7),2)],"P13609":[("P13609_T0.md",range(1,4),2)],"P13603":[("P13603_T0.md",range(1,4),2)]}
LIGA={"P13713":{"P13713-T9":range(25,29),"P13713-T10":range(29,32)},"P13717":{"P13717-T8":range(15,18),"P13717-T9":range(18,21)},"P13707":{"P13707-T8":range(25,29)},"P13709":{"P13709-T1":range(1,3)},"P13711":{"P13711-T8":range(15,18),"P13711-T9":range(18,21)},"P13701":{"P13701-T9":range(25,28),"P13701-T10":range(28,31),"P13701-T11":range(31,33)},"P13705":{"P13705-T1":range(1,6),"P13705-T2":range(7,9),"P13705-T3":range(9,11),"P13705-T6":range(15,19),"P13705-T7":range(19,21)},"P13637":{"P13637-T1":range(1,6),"P13637-T2":range(6,10)},"P13631":{"P13631-T1":range(1,6),"P13631-T2":range(7,10),"P13631-T3":range(10,12),"P13631-T6":range(14,15)},"P13647":{"P13647-T1":range(1,3)},"P13625":{"P13625-T2":range(6,11)},"P13613":{"P13613-T1":range(1,6),"P13613-T2":range(6,10),"P13613-T3":range(10,12)},"P13601":{"P13601-T1":range(1,7),"P13601-T2":range(7,11)},"P13607":{"P13607-T1":range(1,8),"P13607-T2":range(8,13),"P13607-T7":range(28,30)},"P13665":{"P13665-T1":range(2,4),"P13665-T9":range(25,28),"P13665-T10":range(28,31)},"P13627":{"P13627-T1":range(5,10)},"P13633":{"P13633-T1":range(8,11)},"P13617":{"P13617-T1":range(1,6)},"P13611":{"P13611-T2":range(8,11),"P13611-T4":range(19,21)},"P13639":{"P13639-T1":range(9,11)},"P13641":{"P13641-T2":range(6,10)},"P13629":{"P13629-T2":range(6,11)},"P13657":{"P13657-T5":range(19,21)},"P13615":{"P13615-T1":range(7,11)},"P13609":{"P13609-T1":range(4,7),"P13609-T2":range(7,10)},"P13603":{"P13603-T1":range(4,7),"P13603-T2":range(7,10)},
      "P13619":{"P13619-T1":range(1,5),"P13619-T2":range(5,10),"P13619-T3":range(10,12)},
      "P13623":{"P13623-T1":range(1,5),"P13623-T2":range(5,10),"P13623-T3":range(10,12)}}
STRIPIMG={"P13613":["P13613-T7"],"P13647":["P13647-T1"]}   # faixa "INGLÊS / FPS" (imagem de cabeçalho de página) que entrou no começo do texto-base
DROPTB={"P13703":["P13703-T1"],"P13625":["P13625-T9"],"P13647":["P13647-T4","P13647-T12","P13647-T16","P13647-T17"]}   # texto-base de lixo (so simbolos soltos) preso a uma questao
IMGMOVE={"P13707":{(31,1):("P13707-T9","Answer question 32 according to TEXT 10.\n\n**TEXT 10**\n\n")}}   # imagem presa a questao errada -> texto-base (inicio do texto)
UNLINK={"P13701":{"P13701-T9":[24]}}   # texto-base preso por engano a uma questao que nao e dele
MOVE={"P13633":{"P13633-T2":33}}   # texto-base preso na questao errada (credito da figura da Q33 estava na Q34)
REPL={"P13631-T6":[("\n\n**TEXTO 7**",""),("**TEXTO 7**","")],"P13607-T7":[("igual ao\n\nconsumo","igual ao consumo"),("no sangue\n\nvenoso","no sangue venoso"),("ml por\n\nminuto","ml por minuto"),("com\n\na frequência","com a frequência")],"P13627-T1":[("Accessed\n\n14 Sept.","Accessed 14 Sept.")],"P13633-T1":[("lifting-\n\nweights","lifting-weights")],"P13611-T4":[("igual ao\n\nconsumo","igual ao consumo"),("sangue\n\narterial","sangue arterial"),("sangue\n\nvenoso","sangue venoso"),("por\n\nminuto","por minuto"),("com\n\na frequência","com a frequência")]}
for pid in sorted(set(NOVOS)|set(LIGA)|set(MOVE)|set(DROPTB)|set(UNLINK)|set(IMGMOVE)):
    c=CAT[pid]; d=f"{R}/_banco/questoes/FPS/{c['ano']}/{pid}"
    if not os.path.exists(d+"/questoes.json"): continue   # prova nao preparada nesta rodada
    Q=json.load(open(d+"/questoes.json")); T=json.load(open(d+"/textos_base.json")); por={q["numero"]:q for q in Q}
    for arq,fx,pg in NOVOS.get(pid,[]):
        tid=f"{pid}-TI{min(fx)}"
        if any(t["id"]==tid for t in T): continue
        T.append({"id":tid,"texto":open(f"{D}/textos/{arq}").read().strip(),"fontes":[],"imagens":[],"alertas":[],"paginas":[pg],"caixas":{},"faixa_questoes":[min(fx),max(fx)],"questoes":[por[n]["id"] for n in fx],"recortes":[]})
        for n in fx: por[n]["textos_base_ids"]=list(dict.fromkeys((por[n].get("textos_base_ids") or [])+[tid])); por[n]["texto_base_id"]=por[n]["textos_base_ids"][0]
    for tid,fx in LIGA.get(pid,{}).items():
        t=[t for t in T if t["id"]==tid][0]; t["faixa_questoes"]=[min(fx),max(fx)]
        t["texto"]=t["texto"].replace("&\n\nsrc=","&src=")
        for a_,b_ in REPL.get(tid,[]): t["texto"]=t["texto"].replace(a_,b_)
        for n in fx:
            if por[n]["id"] not in t["questoes"]: t["questoes"].append(por[n]["id"])
            por[n]["textos_base_ids"]=list(dict.fromkeys((por[n].get("textos_base_ids") or [])+[tid])); por[n]["texto_base_id"]=por[n]["textos_base_ids"][0]
    import re as _re
    for tid in STRIPIMG.get(pid,[]):
        t=[t for t in T if t["id"]==tid][0]
        m=_re.match(r"\s*\{\{img:(\d+)\}\}\s*",t["texto"])
        if m: t["texto"]=t["texto"][m.end():]; t["imagens"]=[i for i in t.get("imagens",[]) if str(i["id"])!=m.group(1)]
    for tid in DROPTB.get(pid,[]):
        T=[t for t in T if t["id"]!=tid]
        for q in Q: q["textos_base_ids"]=[b for b in (q.get("textos_base_ids") or []) if b!=tid]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
    for (n,iid),(tid,cab) in IMGMOVE.get(pid,{}).items():
        import shutil as _sh
        q=por[n]; im=[i for i in q["imagens"] if i["id"]==iid]
        if not im: continue
        im=im[0]; q["imagens"]=[i for i in q["imagens"] if i["id"]!=iid]
        t=[t for t in T if t["id"]==tid][0]
        if "{{img:1}}" in t["texto"]: continue
        _sh.copy(f"{d}/{im['arquivo']}",f"{d}/img/{tid.split('-')[-1]}_img1.png")
        t["imagens"]=[dict(im,id=1,arquivo=f"img/{tid.split('-')[-1]}_img1.png")]; t["texto"]=cab+"{{img:1}}\n\n"+t["texto"]
    for tid,ns in UNLINK.get(pid,{}).items():
        t=[t for t in T if t["id"]==tid][0]
        for n in ns:
            q=por[n]; q["textos_base_ids"]=[x for x in (q.get("textos_base_ids") or []) if x!=tid]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
            t["questoes"]=[x for x in t["questoes"] if x!=q["id"]]
    for tid,n in MOVE.get(pid,{}).items():
        t=[t for t in T if t["id"]==tid][0]
        for q in Q:
            if tid in (q.get("textos_base_ids") or []):
                q["textos_base_ids"]=[x for x in q["textos_base_ids"] if x!=tid]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
        t["questoes"]=[por[n]["id"]]; t["faixa_questoes"]=[n,n]; por[n]["textos_base_ids"]=list(dict.fromkeys((por[n].get("textos_base_ids") or [])+[tid])); por[n]["texto_base_id"]=por[n]["textos_base_ids"][0]
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,"textos-base:",[(t["id"],t["faixa_questoes"]) for t in T])

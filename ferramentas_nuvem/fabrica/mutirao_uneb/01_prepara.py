#!/usr/bin/env python3
# UNEB: ajustes na saida do extrator (idempotente; roda ANTES do roda_lote.py, sem --reextrai).
#  2022 dia 1 (P9504): questoes 16-25 desta prova sao Ingles (idioma + sufixo -ING); o texto-base T3 (Frances/Espanhol, pags 12-16)
#   nao pertence as questoes 26, 27 e 30 (extrator o prendeu a elas): sai.
import json,re
R="/home/user/extracaoquestoes"
def carrega(p): return json.load(open(f"{R}/_banco/questoes/UNEB/{p[0]}/{p[1]}/{p[1]}/questoes.json".replace(f"/{p[1]}/{p[1]}/",f"/{p[1]}/"))),f"{R}/_banco/questoes/UNEB/{p[0]}/{p[1]}"
def p9504():
    d="2022","P9504"; qs,pasta=carrega(d)
    for q in qs:
        if 16<=q["numero"]<=25 and not q.get("idioma"):
            q["idioma"]="inglês"; q["id"]=q["id"]+"-ING"
        if q.get("textos_base_ids")==["P9504-T3"] and q["paginas"] and q["paginas"][0]>=17:
            q["textos_base_ids"]=[]; q["texto_base_id"]=None
    # texto-base repetido em TODAS as questoes do grupo (convencao do banco): Q1-8 = T1 (Carlos Orsi); Q16-25 ingles = T2
    for q in qs:
        if 1<=q["numero"]<=8: q["textos_base_ids"]=["P9504-T1"]; q["texto_base_id"]="P9504-T1"
        if q.get("idioma")=="inglês": q["textos_base_ids"]=["P9504-T2"]; q["texto_base_id"]="P9504-T2"
    json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1)
    tb=json.load(open(pasta+"/textos_base.json"))
    for t in tb:
        if t["id"]=="P9504-T2": t["idioma"]="inglês"
    json.dump(tb,open(pasta+"/textos_base.json","w"),ensure_ascii=False,indent=1)
def espanhol_2022():
    """Espanhol (pags 14-16 da prova 2022 dia 1): o extrator nao enxerga a 2a/3a lingua; roda nas 3 paginas (PID auxiliar P9504E,
    catalogo drive2_uneb_extra.json) e junta as 10 questoes (+ textos-base e a tirinha) em P9504 com idioma espanhol e sufixo -ESP."""
    import os,subprocess,shutil,tempfile
    qs,pasta=carrega(("2022","P9504")); aux=f"{R}/_banco/questoes/UNEB/2022/P9504E"
    if any(q.get("idioma")=="espanhol" for q in qs): return
    if not os.path.exists(aux+"/questoes.json"):
        d=tempfile.mkdtemp(); src=f"{R}/DRIVE NOVO/Públicas/UNEB/2022/UNEB 2022-2 PROVA 1 DIA aplicada em 31-07-22.pdf"; os.makedirs(R+"/_norm",exist_ok=True)
        subprocess.run(["pdfseparate","-f","14","-l","16",src,d+"/p%d.pdf"],check=True)
        subprocess.run(["pdfunite",d+"/p14.pdf",d+"/p15.pdf",d+"/p16.pdf",R+"/_norm/P9504E.pdf"],check=True)
        subprocess.run(["python3",R+"/_banco/codigo/06_extrair.py","P9504E"],cwd=R,check=True,capture_output=True)
    aq=json.load(open(aux+"/questoes.json")); at=json.load(open(aux+"/textos_base.json")); tb=json.load(open(pasta+"/textos_base.json"))
    os.makedirs(pasta+"/img",exist_ok=True); novo={}
    for t in at:
        n="P9504-TE"+t["id"].split("-T")[1]; novo[t["id"]]=n; t["id"]=n; t["idioma"]="espanhol"; t["paginas"]=[p+13 for p in t["paginas"]]
        for im in t.get("imagens") or []:
            nome="img/TE"+os.path.basename(im["arquivo"]); shutil.copy(aux+"/"+im["arquivo"],pasta+"/"+nome); im["arquivo"]=nome; im["pagina"]+=13
        tb.append(t)
    for q in aq:
        q["id"]=f"P9504-Q{q['numero']:03d}-ESP"; q["idioma"]="espanhol"; q["prova_id"]="P9504"; q["paginas"]=[p+13 for p in q["paginas"]]
        q["textos_base_ids"]=[novo[x] for x in q["textos_base_ids"]]; q["texto_base_id"]=q["textos_base_ids"][0] if q["textos_base_ids"] else None
        for im in q.get("imagens") or []:
            nome="img/QE"+os.path.basename(im["arquivo"]); shutil.copy(aux+"/"+im["arquivo"],pasta+"/"+nome); im["arquivo"]=nome; im["pagina"]+=13
        qs.append(q)
    for q in qs:   # espanhol: Q16-21 = TEXTO 1 (A lua e o sono); Q22-25 = TEXTO 2 (tirinha da Mafalda)
        if q.get("idioma")=="espanhol":
            b="P9504-TE1" if q["numero"]<=21 else "P9504-TE2"; q["textos_base_ids"]=[b]; q["texto_base_id"]=b
    json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open(pasta+"/textos_base.json","w"),ensure_ascii=False,indent=1)
def grupos_espanhol():
    qs,pasta=carrega(("2022","P9504"))
    for q in qs:
        if q.get("idioma")=="espanhol":
            b="P9504-TE1" if q["numero"]<=21 else "P9504-TE2"; q["textos_base_ids"]=[b]; q["texto_base_id"]=b
    json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1)
if __name__=="__main__": p9504(); espanhol_2022(); grupos_espanhol(); print("ok")

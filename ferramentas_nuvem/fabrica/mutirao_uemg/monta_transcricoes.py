#!/usr/bin/env python3
# Monta _banco/transcricoes/<PID>.json da UEMG: lingua estrangeira (idiomas.py) + textos-base de portugues/literatura (bases/<PID>.json)
# + questoes extras (extras/<PID>.json: {"_novas": {...}} escritas a mao). Uso: monta_transcricoes.py PID...
import sys,json,os
R="/home/user/extracaoquestoes"; D=R+"/ferramentas_nuvem/fabrica/mutirao_uemg"; sys.path[:0]=[D]
import idiomas,bases
from catalogo import CAT
def crop(pid,pagina,bbox,saida,dpi=170):
    import subprocess
    c=CAT[pid]; pasta=f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}"; os.makedirs(pasta+"/img",exist_ok=True); s=dpi/72
    x0,y0,x1,y1=bbox; base=pasta+"/img/"+saida.replace(".png","")
    subprocess.run(["pdftoppm","-r",str(dpi),"-f",str(pagina),"-l",str(pagina),"-x",str(int(x0*s)),"-y",str(int(y0*s)),"-W",str(int((x1-x0)*s)),"-H",str(int((y1-y0)*s)),"-png","-singlefile",R+"/"+c["caminho"],base],check=True)
    return "img/"+saida
def um(pid):
    spec=json.load(open(f"{D}/bases/{pid}.json")) if os.path.exists(f"{D}/bases/{pid}.json") else {}
    if isinstance(spec,list): spec={"bases":spec}
    extra=spec.get("idiomas",{})
    for idi,gs in extra.items():            # imagem de texto-base de idioma: {"espanhol":{"2":{"imagem":{"pagina":58,"bbox":[...]}}}}
        for g,v in gs.items():
            if "imagem" in v: v["imagens"]=[{"id":1,"arquivo":crop(pid,v["imagem"]["pagina"],v["imagem"]["bbox"],f"idioma_{idi[:3]}_{g}.png")}]
    novas,tb={},{}
    if spec.get("idiomas_auto",True) and (CAT[pid]["ano"] and int(CAT[pid]["ano"])>=2008):
        novas,tb=idiomas.constroi(pid,extra)
    bs=bases.monta(pid,spec.get("bases",[])) if spec.get("bases") else {}
    import re
    c_=CAT[pid]; ext={q["numero"]:q for q in json.load(open(f"{R}/_banco/questoes/UEMG/{c_['ano']}/{pid}/questoes.json")) if not q.get("idioma")}
    nm=lambda t:re.sub(r"\W+","",re.sub(r"\{\{[^}]+\}\}|\*","",t or "").lower())
    for k,v in bs.items():
        ini=nm(v["texto"])[:40]; antes=len(v["questoes"])
        v["questoes"]=[n for n in v["questoes"] if int(n) in ext and ini not in nm(ext[int(n)]["enunciado"])]   # a questao que ja traz o texto no enunciado nao recebe de novo
        if len(v["questoes"])<antes: print("  base",k,": já no enunciado de",antes-len(v["questoes"]),"questão(ões)")
        for g,x in enumerate(spec["bases"]):
            if x["k"]==k and x.get("imagem"):
                v["imagens"]=[{"id":1,"arquivo":crop(pid,x["imagem"]["pagina"],x["imagem"]["bbox"],f"base_{k}.png")}]; v["texto"]+="\n\n{{img:1}}"
        tb["B"+k]=v
    ex=json.load(open(f"{D}/extras/{pid}.json")) if os.path.exists(f"{D}/extras/{pid}.json") else {}
    novas.update(ex.get("_novas",{}))
    out={"_novas":novas,"_tb":tb,"_uemg_faixa":spec.get("faixa_idioma",[49,54] if int(CAT[pid]["ano"])<2022 else [7,12])}
    for k in ("_tb_remove","_sem_tb_num","_liga_tb"):
        if k in spec: out[k]=spec[k]
    os.makedirs(R+"/_banco/transcricoes",exist_ok=True); json.dump(out,open(f"{R}/_banco/transcricoes/{pid}.json","w"),ensure_ascii=False,indent=1)
    print(pid,"novas",len(novas),"tb",len(tb))
if __name__=="__main__":
    for p in sys.argv[1:]: um(p)

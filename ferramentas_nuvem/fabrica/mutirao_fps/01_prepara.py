#!/usr/bin/env python3
# FPS — prepara as questoes extraidas ANTES do roda_lote.py --lote fps (sem --reextrai). Idempotente: parte de _orig/ (copia da extracao crua).
#  1. cabecalho de pagina ("NINGUEM ENSINA SAUDE ASSIM" + logo no canto) e rotulos soltos (CALCULOS, FISICA...) saem dos textos; textos-base que so tinham isso saem da prova
#  2. Grupo I (Outros cursos): Ingles e Espanhol repetem os numeros 17-21. Ingles: ids "-ING", idioma "inglês", textos-base ligados as questoes certas;
#     Espanhol: as 5 questoes estavam DENTRO do texto-base (ligado a Q22); viram questoes "-ESP" com idioma "espanhol"
# Uso: 01_prepara.py [PID ...]   (sem PID = todas as provas FPS do catalogo)
import sys,os,re,json,copy,shutil
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from catalogo import CAT
R="/home/user/extracaoquestoes"
def pasta(pid): c=CAT[pid]; return f"{R}/_banco/questoes/FPS/{c['ano']}/{pid}"
BANNER=re.compile(r"(?mi)^[ \t*]*NINGU[ÉE]M ENSINA SA[ÚU]DE ASSIM[ \t.*]*$")
ROTULO=re.compile(r"(?mi)^[ \t*]*(C[ÁA]LCULOS|F[ÍI]SICA|QU[ÍI]MICA|BIOLOGIA|HIST[ÓO]RIA|GEOGRAFIA|MATEM[ÁA]TICA|INGL[ÊE]S|ESPANHOL)[ \t*]*$")
def logo(im):
    b=im.get("bbox")
    return bool(b) and b[1]<80 and b[0]>420 and (b[2]-b[0])<120 and (b[3]-b[1])<120
def tira_img(x,ids):
    for k in ("enunciado","texto","apos_alternativas"):
        if k in x: x[k]=re.sub(r"\{\{img:(\d+)\}\}",lambda m:"" if int(m.group(1)) in ids else m.group(0),x[k] or "")
    for a in x.get("alternativas",[]): a["texto"]=re.sub(r"\{\{img:(\d+)\}\}",lambda m:"" if int(m.group(1)) in ids else m.group(0),a["texto"])
def limpa(t,rotulos):
    t=BANNER.sub("",t or "")
    if rotulos: t=ROTULO.sub("",t)
    return re.sub(r"\n{3,}","\n\n",t).strip("\n ")
def junk(t):
    s=re.sub(r"\{\{img:\d+\}\}|[*.,;:\-–_\s\d]","",t or "")
    return not s or s.upper() in ("CÁLCULOS","FÍSICA","QUÍMICA","BIOLOGIA","HISTÓRIA","GEOGRAFIA","MATEMÁTICA","INGLÊS","ESPANHOL","CALCULOS","CÁLCULOSFÍSICA","CÁLCULOSQUÍMICA","CÁLCULOSBIOLOGIA")
# ---- Grupo I: textos-base de ingles -> questoes (a numeracao 17-21 repete em espanhol)
EN_MAP={"P13601":{"T5":[17,18,19],"T6":[20,21]},"P13607":{"T4":[17,18,19],"T5":[20,21]},"P13613":{"T7":[17,18,19],"T8":[20,21]},
        "P13619":{"T6":[17,18,19],"T7":[20,21]},"P13625":{"T6":[17,18,19,20,21]},"P13631":{"T8":[17,18,19,20],"T9":[21]},"P13637":{"T5":[17,18,19,20,21]}}
EN_TIRA={"P13613":["T1","T2"],"P13619":["T1","T2","T5"],"P13631":["T1","T2"]}   # textos-base que o extrator ligou por engano (ou so faixa "INGLES") as questoes de ingles
def parse_es(t):
    pos={}
    for m in re.finditer(r"(?m)^\**\s*(17|18|19|20|21)\s*\.\**\s",t): pos.setdefault(int(m.group(1)),m.start())
    if sorted(pos)!=[17,18,19,20,21]: raise SystemExit("espanhol: marcadores 17-21 nao achados "+str(sorted(pos)))
    base=t[:pos[17]]; qs={}
    for n in range(17,22):
        ch=t[pos[n]:pos[n+1] if n<21 else len(t)]; ch=re.sub(r"^\**\s*\d+\s*\.\**\s*","",ch,1)
        ch=limpa(re.sub(r"\{\{img:\d+\}\}","",ch),True)
        pa=re.search(r"(?m)(?:^|(?<=\s))\**A\)\s",ch)
        if not pa: raise SystemExit(f"espanhol Q{n}: sem alternativa A")
        enun=ch[:pa.start()].strip(); resto=ch[pa.start():]; alts={}; ult=0; cur=None
        for L in "ABCDE":
            m=re.search(r"(?<![A-Za-zÀ-ú0-9])\**"+L+r"\)\s*",resto[ult:])
            if not m: raise SystemExit(f"espanhol Q{n}: alternativa {L} nao achada")
            alts[L]=ult+m.start(); ult=ult+m.end(); alts[L+"_ini"]=ult
        out=[]
        for i,L in enumerate("ABCDE"):
            fim=alts["ABCDE"[i+1]] if i<4 else len(resto)
            out.append({"letra":L,"texto":re.sub(r"\s+"," ",resto[alts[L+"_ini"]:fim].replace("**","")).strip()})
        qs[n]={"enun":enun,"alts":out}
    return base,qs
def main(pid):
    c=CAT[pid]; d=pasta(pid); os.makedirs(d+"/_orig",exist_ok=True)
    for f in ("questoes.json","textos_base.json","textos_nao_ligados.json"):
        if not os.path.exists(f"{d}/_orig/{f}") and os.path.exists(f"{d}/{f}"): shutil.copy(f"{d}/{f}",f"{d}/_orig/{f}")
    Q=json.load(open(d+"/_orig/questoes.json")); T=json.load(open(d+"/_orig/textos_base.json"))
    TN=json.load(open(d+"/_orig/textos_nao_ligados.json")) if os.path.exists(d+"/_orig/textos_nao_ligados.json") else []
    info=[]
    # --- 1. cabecalhos de pagina
    for x in Q+T:
        ban={i["id"] for i in x.get("imagens",[]) if logo(i)}
        if ban: x["imagens"]=[i for i in x["imagens"] if i["id"] not in ban]; tira_img(x,ban)
        for k in ("enunciado","texto","apos_alternativas"):
            if k in x: x[k]=limpa(x[k],False)
        for a in x.get("alternativas",[]): a["texto"]=limpa(a["texto"],False)
    for t in T: t["texto"]=limpa(t["texto"],True)
    # --- 2. Grupo I
    if c.get("grupo_fps")=="O" and pid in EN_MAP:
        allT={t["id"]:t for t in T}
        for t in TN:   # textos-base que o extrator nao ligou: entram na lista (com os campos que faltam)
            if t["id"] not in allT:
                t=dict(t); t["texto"]=limpa(t["texto"],True); t.setdefault("fontes",[]); t.setdefault("alertas",[]); t.setdefault("caixas",{}); t.setdefault("questoes",[]); t.setdefault("recortes",[]); t.setdefault("faixa_questoes",None)
                if "imagens" not in t:
                    t["imagens"]=[{"id":int(m.group(1)),"arquivo":f"img/{t['id'].split('-')[-1]}_img{m.group(1)}.png","pagina":(t.get("paginas") or [0])[0],"bbox":None} for m in re.finditer(r"\{\{img:(\d+)\}\}",t["texto"]) if os.path.exists(f"{d}/img/{t['id'].split('-')[-1]}_img{m.group(1)}.png")]
                T.append(t); allT[t["id"]]=t
        num={q["numero"]:q for q in Q}
        # ingles: 17-21
        for n in range(17,22):
            q=num[n]; q["idioma"]="inglês"; q["id"]=f"{pid}-Q{n:03d}-ING"; q["textos_base_ids"]=[]; q["texto_base_id"]=None
        for k in EN_TIRA.get(pid,[]):
            for q in Q: q["textos_base_ids"]=[b for b in q.get("textos_base_ids",[]) if b!=f"{pid}-{k}"]
        for k,ns in EN_MAP[pid].items():
            tb=allT[f"{pid}-{k}"]; tb["texto"]=re.sub(r"(?mi)^[ \t*]*INGL[ÊE]S[ \t*]*$","",tb["texto"]).strip(); tb["questoes"]=[f"{pid}-Q{n:03d}-ING" for n in ns]
            for n in ns: num[n]["textos_base_ids"].append(tb["id"])
        for q in Q:
            q["textos_base_ids"]=list(dict.fromkeys(q.get("textos_base_ids",[]))); q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
        # espanhol: acha o texto-base que traz as questoes 17-21
        cand=[t for t in T if len(re.findall(r"(?m)^\**\s*(?:17|18|19|20|21)\s*\.\**\s",t["texto"]))>=5]
        if len(cand)!=1: raise SystemExit(f"{pid}: texto-base de espanhol nao unico: {[t['id'] for t in cand]}")
        sp=cand[0]; base,es=parse_es(sp["texto"])
        imgs_base=[i for i in sp.get("imagens",[]) if f"{{{{img:{i['id']}}}}}" in base]
        tid=sp["id"]+"e"
        T.append({"id":tid,"texto":limpa(base,True),"fontes":[],"imagens":imgs_base,"alertas":[],"paginas":sp.get("paginas"),"caixas":{},"faixa_questoes":[17,21],"questoes":[f"{pid}-Q{n:03d}-ESP" for n in range(17,22)],"recortes":[],"idioma":"espanhol"})
        T=[t for t in T if t["id"]!=sp["id"]]
        for q in Q: q["textos_base_ids"]=[b for b in q.get("textos_base_ids",[]) if b!=sp["id"]]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
        for n in range(17,22):
            e=copy.deepcopy(num[n]); e.update(id=f"{pid}-Q{n:03d}-ESP",idioma="espanhol",enunciado=es[n]["enun"],alternativas=es[n]["alts"],apos_alternativas="",imagens=[],fontes=[],
                                             textos_base_ids=[tid],texto_base_id=tid,gabarito=None,anulada=False,alertas=[],paginas=sp.get("paginas") or e.get("paginas"),caixas={},recortes=[],status_revisao="automático ok")
            Q.append(e)
        info.append(f"espanhol 17-21 criado de {sp['id']}")
        Q.sort(key=lambda q:(q["numero"],q.get("idioma") or ""))
    # --- 3. textos-base que so tinham cabecalho/rotulo
    vaz=[t["id"] for t in T if junk(t["texto"])]
    if vaz:
        T=[t for t in T if t["id"] not in vaz]
        for q in Q: q["textos_base_ids"]=[b for b in q.get("textos_base_ids",[]) if b not in vaz]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0]
        info.append(f"textos-base so de cabecalho removidos: {len(vaz)}")
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,CAT[pid]["prova_completa_nome"][4:],"|",len(Q),"questoes",len(T),"textos-base |"," ; ".join(info))
if __name__=="__main__":
    pids=sys.argv[1:] or [k for k,c in CAT.items() if c.get("grupo")=="FPS" and c["papel"]=="prova"]
    for p in pids: main(p)

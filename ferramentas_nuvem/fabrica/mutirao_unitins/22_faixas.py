#!/usr/bin/env python3
# UNITINS (lote unitins_a): as faixas azuis "QUESTAO n" e as barras de disciplina (HISTORIA, MATEMATICA...) que o extrator pegou como imagem
# (e o nome da disciplina colado no fim da alternativa E / depois das alternativas) saem da questao. As imagens que sobram sao figuras de verdade.
# Roda depois de 20_hifens.py. Idempotente. (P9663: as questoes de 3 a 37 releidas em 21_p9663_colunas.py nao passam por aqui.)
import sys,os,json,glob,re
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unitins']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
import mutirao_util as U
from _banners import banner
R=U.R; L="unitins_a"
DISC=r"(?:Matem[áa]tica|MATEM[ÁA]TICA|F[ií]sica|FÍSICA|Qu[ií]mica|QUÍMICA|Biologia|BIOLOGIA|Hist[óo]ria|HISTÓRIA|Geografia|GEOGRAFIA|Literatura|LITERATURA|L[ií]ngua\s+Portuguesa[^*\n]*|LÍNGUA\s+PORTUGUESA[^*\n]*|L[ií]ngua\s+Inglesa|Língua\s+Espanhola|LÍNGUA\s+\w+)"
RE_D=re.compile(r"\s*\*\*\s*"+DISC+r"\s*\*\*\s*")
ANO={"P9659":2021,"P9661":2022,"P9663":2022,"P9665":2022,"P9667":2023}
LIDAS=set((json.load(open(f"{R}/_banco/transcricoes/P9663.json")).get("_novas") or {}) if os.path.exists(f"{R}/_banco/transcricoes/P9663.json") else [])
c=U._carrega(L); n=0
for f in sorted(glob.glob(f"{R}/_banco/pendentes/{L}/P96*.json")):
    d=json.load(open(f)); o=d["origem"]; pid,num=o.split("-Q"); 
    if o.endswith(("-ING","-ESP")) or (pid=="P9663" and str(int(num)) in LIDAS): continue
    qs={x["id"]:x for x in json.load(open(f"{R}/_banco/questoes/UNITINS/{ANO[pid]}/{pid}/questoes.json"))}
    q=qs.get(o)
    if not q: continue
    e=c.get(o,{}); rem=[i["id"] for i in q["imagens"] if banner(i["bbox"],f"{R}/_banco/questoes/UNITINS/{ANO[pid]}/{pid}/"+i["arquivo"])]
    # pares ja gravados por outros scripts (hifens) valem; aqui so imagens e rotulos de disciplina
    if rem: e["remove_imagens"]=rem
    ap=d.get("apos_alternativas","") or ""
    ap2=re.sub(r"\{\{img:\d+\}\}","",RE_D.sub("",ap)).strip()
    if ap and not ap2 and "apos_alternativas" not in e: e["apos_alternativas"]=""
    for a in d["alternativas"]:
        m=RE_D.search(a["texto"])
        if m and a["letra"]=="E":
            e.setdefault("alt_sub",{}).setdefault("E",[]); 
            if not e["alt_sub"]["E"]: e["alt_sub"]["E"]=[re.escape(m.group(0)),""]
    m=RE_D.search(d["statement"])
    if m and not any(x[0]==re.escape(m.group(0)) for x in e.get("statement_sub",[])): e.setdefault("statement_sub",[]).append([re.escape(m.group(0)),"\n\n"])
    if rem or "apos_alternativas" in e or e.get("alt_sub") or e.get("statement_sub"):
        e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+"faixa/rótulo de disciplina ou de questão (imagem) tirado da questão; figuras reais conferidas no recorte"
        c[o]=e; n+=1
U._grava(L,c); print(n,"questões ajustadas")

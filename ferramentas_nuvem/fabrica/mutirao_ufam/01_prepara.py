#!/usr/bin/env python3
# UFAM (COMPEC) — prepara as questoes extraidas ANTES do roda_lote.py --lote ufam (sem --reextrai). Idempotente (guarda original em _orig/).
#  1. tira as faixas de disciplina ("LITERATURA BRASILEIRA", imagens largas e baixas) e os textos-base que sao so o nome da disciplina
#  2. lingua estrangeira: o extrator nao acha espanhol, mistura os textos-base de ingles/espanhol/frances e liga o texto errado a questao seguinte.
#     Refaz INGLES e ESPANHOL a partir do PDF (colunas, negrito/italico); frances NAO entra (decisao do Matheus). Texto-base como TB compartilhado.
#  3. liga cada texto-base a TODAS as questoes da faixa ("questoes X a Y") e as notas de fisica/quimica a toda a disciplina
#  4. area (disciplina) pela estrutura da prova
import sys,os,re,json,copy,shutil,glob
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem",os.path.dirname(os.path.abspath(__file__))]
from catalogo import CAT
import gab_ufam
from espanhol import grupos,limpa
R="/home/user/extracaoquestoes"
PSC3=[(1,6,"Língua Portuguesa"),(7,12,"Literatura"),(13,18,"Língua Estrangeira"),(19,24,"História"),(25,30,"Geografia"),(31,36,"Biologia"),(37,42,"Química"),(43,48,"Física"),(49,54,"Matemática")]
PSC12=[(1,10,"Língua Portuguesa"),(11,16,"Literatura"),(17,22,"História"),(23,28,"Geografia"),(29,34,"Biologia"),(35,40,"Química"),(41,46,"Física"),(47,54,"Matemática")]
PSI1=[(1,20,"Língua Portuguesa"),(21,25,"Literatura"),(26,30,"Língua Estrangeira"),(31,45,"História"),(46,60,"Matemática")]
PSI2=[(1,15,"Geografia"),(16,30,"Biologia"),(31,45,"Química"),(46,60,"Física")]
TIPO={"P8696":PSC3,"P8710":PSC3,"P8712":PSC3,"P8702":PSC12,"P8704":PSC12,"P8700":PSI1,"P8708":PSI1,"P8713":PSI1,"P8699":PSI2,"P8706":PSI2,"P8716":PSI2}
def pasta(pid): c=CAT[pid]; return f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"
def disc(pid,n): return next(d for a,b,d in TIPO[pid] if a<=n<=b)
def eh_banner(path):
    from PIL import Image
    try: w,h=Image.open(path).size
    except Exception: return False
    return w>=900 and h<=100
def sem_marca(t,ids): return re.sub(r"\{\{img:(\d+)\}\}",lambda m:"" if int(m.group(1)) in ids else m.group(0),t or "")
def main(pid):
    d=pasta(pid); os.makedirs(d+"/_orig",exist_ok=True)
    for f in ("questoes.json","textos_base.json"):
        if not os.path.exists(f"{d}/_orig/{f}"): shutil.copy(f"{d}/{f}",f"{d}/_orig/{f}")
    Q=json.load(open(d+"/_orig/questoes.json")); T=json.load(open(d+"/_orig/textos_base.json"))
    # --- 1. faixas de disciplina
    for x in Q+T:
        ban={i["id"] for i in x.get("imagens",[]) if eh_banner(f"{d}/{i['arquivo']}")}
        if ban:
            x["imagens"]=[i for i in x["imagens"] if i["id"] not in ban]
            for k in ("enunciado","texto","apos_alternativas"):
                if k in x: x[k]=sem_marca(x[k],ban)
            for a in x.get("alternativas",[]): a["texto"]=sem_marca(a["texto"],ban)

    # --- 1b. limpezas gerais: raiz com "chapeu" (\widehat do conversor de formulas), hifen + maiuscula, lacunas (traco sublinhado perdido)
    WH=re.compile(r"\\\(\\widehat\{([^{}]*)\}\\\)")
    def limpa_txt(t,lac=False):
        if not t: return t
        t=WH.sub(lambda m:m.group(1).replace("\\,"," "),t)
        t=re.sub(r"(?<=[A-Za-zÀ-ú])- (?=[A-ZÀ-Ú])","-",t)
        if lac:
            t=re.sub(r"<u>[_\s]*(I{1,3}|IV|V)[\s_]*</u>",r"____\1____",t); t=re.sub(r"(?<![\w_])_+ ?(I{1,3}|IV|V) ?_+(?![\w_])",r"____\1____",t)
            t=re.sub(r"(?<=\s)(I{1,3}|IV|V)(?=\s)",r"____\1____",t)
        return t
    for x in Q:
        lac="lacuna" in (x.get("enunciado") or "").lower() and not x.get("idioma")
        if "enunciado" in x: x["enunciado"]=limpa_txt(x["enunciado"],lac)
        x["apos_alternativas"]=limpa_txt(x.get("apos_alternativas"))
        for a in x.get("alternativas",[]): a["texto"]=limpa_txt(a["texto"])
    for t in T: t["texto"]=limpa_txt(t["texto"])
    DISCN=re.compile(r"^\W*(L[ÍI]NGUA PORTUGUESA|LITERATURA( BRASILEIRA)?|L[ÍI]NGUA ESTRANGEIRA[^\n]*|HIST[ÓO]RIA|GEOGRAFIA|BIOLOGIA|QU[ÍI]MICA|F[ÍI]SICA|MATEM[ÁA]TICA)\W*$",re.I)
    T=[t for t in T if not DISCN.match(re.sub(r"\*|\s+"," ",t["texto"]).strip())]
    # --- 2. lingua estrangeira
    g=CAT[pid]["gabarito_ids"].split()[0]; gab=gab_ufam.le(R+"/"+CAT[g]["caminho"]); nums=sorted({n for (n,i) in gab if i=="inglês"})
    lingua=set(nums)
    T=[t for t in T if not (re.search(r"ESPANHOL|FRANC[ÊE]S|Qu'est|¿|Le |du ",t["texto"][:400]) and False)]
    Tnovos=[]
    if nums:
        # T do extrator que cobrem a faixa de lingua: so as tirinhas (com imagem) interessam; os demais saem
        tir=[t for t in T if t.get("imagens") and any(int(q.split("Q")[1]) in lingua for q in t["questoes"])]
        T=[t for t in T if not any(int(q.split("Q")[1]) in lingua for q in t["questoes"])]
        # T ligado a questao fora da faixa mas com texto de lingua (ex.: Espanhol ligado a Q31): fora (tem a faixa "13 a 18"/"26 a 30" e questao diferente)
        def faixa(t):
            m=re.search(r"quest(?:ões|ão)\s+(?:de\s+)?(\d+)(?:\s*(?:a|e)\s*(\d+))?",re.sub(r"\*+","",t["texto"])); return (int(m.group(1)),int(m.group(2) or m.group(1))) if m else None
        T=[t for t in T if not (faixa(t) and faixa(t)[0] in lingua and not set(int(q.split("Q")[1]) for q in t["questoes"])&lingua and not (int(t["questoes"][0].split("Q")[1]) in range(faixa(t)[0],faixa(t)[1]+1)))]
        mod={q["numero"]:q for q in Q if q["numero"] in lingua}
        Q=[q for q in Q if q["numero"] not in lingua]
        for idi,sfx,lbl,key in (("INGL","-ING","inglês","I"),("ESPANHOL","-ESP","espanhol","E")):
            G,qs=grupos(pid,idi,set(nums))
            for gi,gr in enumerate(G):
                tid=f"{pid}-T{key}{gi+1}"; paras=list(gr["paras"]); imgs=[]
                # tirinha: a imagem esta no TB do extrator da mesma faixa
                if lbl=="inglês":
                    for t in tir:
                        f=faixa(t)
                        if f and gr["faixa"][0] is not None and f[0]>=gr["faixa"][0] and f[1]<=gr["faixa"][1] and f[0]<=gr["qs"][0]<=f[1] if gr["qs"] else False:
                            imgs=copy.deepcopy(t["imagens"]); paras.insert(1,"{{img:%d}}"%imgs[0]["id"]) if imgs else None
                T.append({"id":tid,"texto":"\n\n".join(paras),"fontes":[],"imagens":imgs,"alertas":[],"paginas":[qs[gr["qs"][0]]["p"]],"caixas":{},"faixa_questoes":list(gr["faixa"]),"questoes":[f"{pid}-Q{n:03d}{sfx}" for n in gr["qs"]],"recortes":[],"idioma":lbl})
                for n in gr["qs"]:
                    q=copy.deepcopy(mod[n]); p=qs[n]
                    q.update(id=f"{pid}-Q{n:03d}{sfx}",idioma=lbl,enunciado=p["enun"],alternativas=[{"letra":k,"texto":v} for k,v in sorted(p["alts"].items())],apos_alternativas="",fontes=[],imagens=[],
                             texto_base_id=tid,textos_base_ids=[tid],gabarito=None,anulada=False,alertas=[],paginas=[p["p"]],status_revisao="revisar")
                    q.pop("caixas",None); q.pop("recortes",None); Q.append(q)
    Q.sort(key=lambda q:(q["numero"],q.get("idioma") or ""))
    # --- 3. textos-base: liga a faixa inteira
    # nota de constantes (física/química) colada a um texto-base especifico no mesmo TB: separa (constantes = toda a disciplina; texto = faixa citada)
    novosT=[]
    for t in T:
        if t.get("idioma") or not re.match(r"(Nas quest|Quando necess)",re.sub(r"\*+","",t["texto"])): continue
        ps=t["texto"].split("\n\n"); i=next((k for k,p in enumerate(ps) if re.search(r"quest(ões|ão)\s+\*{0,2}\d+\*{0,2}\s+(a|e)\s+\*{0,2}\d+",p)),None)
        if i:
            t2=copy.deepcopy(t); t2["id"]=t["id"]+"b"; t2["texto"]="\n\n".join(ps[i:]); t["texto"]="\n\n".join(ps[:i]); t["imagens"]=[]; novosT.append(t2)
    T+=novosT
    nums_prova={q["numero"] for q in Q}
    for t in T:
        if t.get("idioma"): continue
        txt=re.sub(r"\*+","",t["texto"]); alvo=None
        m=re.search(r"quest(?:ões|ão)\s+(?:de\s+)?(\d+)\s*(?:a|e|à)\s*(\d+)",txt)
        if m: a,b=int(m.group(1)),int(m.group(2)); alvo=[n for n in range(a,b+1) if n in nums_prova and n not in lingua]
        elif re.match(r"(Nas quest|Quando necess|Considere as informa)",txt):   # nota de disciplina: toda a disciplina da questao ligada
            n0=int(t["questoes"][0].split("Q")[1]); dd=disc(pid,n0); alvo=[n for n in sorted(nums_prova) if disc(pid,n)==dd and n>=n0]
        m2=re.search(r"quest(?:ões|ão)\s+\*{0,2}(\d+)\*{0,2}\s+e\s+\*{0,2}(\d+)",t["texto"])
        if alvo: t["questoes"]=[f"{pid}-Q{n:03d}" for n in alvo]
        t["_alvo_auto"]=bool(alvo)
    lig={}
    for t in T:
        for qid in t["questoes"]: lig.setdefault(qid,[]).append(t["id"])
    for q in Q:
        if q.get("idioma"): continue
        q["textos_base_ids"]=lig.get(q["id"],[]); q["texto_base_id"]=q["textos_base_ids"][0] if q["textos_base_ids"] else None
        q["area"]=disc(pid,q["numero"])
    for q in Q:
        if q.get("idioma"): q["area"]="Língua Estrangeira"
    for t in T: t.pop("_alvo_auto",None)
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,"questões",len(Q),"TB",len(T),"língua",nums)
if __name__=="__main__":
    for p in (sys.argv[1:] or TIPO): main(p)

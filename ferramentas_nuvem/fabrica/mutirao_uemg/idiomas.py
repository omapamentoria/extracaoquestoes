#!/usr/bin/env python3
# UEMG (2008-2017, coluna unica): transcreve as questoes de lingua estrangeira (ingles/espanhol; frances NAO entra) do texto do PDF
# (pdftotext -layout) e grava o rascunho em _banco/transcricoes/<PID>.json ("_novas" + "_tb"), mais uma previa curta para conferir.
# Uso: idiomas.py PID [--grava]    (junta com mutirao_uemg/bases/<PID>.json: "bases" de portugues/literatura)
import re,sys,json,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_uemg"]
from catalogo import CAT
import bases as B
MARC=re.compile(r"^\s*(QUESTION|CUESTI[OÓ]N|PREGUNTA|QUEST[AÃ]O)\s+(\d{1,2})\s*$")
def secoes(L):
    S=[]
    for i,l in enumerate(L):
        t=l.strip()
        if re.match(r"^(ENGLISH TEST|PROVA DE L[ÍI]NGUA INGLESA)$",t): S.append((i,"inglês"))
        elif re.match(r"^(PRUEBA DE ESPAÑOL|PROVA DE L[ÍI]NGUA ESPANHOLA)$",t): S.append((i,"espanhol"))
        elif re.match(r"^PROVA DE L[ÍI]NGUA FRANCESA$",t): S.append((i,"francês"))
        elif re.match(r"^(Rascunho do Cart|RASCUNHO DO CART)",t): S.append((i,"fim"))
    return S
def tira_ruido(L):
    out=[]
    for l in L:
        t=l.strip()
        if re.match(r"^(Vestibular UEMG.*|UEMG|Vestibular\s*[•|].*|[•·]\s*\d+\s*[•·])$",t) or re.search(r"Vestibular UEMG \|\d{4}\s*([•·]\s*\d+\s*[•·])?\s*$",t) or re.match(r"^[•·]\s*\d+\s*[•·]\s+Vestibular",t): continue
        out.append(l.replace("\f",""))
    return out
def parse(pid):
    L=B.layout(pid); S=secoes(L); corpus=set(w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]+-[A-Za-zÀ-ÿ]+|[A-Za-zÀ-ÿ]+","\n".join(L))); res={}
    for k,(i,idi) in enumerate(S):
        if idi in ("fim","francês"): continue
        j=next((b for b,_ in S[k+1:]),len(L)); sec=B.limpa_ruido(L[i+1:j])
        pos=[(n,int(MARC.match(l).group(2))) for n,l in enumerate(sec) if MARC.match(l)]
        grupos=[]; qs={}
        base0=B.bloco(sec,0,pos[0][0]-1,corpus) if pos else ""
        grupos.append({"texto":base0,"questoes":[]})
        for a,(n,num) in enumerate(pos):
            fim=pos[a+1][0] if a+1<len(pos) else len(sec); seg=sec[n+1:fim]
            ia=[m for m,x in enumerate(seg) if re.match(r"^\s*[aA]\)\s",x)]
            ia=[ia[-1]] if ia and any(re.match(r"^\s*[bB]\)\s",x) for x in seg[ia[-1]:]) else ia   # varias listas a)-d): as alternativas sao as ULTIMAS (as anteriores fazem parte do enunciado)
            alts={}; cur=None; fimalt=len(seg)
            enun=B.bloco(seg,0,ia[0]-1,corpus) if ia else B.bloco(seg,0,len(seg)-1,corpus)
            resto=[]
            if ia:
                for m in range(ia[0],len(seg)):
                    x=seg[m]; mm=re.match(r"^\s*([a-dA-D])\)\s*(.*)",x)
                    if mm and (cur is None or ord(mm.group(1).upper())==ord(cur)+1): cur=mm.group(1).upper(); alts[cur]=mm.group(2).strip()
                    elif cur=="D" and (not x.strip() or resto or len(x)-len(x.lstrip())>=12): resto.append(x)   # linha bem recuada depois da D = titulo do proximo texto
                    elif cur and x.strip(): alts[cur]=B.junta_hifen(alts[cur],x.strip(),corpus)
                resto=B.bloco(resto,0,len(resto)-1,corpus) if any(r.strip() for r in resto) else ""
            qs[num]={"enun":enun,"alts":alts}
            grupos[-1]["questoes"].append(num)
            if resto: grupos.append({"texto":resto,"questoes":[]})
        gs=[]
        for g in grupos:   # grupo "texto" de poucos caracteres = numero de pagina solto: as questoes ficam no grupo anterior
            if len(g["texto"].strip())<25 and gs: gs[-1]["questoes"]+=g["questoes"]
            elif g["questoes"]: gs.append(g)
        res[idi]={"grupos":gs,"qs":qs}
    return res
def constroi(pid,extra=None):
    """devolve (_novas, _tb) prontos para injeta_transcritas"""
    extra=extra or {}; r=parse(pid); novas={}; tb={}
    for idi,v in r.items():
        suf={"inglês":"ING","espanhol":"ESP"}[idi]
        for gi,g in enumerate(v["grupos"],1):
            ex=(extra.get(idi) or {}).get(str(gi),{})
            tx=ex.get("texto",g["texto"])+("\n\n{{img:1}}" if ex.get("imagens") else "")
            tb[f"{suf}{gi}"]={"texto":tx,"fontes":[],"imagens":ex.get("imagens",[]),"paginas":[],"questoes":[f"{n}-{suf}" for n in g["questoes"]]}
        for n,q in sorted(v["qs"].items()):
            novas[f"{n}-{suf}"]={"modelo":max(1,min(48,n)) if False else 48,"idioma":idi,"area":"Língua Estrangeira","enunciado":q["enun"],"alternativas":q["alts"],"nota":"transcrita do texto do PDF (língua estrangeira)"}
    return novas,tb
if __name__=="__main__":
    pid=sys.argv[1]; r=parse(pid)
    for idi,v in r.items():
        print(f"##### {idi}: grupos {[g['questoes'] for g in v['grupos']]}")
        for g in v["grupos"]: print("  BASE",len(g["texto"]),repr(g["texto"][:120]),"...",repr(g["texto"][-90:]))
        for n,q in sorted(v["qs"].items()): print(f"  Q{n}: {q['enun'][:100]!r} alts={ {k:x[:28] for k,x in q['alts'].items()} }")

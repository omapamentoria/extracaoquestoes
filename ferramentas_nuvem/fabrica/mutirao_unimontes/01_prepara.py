#!/usr/bin/env python3
# UNIMONTES — prepara as questoes extraidas ANTES do roda_lote.py --lote unimontes (sem --reextrai). Idempotente (parte sempre de _orig/).
#  1. idioma: Q16-19 vem duas vezes (1a = espanhol, 2a = ingles; conferido pelo cabecalho "PROVA DE LINGUA ..." do PDF): idioma e ids -ESP/-ING
#     (P9618: o extrator nao achou o ingles 16-19; as 4 questoes sao montadas do texto do PDF)
#  2. textos-base montados do layout do PDF (lay.py/bases.py): antes da Q1, depois da alternativa D e "Dados" de Quimica; ligados as questoes que os usam
#  3. tira da alternativa D / apos_alternativas o texto-base que o extrator colou la (e leva as imagens para o texto-base)
import sys,os,re,json,copy,shutil,glob
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem",os.path.dirname(os.path.abspath(__file__))]
R="/home/user/extracaoquestoes"
import lay,lib,bases,simbolos
from catalogo import CAT
PIDS=["P9608","P9609","P9610","P9611","P9612","P9613","P9614","P9615","P9618","P9619","P9622"]
def pasta(pid): c=CAT[pid]; return f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"
norm=lambda s:re.sub(r"[\W_]+","",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|[*]","",s or "").lower())
CUE=re.compile(r"\b(texto|textos|figura|esquema|gráfico|heredograma|tabela|quadro|imagem|charge|tirinha|mapa|assunto|fragmento|trecho|poema|canção|música)\b",re.I)
def alts_do_layout(lines):
    a={};cur=None
    for l in lines:
        m=re.match(r"^\s*([A-E])\)\s*(.*)$",l)
        if m: cur=m.group(1); a[cur]=m.group(2).strip()
        elif cur and l.strip(): a[cur]+=" "+l.strip()
    return a
def main(pid):
    d=pasta(pid); os.makedirs(d+"/_orig",exist_ok=True)
    for f in ("questoes.json","textos_base.json"):
        if not os.path.exists(f"{d}/_orig/{f}"): shutil.copy(f"{d}/{f}",f"{d}/_orig/{f}")
    Q=json.load(open(d+"/_orig/questoes.json")); T0=json.load(open(d+"/_orig/textos_base.json"))
    pdf=R+"/"+CAT[pid]["caminho"]; pre,segs=lay.parse(pdf)
    for q in Q: q["textos_base_ids"]=[]; q["texto_base_id"]=None
    # ---- P9618: ingles 16-19 nao extraido -> monta do layout
    if len(Q)==len(segs)-4:
        i19=max(i for i,q in enumerate(Q) if q["numero"]==19); novas=[]
        for s in segs[i19+1:i19+5]:
            q=copy.deepcopy(Q[i19]); al=alts_do_layout(s["alts"]); enun=lib.md([l for l in s["enun"]]).strip()
            q.update(id=f"{pid}-Q{s['n']:03d}",numero=s["n"],enunciado=enun,fontes=[],imagens=[],apos_alternativas="",gabarito=None,anulada=False,
                     alternativas=[{"letra":k,"texto":v} for k,v in sorted(al.items())],alertas=["ajuste à mão: transcrita do texto do PDF (o extrator não achou o inglês 16–19)"],
                     paginas=[s["pagina"]],caixas={},recortes=[],status_revisao="transcrita à mão")
            novas.append(q)
        Q[i19+1:i19+1]=novas
    assert [q["numero"] for q in Q]==[s["n"] for s in segs],(pid,"questoes x layout")
    # ---- contexto (secao/idioma) de cada questao
    ctx={"secao":"LÍNGUA PORTUGUESA","idioma":None}; BL=[]; sec=[]
    _,b0=bases.blocos_gap(pre,ctx,-1)
    for b in b0: b["pos"]=-1
    BL+=b0
    for k,s in enumerate(segs):
        sec.append(dict(ctx))                        # contexto em que a questao k aparece (antes do cabecalho que vem depois dela)
        ctx,bl=bases.blocos_gap(s["gap"],ctx,s["n"])
        for b in bl: b["pos"]=k
        BL+=bl
        if k+1<len(segs): pass
    # contexto de cada questao = o do gap anterior: refaz
    ctx={"secao":"LÍNGUA PORTUGUESA","idioma":None}; sec=[dict(ctx)]
    for k,s in enumerate(segs[:-1]):
        ctx,_=bases.blocos_gap(s["gap"],ctx,s["n"]); sec.append(dict(ctx))
    for q,c in zip(Q,sec):
        q["_secao"]=c["secao"]
        if c["idioma"]: q["idioma"]=c["idioma"]; q["id"]=f"{pid}-Q{q['numero']:03d}"+("-ESP" if c["idioma"]=="espanhol" else "-ING")
        else: q["idioma"]=None
    # ---- imagens: extrator pode ter posto as imagens do texto-base na cauda da questao anterior (token {{img:n}} depois da alternativa D) ou em textos_base.json (P9618)
    def cauda(q,s):
        """corta o que o extrator colou depois da alternativa D (texto-base de outras questoes): devolve (ids de imagem da cauda)"""
        toks=[]
        ap=q.get("apos_alternativas") or ""
        toks+=[int(x) for x in re.findall(r"\{\{img:(\d+)\}\}",ap)]; q["apos_alternativas"]=""
        if q["alternativas"] and s["gap"] is not None:
            D=q["alternativas"][-1]; D["texto"]=re.sub(r"[ \t]+(?=\*{0,2}(?:INSTRUÇÃO|Instrução|PROVA DE|Texto\s*\d|TEXTO\s*\d|Abreviaturas|Dados:)\b)","\n\n",D["texto"]); ps=D["texto"].split("\n\n")
            ld=" ".join(l for l in s["alts"] if True); m=re.search(r"(?:^|\n)\s*D\)\s*(.*)$",ld) 
            dl=[l for l in s["alts"]]; iD=max((i for i,l in enumerate(dl) if re.match(r"^\s*D\)",l)),default=None)
            alvo=norm(" ".join(dl[iD:])) if iD is not None else ""
            acc="";keep=[]
            for i,p in enumerate(ps):
                if i>0 and (re.match(r"^\*{0,2}(INSTRU|Instru|Texto|TEXTO|PROVA DE|Abreviaturas|Dados)",p) or len(acc)>=len(alvo)-2): break
                if i>0 and re.fullmatch(r"(\s*\{\{img:\d+\}\}\s*)+",p): break
                acc+=norm(p); keep.append(p)
            rest=ps[len(keep):]; D["texto"]="\n\n".join(keep)
            cut_red=re.search(r"\s*REDAÇÃO\b.*$",D["texto"],re.S)
            if cut_red: rest=[cut_red.group(0)]+rest; D["texto"]=D["texto"][:cut_red.start()].rstrip(); q["_redacao"]=True
            toks+=[int(x) for p in rest for x in re.findall(r"\{\{img:(\d+)\}\}",p)]
        return toks
    taken={}   # (indice da questao, id da imagem) ja levadas para um texto-base
    # ---- monta textos-base
    T=[]; BASE=[]
    # blocos minimos "INSTRUCAO: Para responder a(s) questao(oes) N, considere os textos A e B": viram prefixo do enunciado das questoes N + ligacao aos textos A,B
    MINI=[]; BL2=[]
    for b in BL:
        b["lines"]=[l for l in b["lines"] if not re.fullmatch(r"\s*l\s*",l)]
        ne=[l for l in b["lines"] if l.strip()]
        if ne and len(ne)<=2 and re.match(r"^\s*INSTRUÇÃO",ne[0]) and re.search(r"considere os textos?\s*\d",b["instr"],re.I): MINI.append(b)
        elif ne: BL2.append(b)
    BL=BL2
    for bi,b in enumerate(BL):
        txt=lib.md(b["lines"]).strip()
        BASE.append({"b":b,"txt":txt,"imgs":[]})
    tails={k:cauda(Q[k],segs[k]) for k in range(len(Q))}
    for k,s in enumerate(segs): taken[k]=tails[k]
    # distribui imagens da cauda pelos blocos da mesma questao
    por_k={}
    for e in BASE: por_k.setdefault(e["b"]["pos"],[]).append(e)
    def precisa_img(e):
        corpo=[l for l in e["b"]["lines"] if l.strip() and not re.match(r"^\s*(INSTRUÇÃO|Texto\s*\d|Fonte|Disponível|Abreviaturas|Dados)",l)]
        return len(" ".join(corpo))<80 or bool(re.search(r"\b(figura|tira|charge|tirinha|imagem|gráfico|esquema|heredograma|mapa|cartaz|campanha|quadro|tabela|rota)\b",e["b"]["instr"],re.I))
    for k,es in por_k.items():
        toks=tails.get(k,[]) if k>=0 else []
        need=[e for e in es if precisa_img(e)]
        if k>=0 and toks:
            if not need: need=es[:1]
            for j,t in enumerate(toks):
                tgt=need[min(j*len(need)//len(toks),len(need)-1)] if len(need)<=len(toks) else need[min(j,len(need)-1)]
                tgt["imgs"].append((k,t))
    # P9618: imagens dos textos-base achados pelo extrator (por rotulo)
    if T0:
        import itertools
        for lab in set(e["b"]["label"] for e in BASE if e["b"]["label"]):
            es=[e for e in BASE if e["b"]["label"]==lab]; ts=[t for t in T0 if re.match(rf"^(\*\*)?Texto\s*{lab}\b",t["texto"])]
            for e,t in zip(es,ts):
                if t.get("imagens") and not e["imgs"]: e["imgs"]=[("T",i) for i in range(len(t["imagens"]))]; e["T0"]=t
    if pid=="P9618":   # o extrator juntou as imagens do Texto 4 (p.11) e do Texto 6 (p.12) do ingles no mesmo texto-base (T6): separa por rotulo
        t6=next(t for t in T0 if t["id"]=="P9618-T6")
        for e in BASE:
            if e["b"]["ctx"]["idioma"]=="inglês":
                lab=e["b"]["label"]
                if lab=="1": e["imgs"]=[]
                elif lab=="4": e["imgs"]=[("T",0)]; e["T0"]=t6
                elif lab=="6": e["imgs"]=[("T",1)]; e["T0"]=t6
    out_imgs={}
    for e in BASE: e["falta_img"]=precisa_img(e) and not e["imgs"]
    # ---- escopo: a quais questoes (posicao k) cada texto se aplica
    n=len(segs)
    def prox_pl(pos,secao):
        return [x for x in BASE if x["b"]["pos"]>pos and x["b"]["ctx"]["secao"]==secao and not DADOS(x)]
    def DADOS(e): return not re.match(r"^\s*INSTRUÇÃO",e["b"]["lines"][0]) and bool(re.match(r"^\s*(l\s*$|Abreviaturas|Dados)",e["b"]["lines"][0]) or any(re.match(r"^\s*(Abreviaturas|Dados)",x) for x in e["b"]["lines"]))
    for e in BASE:
        b=e["b"]; pos=b["pos"]; sec_=b["ctx"]["secao"]; idi=b["ctx"]["idioma"]; tipo,nums=bases.escopo(b["instr"]); alvo=[]
        mesma=lambda k:Q[k]["_secao"]==sec_ and Q[k].get("idioma")==idi
        if DADOS(e): tipo="dados"
        if tipo=="nums":
            alvo=[k for k in range(pos+1,n) if mesma(k) and segs[k]["n"] in nums]
        elif tipo=="dados":
            alvo=[k for k in range(pos+1,n) if mesma(k)]
        elif tipo=="sing" or (tipo=="plur" and not re.search(r"quest",b["instr"],re.I) and sec_ not in ("LÍNGUA PORTUGUESA","LITERATURA BRASILEIRA","LÍNGUA ESPANHOLA","LÍNGUA ESTRANGEIRA – LÍNGUA ESPANHOLA")):
            alvo=[pos+1] if pos+1<n and mesma(pos+1) else []
            # perguntas seguintes que citam o assunto sem trazer texto proprio (so em CH/CN): ficam por conta do enunciado (revisao manual)
        else:   # plural: ate o proximo texto plural da mesma secao/idioma (inclusive a questao em que ele aparece) ou o fim da secao
            nx=[x["b"]["pos"] for x in BASE if x["b"]["pos"]>pos and x["b"]["ctx"]["secao"]==sec_ and x["b"]["ctx"]["idioma"]==idi and not DADOS(x) and bases.escopo(x["b"]["instr"])[0]=="plur"]
            fim=(min(nx) if nx else n-1)
            alvo=[k for k in range(pos+1,fim+1) if mesma(k)]
        e["alvo"]=alvo
    # ---- citacao de "texto N" no enunciado da questao: liga tambem aos textos da mesma secao/idioma com esse rotulo
    for k,q in enumerate(Q):
        for m in re.finditer(r"\b[Tt]extos?\s+(\d(?:\s*(?:,|e|ou|a)\s*\d)*)",q["enunciado"]):
            for lab in re.findall(r"\d",m.group(1)):
                for e in BASE:
                    b=e["b"]
                    if b["label"]==lab and b["ctx"]["secao"]==q["_secao"] and b["ctx"]["idioma"]==q.get("idioma") and b["pos"]<k and k not in e["alvo"]:
                        e["alvo"].append(k)
    for mb in MINI:
        labs=re.findall(r"\d",re.search(r"considere os textos?\s*([\d\s,e]+)",mb["instr"],re.I).group(1)); nums=bases.escopo(mb["instr"])[1] or []
        ks=[k for k in range(mb["pos"]+1,n) if segs[k]["n"] in nums] if nums else [mb["pos"]+1]
        for k in ks:
            Q[k]["enunciado"]=" ".join(x.strip() for x in mb["lines"] if x.strip())+"\n\n"+Q[k]["enunciado"]
            for lab in labs:
                for e in BASE:
                    if e["b"]["label"]==lab and e["b"]["ctx"]["secao"]==Q[k]["_secao"] and e["b"]["pos"]<k and k not in e["alvo"]: e["alvo"].append(k)
    # ---- grava textos-base e vincula
    for i,e in enumerate(BASE,1):
        if not e["alvo"]: e["tid"]=None; continue
        e["tid"]=f"{pid}-T{i}"
    for e in BASE:
        if not e["tid"]: continue
        imgs=[]; txt=e["txt"]
        for (k,t) in e["imgs"]:
            if k=="T":
                im=copy.deepcopy(e["T0"]["imagens"][t]); im["_de_T0"]=True
            else:
                im=copy.deepcopy(next(x for x in Q[k]["imagens"] if x["id"]==t)); im["_de_q"]=Q[k]["id"]
            im["id"]=len(imgs)+1; imgs.append(im)
        if imgs:   # cada imagem vai depois do rotulo "Texto N" que nao tem texto proprio (so imagem + fonte); senao, depois do primeiro rotulo/da instrucao
            ps=txt.split("\n\n"); lab=[j for j,p_ in enumerate(ps) if re.match(r"^(\*\*)?Texto\s*\d",p_)]
            def corpo(j):
                fim=next((x for x in lab if x>j),len(ps)); return sum(len(p_) for p_ in ps[j+1:fim] if not re.match(r"^(Fonte|Disponível)",p_))
            def so_negrito(j):   # corpo feito de linhas centradas em negrito = texto desenhado dentro da imagem (quadrinho, cartaz)
                fim=next((x for x in lab if x>j),len(ps)); c=[p_ for p_ in ps[j+1:fim] if not re.match(r"^(Fonte|Disponível)",p_)]
                return len(c)>=3 and sum(p_.startswith("**") for p_ in c)/len(c)>=0.6
            slots=[j for j in lab if corpo(j)<40 or so_negrito(j)]
            if DADOS(e): ps.append("\n\n".join("{{img:%d}}"%im["id"] for im in imgs))
            elif lab and len(slots)>=len(imgs):
                for k_,j in reversed(list(enumerate(slots[:len(imgs)]))): ps.insert(j+1,"{{img:%d}}"%imgs[k_]["id"])
            else:
                j=lab[0] if lab else 0; ps.insert(j+1,"\n\n".join("{{img:%d}}"%im["id"] for im in imgs))
            txt="\n\n".join(ps)
        e["T"]={"id":e["tid"],"texto":txt,"fontes":[],"imagens":imgs,"alertas":[("imagem do texto-base nao achada: conferir" if e["falta_img"] else "")] if e["falta_img"] else [],
                "paginas":[],"faixa_questoes":[segs[min(e["alvo"])]["n"],segs[max(e["alvo"])]["n"]],"questoes":[Q[k]["id"] for k in sorted(e["alvo"])],"recortes":[]}
        T.append(e["T"])
        for k in e["alvo"]: Q[k]["textos_base_ids"].append(e["tid"]); Q[k]["texto_base_id"]=Q[k]["textos_base_ids"][0]
    # ---- imagens que foram para texto-base saem da questao de origem (e renumera)
    for k,q in enumerate(Q):
        sai={t for e in BASE if e["tid"] for (kk,t) in e["imgs"] if kk==k}
        if sai:
            keep=[i for i in q["imagens"] if i["id"] not in sai]; mp={i["id"]:j for j,i in enumerate(keep,1)}
            sub=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%mp[int(m.group(1))] if int(m.group(1)) in mp else "",t or "")
            q["enunciado"]=sub(q["enunciado"])
            for a in q["alternativas"]: a["texto"]=sub(a["texto"]).strip()
            q["imagens"]=keep
            for i in keep: i["id"]=mp[i["id"]]
        q["alertas"]=[a for a in q.get("alertas",[]) if "depois das alternativas" not in a]
        q.pop("_secao",None)
    # ---- fontes que o extrator ligou a questao mas que sao linhas do texto-base de OUTRA questao (a linha "Fonte:" ja esta no texto-base): saem da questao
    for k_,(q,s) in enumerate(zip(Q,segs)):
        allb=norm(" ".join(e["txt"] for e in BASE if e["tid"] and e["b"]["pos"]==k_))   # so os textos-base que vem logo depois desta questao
        own=norm(" ".join(s["enun"]+s["alts"]))
        fs=q.get("fontes") or []
        drop=[k for k,f in enumerate(fs,1) if norm(f) and norm(f) in allb and norm(f) not in own]
        if drop:
            keep=[k for k in range(1,len(fs)+1) if k not in drop]; mp={str(k):str(j) for j,k in enumerate(keep,1)}
            sub=lambda t:re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%s}}"%mp[m.group(1)] if m.group(1) in mp else "",t or "")
            q["enunciado"]=re.sub(r"\n{3,}","\n\n",sub(q["enunciado"])).strip()
            for a in q["alternativas"]: a["texto"]=sub(a["texto"]).strip()
            q["fontes"]=[fs[k-1] for k in keep]
            print("   fontes de texto-base tiradas:",q["id"],drop)
    # ---- ultima questao: texto da redacao que o extrator colou depois da alternativa D (fontes, imagens, alertas) sai
    for q in Q:
        if q.pop("_redacao",False):
            q["fontes"]=[]; q["enunciado"]=re.sub(r"^(\s*\{\{fonte:\d+\}\}\s*)+","",q["enunciado"])
            usados={int(x) for t in [q["enunciado"]]+[a["texto"] for a in q["alternativas"]] for x in re.findall(r"\{\{img:(\d+)\}\}",t)}
            q["imagens"]=[i for i in q["imagens"] if i["id"] in usados]
            q["alertas"]=[a for a in q["alertas"] if "REDAÇÃO" not in a and "\uf0b7" not in a and "transcrito lendo a imagem da página" not in a and "imagens desencontradas" not in a and "caractere estranho" not in a and "sem tradução" not in a]
    # ---- simbolos da fonte Symbol (U+F0xx: mu, tau, epsilon, ohm, bolinha...) que o PDF nao traduz: troca pelo caractere certo (tabela Symbol)
    for q in Q:
        todo=q["enunciado"]+" ".join(a["texto"] for a in q["alternativas"])
        if simbolos.tem_pua(todo) and not simbolos.desconhecidos(todo):
            q["enunciado"]=simbolos.mapa(q["enunciado"])
            for a in q["alternativas"]: a["texto"]=simbolos.mapa(a["texto"])
            q["alertas"]=[a for a in q["alertas"] if not re.search(r"caractere que o PDF não traduz|símbolo que o PDF não traduz|caractere estranho|sem tradução|precisa ser transcrito lendo a imagem",a)]
            q["alertas"].append("ajuste à mão: símbolos da fonte Symbol (μ, τ, ε, Ω, •) traduzidos pela tabela da fonte")
    for t in T: t["texto"]=simbolos.mapa(t["texto"])
    for t in T:   # quadro "Dados" de Quimica: o PDF tem "6,02 × 10²³" (o simbolo da fonte Symbol vira ´ e o expoente desce); separa "Abreviaturas" e "Dados"
        t["texto"]=t["texto"].replace("6,02 ´ 1023","6,02 × 10<sup>23</sup>").replace(" Dados: Constante","\n\nDados: Constante")
    # ---- alerta sobre linha que agora esta num texto-base (ou saiu): tira
    allb=norm(" ".join(t["texto"] for t in T))
    for q in Q:
        mine=norm(q["enunciado"]+" ".join(a["texto"] for a in q["alternativas"]))
        keep=[]
        for a in q.get("alertas",[]):
            m=re.search(r"“([^”]{8,})”",a)
            if m and "não entrou em nenhuma questão" in a:
                sn=norm(m.group(1))
                if sn and sn not in mine and sn in allb: continue
            keep.append(a)
        q["alertas"]=keep
    for q in Q: q["fontes_texto_base_nota"]=None; q.pop("fontes_texto_base_nota")
    # materia de cada questao (pela secao da prova) -> correcoes/unimontes_materia.json (usado pela classificacao do roda_lote.py)
    MAT={"LÍNGUA PORTUGUESA":"portugues","LITERATURA BRASILEIRA":"literatura","LÍNGUA INGLESA":"ingles","BIOLOGIA":"biologia","QUÍMICA":"quimica","FÍSICA":"fisica","MATEMÁTICA":"matematica",
         "HISTÓRIA":"historia","GEOGRAFIA":"geografia","FILOSOFIA":"filosofia","SOCIOLOGIA":"sociologia"}
    mf=R+"/ferramentas_nuvem/fabrica/correcoes/unimontes_materia.json"; M=json.load(open(mf)) if os.path.exists(mf) else {}
    for q,c in zip(Q,sec):
        nm=c["secao"]; m_="espanhol" if (c["idioma"]=="espanhol" or "ESPANHOL" in nm) else ("ingles" if "INGL" in nm else MAT.get(nm))
        if m_ is None: raise SystemExit(f"secao sem materia: {nm}")
        M[q["id"]]=m_
    json.dump(M,open(mf,"w"),ensure_ascii=False,indent=1)
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print("==",pid,len(Q),"textos-base:",len(T))
    for t in T: print("   ",t["id"],"Q",t["questoes"][0][-3:],"..",t["questoes"][-1][-3:],"(%d)"%len(t["questoes"]),"imgs",len(t["imagens"]),("!!"+t["alertas"][0]) if t["alertas"] else "",repr(t["texto"][:60]))
    for e in BASE:
        if not e["tid"]: print("    SEM ALVO:",e["b"]["src"],repr(e["b"]["instr"][:70]))
if __name__=="__main__":
    for p in (sys.argv[1:] or PIDS): main(p)

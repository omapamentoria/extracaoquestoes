# PUC-MG passo 1: texto-base (lido do PDF por posicao, tb.py) posto no comeco de TODAS as questoes da faixa; vazamento do texto-base
# (que o extrator deixou em apos_alternativas ou no comeco do enunciado) retirado; cabecalho "Q U E S T A O n" tirado; idioma ingles/espanhol.
# Parte sempre de questoes.orig.json (copia do que o extrator gravou) -> idempotente. Uso: 01_textos_base.py PID...
import json,re,sys,os,shutil,copy
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_pucmg"]
from catalogo import CAT
import tb
CAPS=lambda t:(lambda L:len(L)>0 and sum(c.isupper() for c in L)/len(L)>=0.7)([c for c in t if c.isalpha()])
RF=re.compile(r"(?i)QUEST(?:ÕES|OES|ÃO|AO)\s+(?:DE\s+)?0*(\d{1,2})(?:\s*(A|E)\s*0*(\d{1,2}))?")
def corpo(linhas):
    """linhas do bloco -> (titulo, label, linhas restantes)"""
    L=list(linhas); tit=None
    while L and re.match(r"^PROVA DE ",L[0]["t"]): tit=L[0]["t"]; L=L[1:]
    k=next((i for i,x in enumerate(L[:5]) if RF.search(x["t"]) and re.search(r"(?i)quest|cuesti",x["t"])),None)
    if k is None and tit and re.search(r"ESPANHOL|INGLÊS",tit) and L:
        k=0
    lab=[]
    if k is not None:
        while k>0 and CAPS(L[k-1]["t"]): k-=1
        i=k
        while i<len(L) and len(lab)<3:
            lab.append(L[i]["t"]); i+=1
            if lab[-1].rstrip().endswith((".",":")): break
        L=L[:0]+L[i:] if k==0 else L[:0]+L[i:]
        if k>0:
            pass
    return tit," ".join(lab),L
def para_md(L):
    if not L: return ""
    poema=any(x["col"] for x in L) or sum(1 for x in L if len(x["t"])<48)>0.6*len(L)
    out=[]; cur=""; ant=None; esp=[]
    for x in L: 
        if ant is not None and x["p"]==ant["p"]: esp.append(x["top"]-ant["top"])
        ant=x
    med=sorted(esp)[len(esp)//2] if esp else 12
    ant=None; xmin=min(x["x0"] for x in L)
    for x in L:
        novo=ant is None or x["p"]!=ant["p"] and False
        gap=ant is not None and x["p"]==ant["p"] and x["top"]-ant["top"]>1.5*med and x["col"]==ant["col"]
        if poema:
            if ant is not None and (gap or x["col"]!=ant["col"] or x["p"]!=ant["p"] and x["col"]==0 and False): out.append(cur.rstrip("  \n")); cur=""
            cur+=x["t"]+"  \n"
        else:
            ind=x["x0"]>=xmin+15
            if ant is not None and (gap or ind) and cur: out.append(cur.strip()); cur=""
            if cur.endswith("-") and x["t"][:1].islower(): cur=cur[:-1]+x["t"]
            else: cur=(cur+" "+x["t"]) if cur else x["t"]
        ant=x
    if cur.strip(): out.append(cur.strip("  \n").strip() if not poema else cur.rstrip("  \n"))
    return "\n\n".join(o.replace("­","") for o in out)
def norm(t): return re.sub(r"[^0-9a-zà-ÿ]","",t.lower())
def corta(S,primeira):
    """tira de S tudo que vem antes da primeira linha real do enunciado; devolve (S, marcadores {{img}} do trecho cortado, achou)"""
    alvo=norm(primeira)[:22]
    if len(alvo)<8: return S,[],False
    chars=[(c.lower(),i) for i,c in enumerate(S) if c.isalnum()]; plano="".join(c for c,_ in chars)
    k=plano.find(alvo)
    if k<0: return S,[],False
    i=chars[k][1]
    while i>0 and S[i-1] in "*_ <u>/\\(": i-=1
    pref=S[:i]; imgs=re.findall(r"\{\{img:\d+\}\}",pref)
    return S[i:].lstrip("\n"),imgs,True

def _mk(q): return {int(m) for m in re.findall(r"\{\{img:(\d+)\}\}",q["enunciado"]+json.dumps(q["alternativas"])+(q.get("apos_alternativas") or ""))}
def _renum(q,fica):
    nova={im["id"]:j for j,im in enumerate(fica,1)}
    ren=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%nova[int(m.group(1))] if int(m.group(1)) in nova else "",t or "")
    for im in fica: im["id"]=nova[im["id"]]
    q["imagens"]=fica; q["enunciado"]=ren(q["enunciado"]); q["apos_alternativas"]=ren(q.get("apos_alternativas"))
    for a in q["alternativas"]: a["texto"]=ren(a["texto"])
def leva_imagens(qs,k0,idx,linhas,d):
    """imagens sem marcador da questao dona (k0-1) que ficam na regiao do bloco: vao para o bloco (copiadas em cada questao alvo). Devolve texto de marcadores por indice."""
    if k0<1 or not idx: return {}
    dono=qs[k0-1]; mk={int(m) for m in re.findall(r"\{\{img:(\d+)\}\}",dono["enunciado"]+json.dumps(dono["alternativas"]))}; p0,t0=linhas[0]["p"],linhas[0]["top"]; p1,t1=linhas[-1]["p"],linhas[-1]["top"]
    mov=[im for im in dono["imagens"] if im["id"] not in mk and (im["pagina"]>p0 or (im["pagina"]==p0 and im["bbox"][1]>=t0-8)) and (im["pagina"]<p1 or (im["pagina"]==p1 and im["bbox"][1]<=t1+160)) and (im["bbox"][3]-im["bbox"][1])>=12]
    if not mov: return {}
    out={j:"" for j in idx}
    for j in idx:
        q=qs[j]
        for im in mov:
            novo=max([i["id"] for i in q["imagens"]],default=0)+1
            nome=f"img/{q['cod']}_blk{im['id']}.png"; shutil.copy(d+im["arquivo"],d+nome)
            q["imagens"].append({"id":novo,"arquivo":nome,"pagina":im["pagina"],"bbox":im["bbox"]}); out[j]+="\n\n{{img:%d}}"%novo
    _renum(dono,[im for im in dono["imagens"] if im not in mov])
    return out
def processa(pid):
    c=CAT[pid]; d=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/"
    if not os.path.exists(d+"questoes.orig.json"): shutil.copy(d+"questoes.json",d+"questoes.orig.json")
    qs=json.load(open(d+"questoes.orig.json")); Q,B=tb.analisa(R+"/"+c["caminho"])
    assert len(Q)==len(qs),(pid,len(Q),len(qs))
    rel={"pid":pid,"sem_corte":[],"blocos":[]}
    for i,(q,h) in enumerate(zip(qs,Q)):
        hw=re.sub(r"\s","",h["hw"] or "") if h["hw"] else ""
        q["idioma"]="espanhol" if re.match(r"(?i)^(CUEST|PREG)",hw) else ("inglês" if re.match(r"(?i)^QUESTION",hw) else q.get("idioma"))
        q["_i"]=i
        suf={"inglês":"-ING","espanhol":"-ESP"}.get(q.get("idioma"),"")
        q["cod"]=f"Q{q['numero']:03d}{suf}"; q["id"]=f"{pid}-{q['cod']}"
        S=q["enunciado"]
        # cabecalho solto no comeco
        S=re.sub(r"\A(\s*\{\{img:\d+\}\}\s*)?\**\s*(?:Q ?U ?E ?S ?T ?[ÃA] ?O|Q ?U ?E ?S ?T ?I ?O ?N|C ?U ?E ?S ?T ?I ?[ÓO] ?N|P ?R ?E ?G ?U ?N ?T ?A)\s+[\d ]+\**\s*",lambda m:(m.group(1) or ""),S)
        pri=h["stm"][0] if h["stm"] else ""
        S2,imgs,ok=corta(S,pri)
        if ok and S2!=S:
            S=(" ".join(imgs)+"\n\n" if imgs else "")+S2
        elif not ok and i>=0: rel["sem_corte"].append(q["numero"])
        q["enunciado"]=S.lstrip("\n")
    # blocos
    ordem_idioma=[q.get("idioma") for q in qs]
    for b in B:
        tit,lab,L=corpo(b["linhas"])
        if not L and not lab: 
            # so titulo (PROVA DE X): nada a fazer, mas o vazamento em apos fica limpo
            if b["antes"]>0: qs[b["antes"]-1]["apos_alternativas"]=""
            continue
        k0=b["antes"]; alltxt=" ".join(x["t"] for x in b["linhas"])
        if re.search(r"R ?A ?S ?C ?U ?N ?H ?O|[Rr]edij|texto dissertativo|Assumindo o ponto de vista|produção de texto",alltxt):
            if k0>0: qs[k0-1]["apos_alternativas"]=""
            rel["blocos"].append({"antes":k0,"redacao_descartada":alltxt[:50]}); continue
        body=para_md(L)
        m=RF.search(lab)
        if m:
            a=int(m.group(1)); z=int(m.group(3)) if m.group(3) else a
            alvos=list(range(a,z+1)) if (m.group(2) or "").upper()=="A" else [a]+([z] if m.group(3) else [])
            idx=[j for j in range(len(qs)) if qs[j]["numero"] in alvos and j>=k0 and (j<k0+len(alvos)+6)]
            # fica com a primeira ocorrencia de cada numero a partir do bloco; idioma: o do 1o alvo
            if idx:
                id0=qs[idx[0]].get("idioma"); idx=[j for j in idx if qs[j].get("idioma")==id0]
        else:
            le_=bool(tit and re.search(r"ESPANHOL|INGLÊS",tit))
            if not le_:
                idx=[k0] if k0<len(qs) else []
                rel["blocos"].append({"antes":k0,"SEM_ROTULO":True,"proxima":qs[k0]["numero"] if idx else None,"chars":len(body),"ini":body[:60]})
                if not idx:
                    if k0>0 and re.search(r"DESTACAR E CONFERIR|gabarito|GABARITO",alltxt):
                        qa=qs[k0-1]; mk={int(m) for m in re.findall(r"\{\{img:(\d+)\}\}",qa.get("apos_alternativas") or "")}
                        qa["apos_alternativas"]=""
                        if mk:   # imagens da folha destacavel (cartela do gabarito) saem; as outras sao renumeradas
                            fica=[im for im in qa["imagens"] if im["id"] not in mk]; nova={im["id"]:j for j,im in enumerate(fica,1)}
                            ren=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%nova[int(m.group(1))] if int(m.group(1)) in nova else "",t or "")
                            for im in fica: im["id"]=nova[im["id"]]
                            qa["imagens"]=fica; qa["enunciado"]=ren(qa["enunciado"])
                            for a in qa["alternativas"]: a["texto"]=ren(a["texto"])   # folha de respostas destacavel do caderno
                    continue
                txt=body
                im_=leva_imagens(qs,k0,idx,b["linhas"],d)
                for j in idx:
                    if norm(txt)[:30] not in norm(qs[j]["enunciado"]) or im_.get(j): qs[j]["enunciado"]=txt+im_.get(j,"")+"\n\n"+qs[j]["enunciado"]
                if k0>0: qs[k0-1]["apos_alternativas"]=""
                continue
            nxt=[bb["antes"] for bb in B if bb["antes"]>k0 and (re.search(r"[A-Za-z]",''.join(x["t"] for x in bb["linhas"][:3])) and not (len(bb["linhas"])==1 and re.match(r"PROVA DE",bb["linhas"][0]["t"])))]
            fim=min(nxt) if nxt else len(qs)
            idx=list(range(k0,fim))
        if not idx: rel["blocos"].append({"antes":k0,"ERRO":"sem alvo","lab":lab[:60]}); continue
        txt=((lab+"\n\n") if lab else "")+body
        im_=leva_imagens(qs,k0,idx,b["linhas"],d)
        for j in idx: qs[j]["enunciado"]=txt+im_.get(j,"")+"\n\n"+qs[j]["enunciado"]
        if k0>0: qs[k0-1]["apos_alternativas"]=""
        rel["blocos"].append({"antes":k0,"faixa":[qs[j]["numero"] for j in idx],"idioma":qs[idx[0]].get("idioma"),"lab":lab[:50],"chars":len(txt)})
    # vazamento: texto de um bloco ainda dentro de algum enunciado/apos
    for b in B:
        for ln in (b["linhas"][len(b["linhas"])//2],b["linhas"][-1]):
            alvo=norm(ln["t"])[:25]
            if len(alvo)<15: continue
            for q in qs:
                tot=norm(q["enunciado"]+(q.get("apos_alternativas") or ""))
                # ocorrencias alem das do proprio texto-base posto de proposito
                if tot.count(alvo)>sum(1 for bb in rel["blocos"] if bb.get("faixa") and q["numero"] in bb["faixa"] and bb["antes"]==b["antes"]):
                    rel.setdefault("vazamento",[]).append((q["numero"],ln["t"][:30]))
    for q in qs:   # imagem sem marcador e fina (filete/linha da pagina) nao e figura
        mk=_mk(q); fica=[im for im in q["imagens"] if im["id"] in mk or (im["bbox"][3]-im["bbox"][1])>=12]
        if len(fica)!=len(q["imagens"]): _renum(q,fica)
    for q in qs:
        usados=[int(k) for k in re.findall(r"\{\{fonte:(\d+)\}\}",q["enunciado"]+(q.get("apos_alternativas") or ""))]
        if len(set(usados))!=len(q.get("fontes",[])):
            nova={}; fs=[]
            for k in sorted(set(usados)):
                if 1<=k<=len(q["fontes"]): fs.append(q["fontes"][k-1]); nova[k]=len(fs)
            ren=lambda t:re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%d}}"%nova[int(m.group(1))] if int(m.group(1)) in nova else "",t or "")
            q["enunciado"]=ren(q["enunciado"]); q["apos_alternativas"]=ren(q.get("apos_alternativas")); q["fontes"]=fs
        q["alertas"]=[a for a in q.get("alertas",[]) if not a.startswith("há texto depois das alternativas")]
        q.pop("_i",None)
    json.dump(qs,open(d+"questoes.json","w"),ensure_ascii=False,indent=1)
    return rel
if __name__=="__main__":
    for pid in sys.argv[1:]:
        r=processa(pid); print(pid,"sem corte:",r["sem_corte"],"VAZ:",r.get("vazamento")); [print("  ",b) for b in r["blocos"]]

# Correcoes feitas a mao (correcoes/<ano>.json): carregar e aplicar numa questao montada pelo integra.py
import json,re
def carrega(caminhos):
    corr={}
    for _c in caminhos.split(","):
        for k,v in json.load(open(_c)).items():
            if k in ("_area","_casa","_pares","_par","_edicao_banco","_nao_casa"): corr.setdefault(k,{}).update(v)
            else: corr[k]=v
    return corr
def _sub1(a,b,t,o):
    # exatamente 1 trecho nao vazio (um regex que termina em .*\\Z casa tambem o vazio no fim: nao conta)
    ms=[m for m in re.finditer(a,t) if m.group(0)]
    if not ms and (a in (r"\A",r"\Z") or (t=="" and a==r"(?s)\A.*\Z")): ms=[re.search(a,t)]   # enunciado vazio (questao nao extraida): o texto inteiro entra
    assert len(ms)==1,(o,a)
    m=ms[0]; return t[:m.start()]+b+t[m.end():]
def aplica(r,corr):
    _aplica_q(r,corr)
    if corr.get("_junta_linhas_global"):   # linha partida no meio da frase ("\n\n" no lugar do espaco): junta quando o de cima nao fecha frase e o de baixo comeca minusculo
        j=lambda t:re.sub(r"(?<=[^\n.!?:;\u201d\")\]>}|*_ ])\n\n(?=[a-z\u00e0-\u00fa])"," ",t or "")
        r["statement"]=j(r["statement"]); r["apos_alternativas"]=j(r.get("apos_alternativas",""))
    if corr.get("_remove_banner_imgs"): _tira_banners(r)
def _tira_banners(r):
    """cabecalho 'QUESTAO NN' (faixa larga e baixa) que o extrator pega como imagem: sai (opt-in: correcoes/<lote>.json "_remove_banner_imgs": true)"""
    from PIL import Image
    src=r.get("imagens_src") or []
    def eh(p):
        w,h=Image.open(p).size; return w>=1000 and 120<=h<=150 and w/h>7
    ban=[k for k,p in enumerate(src,1) if isinstance(p,str) and eh(p)]
    if not ban: return
    fica=[k for k in range(1,len(src)+1) if k not in ban]; nova={str(k):str(j) for j,k in enumerate(fica,1)}
    r["imagens_src"]=[src[k-1] for k in fica]
    ren=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%s}}"%nova[m.group(1)] if m.group(1) in nova else "",t or "")
    r["statement"]=re.sub(r"\n{3,}","\n\n",ren(r["statement"])).strip(); r["apos_alternativas"]=ren(r.get("apos_alternativas",""))
    for x in r["alternativas"]: x["texto"]=ren(x["texto"]).strip()
def _aplica_q(r,corr):
    c=corr.get(r["origem_texto"])
    if not c: return
    for a,b in c.get("statement_sub",[]):
        n=re.subn(a,lambda m,b=b:b if m.group(0) or not _ja else "",r["statement"]) if False else _sub1(a,b,r["statement"],r["origem_texto"]); r["statement"]=n
    for L,_ps in c.get("alt_sub",{}).items():
        for (a,b) in (_ps if _ps and isinstance(_ps[0],list) else [_ps]):   # um par [regex,texto] ou uma lista de pares (aplicados em sequência)
            for x in r["alternativas"]:
                if x["letra"]==L: n=re.subn(a,lambda m,b=b:b,x["texto"]); assert n[1]==1,(r["origem_texto"],L); x["texto"]=n[0]
    for a,b in c.get("texto_sub",[]):   # troca em todo o texto da questao (enunciado, alternativas, apos); se nao achar, ja estava certo
        n=0
        for campo in ("statement","apos_alternativas"):
            r[campo],k=re.subn(a,lambda m,b=b:b,r.get(campo,"") or ""); n+=k
        for x in r["alternativas"]: x["texto"],k=re.subn(a,lambda m,b=b:b,x["texto"]); n+=k
    if c.get("junta_paragrafos"):   # linha partida no meio da frase (o extrator pôs "\n\n" no lugar do espaço): junta quando o parágrafo de cima é longo e não termina frase
        def _j(t):
            ps=(t or "").split("\n\n"); out=[]
            for p_ in ps:
                if out and len(out[-1].split("\n")[-1])>=60 and not re.search(r"[.:;!?”\")»…\]>}]$",out[-1].rstrip()) and re.match(r"[a-zà-ú]",p_) and not out[-1].rstrip().endswith("  "):
                    out[-1]=out[-1].rstrip()+" "+p_
                else: out.append(p_)
            return "\n\n".join(out)
        r["statement"]=_j(r["statement"]); r["apos_alternativas"]=_j(r.get("apos_alternativas",""))
    if "alternativas_lista" in c:   # lista inteira (quando o extrator criou alternativas a mais, ex.: itens a), b), c) do texto)
        r["alternativas"]=[{"letra":L,"texto":t} for L,t in c["alternativas_lista"]]
    for L,t in c.get("alternativas",{}).items():
        if t is None: continue   # None = nao mexe nesta alternativa
        for x in r["alternativas"]:
            if x["letra"]==L: x["texto"]=t
        if L not in [x["letra"] for x in r["alternativas"]]:   # alternativa que o extrator nao criou (ex.: alternativas desenhadas): entra na ordem
            r["alternativas"].append({"letra":L,"texto":t}); r["alternativas"].sort(key=lambda x:x["letra"])
    if "remove_imagens" in c:   # imagem que e pedaco de formula ja transcrita: sai e as outras sao renumeradas
        fica=[k for k in range(1,len(r["imagens_src"])+1) if k not in c["remove_imagens"]]; nova={str(k):str(j) for j,k in enumerate(fica,1)}
        r["imagens_src"]=[r["imagens_src"][k-1] for k in fica]
        ren=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%s}}"%nova[m.group(1)] if m.group(1) in nova else "",t)
        r["statement"]=ren(r["statement"]); r["apos_alternativas"]=ren(r.get("apos_alternativas",""))
        for x in r["alternativas"]: x["texto"]=ren(x["texto"])
    if "imagens_extra" in c:   # recortes da pagina feitos a mao (alternativa desenhada sem imagem): {{imgx:N}} = N-esimo recorte
        base=len(r["imagens_src"]); r["imagens_src"]=r["imagens_src"]+list(c["imagens_extra"])
        cv=lambda t:re.sub(r"\{\{imgx:(\d+)\}\}",lambda m:"{{img:%d}}"%(base+int(m.group(1))),t or "")
        r["statement"]=cv(r["statement"]); r["apos_alternativas"]=cv(r.get("apos_alternativas",""))
        for x in r["alternativas"]: x["texto"]=cv(x["texto"])
    if "apos_alternativas" in c: r["apos_alternativas"]=c["apos_alternativas"]
    if "fontes" in c: r["fontes"]=c["fontes"]
    if "descarta_inicio" in c:   # N primeiros paragrafos do enunciado sao texto-base de OUTRAS questoes (colado pelo extrator): saem, com suas fontes e imagens
        ps=r["statement"].split("\n\n"); gone="\n\n".join(ps[:c["descarta_inicio"]]); rest="\n\n".join(ps[c["descarta_inicio"]:])
        usadas_f=sorted({int(k) for k in re.findall(r"\{\{fonte:(\d+)\}\}",rest)}); mf={str(k):str(j) for j,k in enumerate(usadas_f,1)}
        r["fontes"]=[r["fontes"][k-1] for k in usadas_f if k-1<len(r["fontes"])]
        todos=lambda t:{int(k) for k in re.findall(r"\{\{img:(\d+)\}\}",t)}
        resto_i=todos(rest)|todos(r.get("apos_alternativas",""))|set().union(*[todos(x["texto"]) for x in r["alternativas"]]) if r["alternativas"] else todos(rest)|todos(r.get("apos_alternativas",""))
        fica=[k for k in range(1,len(r["imagens_src"])+1) if k in resto_i]; ni={str(k):str(j) for j,k in enumerate(fica,1)}
        r["imagens_src"]=[r["imagens_src"][k-1] for k in fica]
        rn=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%s}}"%ni[m.group(1)] if m.group(1) in ni else "",re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%s}}"%mf[m.group(1)] if m.group(1) in mf else "",t))
        r["statement"]=rn(rest); r["apos_alternativas"]=rn(r.get("apos_alternativas",""))
        for x in r["alternativas"]: x["texto"]=rn(x["texto"])
    r["alertas"]=[]

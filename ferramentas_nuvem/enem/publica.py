# Grava no Banco-de-questoes a prova inteira do ENEM (saida do integra.py), sem mexer no texto das questoes que ja existem.
#  - questao que ja estava no banco: mesmo id, texto, imagens, comentario e classificacao; passa a ter o numero, o arquivo e
#    os campos da prova completa da cor escolhida (prova_completa, prova_completa_cor, prova_completa_ordem);
#    se o gabarito oficial da cor escolhida for diferente, vale o oficial e o comentario sai (lista a refazer).
#  - questao nova: id novo (depois do maior id do banco), imagens em WebP em imagens/, parte banco_parte_28.json em diante.
# Uso: publica.py <Banco-de-questoes> <correcoes.json> <int_*.json>...
import json,glob,os,re,sys,cv2,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from espacos import Espacos
from corr import aplica as _aplica
DEST,CORR=sys.argv[1:3]; INTS=sys.argv[3:]
R="/home/user/extracaoquestoes"
from catalogo import CAT
corr={}
for _c in CORR.split(","):
    for k,v in json.load(open(_c)).items():
        if k in ("_area","_casa","_reextrai","_fora","_substitui","_edicao_banco"): corr.setdefault(k,{}).update(v)
        else: corr[k]=v
PARTES=sorted(glob.glob(DEST+"/final/partes/banco_parte_*.json"))
dados={f:json.load(open(f)) for f in PARTES}
fmt={f:(open(f).read().count("\n")<=1) for f in PARTES}     # True = compacto numa linha
idx={q["id"]:(f,q) for f in PARTES for q in dados[f]}
PROPRIO_DESDE=121560
prox=max([max(idx)+1,int(os.environ.get("ID_BASE","0"))])
if os.environ.get("ID_FAIXA"):   # faixa propria (ex.: 370000-389999): comeca em ID_BASE e pula os ids ja usados, sem ir para cima do maior id do banco
    prox=int(os.environ["ID_BASE"])
    while prox in idx: prox+=1
VAZIO={"passos_raciocinio":[],"analise_correta_titulo":"","analise_correta_texto":"","analise_incorretas_intro":"","analise_incorretas":[],
       "quadro_resumo":[],"leve_para_prova":"","flashcards":[]}
def area_cod(t):
    t=(t or "").upper()
    return "naturezas" if "NATUREZA" in t else "humanas" if "HUMANAS" in t else "exatas" if "MATEM" in t else "linguagens" if "LINGUAGENS" in t else ""
def aplica(r): return _aplica(r,corr)
def defeitos(q,imgs=None):
    """defeitos de extracao detectaveis sem olhar o PDF"""
    from espacos import grudadas
    alts=q["alternativas"]; t=json.dumps([q["statement"],alts,q.get("apos_alternativas","")],ensure_ascii=False)
    d=[]
    if "(cid:" in t or re.search(r"[\ue000-\uf8ff]",t): d.append("símbolo sem tradução")
    if grudadas(t): d.append("palavras grudadas")
    if "teXto" in t: d.append("versalete")
    if re.search(r"E SUAS TECNOLOGIAS\s+Questões",t): d.append("título de área no texto")
    if [a["letra"] for a in alts] not in (list("ABCDE"),list("ABCD")): d.append("alternativas fora do padrão")
    if any(not a["texto"].strip() for a in alts): d.append("alternativa vazia")
    if not re.sub(r"\{\{[^}]+\}\}","",q["statement"]).strip() and not (imgs if imgs is not None else q.get("imagens")): d.append("enunciado vazio")
    if any(re.search(r"(^|\n)\s*\(?[A-E]\)\s+\S",a["texto"]) for a in alts): d.append("alternativa com outra alternativa dentro")
    if re.search(r"\n\s*\(?A\)\s.+\n\s*\(?B\)\s",q["statement"]): d.append("alternativas dentro do enunciado")
    n=len(q.get("imagens") or []) if imgs is None else imgs
    refs={int(x) for x in re.findall(r"\{\{img:(\d+)\}\}",t)}
    if refs!=set(range(1,n+1)): d.append("imagens desencontradas do texto")
    return d
def webp(src,nome):
    os.makedirs(DEST+"/imagens",exist_ok=True); alvo=DEST+"/imagens/"+nome
    im=cv2.imread(src,cv2.IMREAD_UNCHANGED)
    if im.ndim==3 and im.shape[2]==4: a=im[:,:,3:4]/255.0; im=(im[:,:,:3]*a+255*(1-a)).astype("uint8")
    if im.shape[1]>1000: im=cv2.resize(im,(1000,max(1,int(im.shape[0]*1000/im.shape[1]))),interpolation=cv2.INTER_AREA)
    assert cv2.imwrite(alvo,im,[cv2.IMWRITE_WEBP_QUALITY,85]); return nome
nova_parte=DEST+"/final/partes/banco_parte_%s.json"%os.environ.get("PARTE","28")
if nova_parte not in dados: dados[nova_parte]=[]; fmt[nova_parte]=True
# questoes desta frente ja publicadas: as de prova completa e, na fabrica v2, as publicadas antes de a prova ficar completa
# (mesma prova destes int_*.json): numa nova rodada mantem o id
PIDS={json.load(open(ij))["pid"] for ij in INTS}
proprios={q.get("origem_texto"):(f,q) for f in dados for q in dados[f] if q["id"]>=PROPRIO_DESDE and (q.get("prova_completa") or (q.get("origem_texto") or "").split("-")[0] in PIDS)}
rel=collections.Counter(); refazer=[]; novos_ids=[]; mexidos={nova_parte}; substituidos=set(); espacadas=[]; reextraidas=[]; ver=[]
FORA=corr.get("_fora",{})   # questao que fica fora da prova completa (incerta: gabarito oficial contra o conteudo), com motivo
for ij in INTS:
    d=json.load(open(ij)); c=CAT[d["pid"]]; ESP=Espacos(R+"/"+c["caminho"])
    for a,b,nome_area in corr.get("_area",{}).get(d["pid"],[]):
        for r in d["novas"]+[x["registro"] for x in d["casadas"]]:
            if a<=r["numero"]<=b: r["area_prova"]=nome_area
    CASA=c.get("instituicao"); SAS=CASA in ("SAS","Hexag"); SAS_N=__import__("catalogo").sas_n(d["pid"]) if SAS else ""
    if SAS and c.get("grupo")=="SIMULADO_ENEM" and d["pid"] not in corr.get("_area",{}):   # o extrator erra a area do simulado: pela numeracao do ENEM (1-45 LC [+5 do outro idioma], 46-90 CH, 91-135 CN, 136-180 MT)
        _AR=[(45,"LINGUAGENS, CÓDIGOS E SUAS TECNOLOGIAS"),(90,"CIÊNCIAS HUMANAS E SUAS TECNOLOGIAS"),(135,"CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS"),(180,"MATEMÁTICA E SUAS TECNOLOGIAS")]
        for r in d["novas"]+[x["registro"] for x in d["casadas"]]: r["area_prova"]=next((n_ for m_,n_ in _AR if int(r["numero"])<=m_),r["area_prova"])
    cont=collections.Counter(r["area_prova"] for r in d["novas"]+[x["registro"] for x in d["casadas"]])
    fora_=[r for r in d["novas"]+[x["registro"] for x in d["casadas"]] if r["origem_texto"] in FORA]
    if fora_: print(d["pid"],"fora da prova completa (ver motivo em _fora):",[r["origem_texto"] for r in fora_]); rel["fora da prova completa (incertas)"]+=len(fora_)
    # fabrica v2 (roda_lote.py): questoes pendentes (com alerta do extrator) nao sao publicadas; a prova so ganha os campos
    # prova_completa* quando nao ha nenhuma pendente ("prova_completa": false no int_*.json)
    PEND=set(d.get("pendentes",[])); COMPLETA=d.get("prova_completa",True)
    if PEND: rel["pendentes (não publicadas)"]+=len(PEND)
    PEND_CAS=[x for x in d["casadas"] if x["origem_texto"] in set(FORA)|PEND] if c.get("instituicao")=="Hexag" else []   # Hexag: a questao antiga que ficou pendente (texto) tem o gabarito conferido do mesmo jeito
    d["novas"]=[r for r in d["novas"] if r["origem_texto"] not in set(FORA)|PEND]; d["casadas"]=[x for x in d["casadas"] if x["origem_texto"] not in set(FORA)|PEND]
    # ENEM 2009+: areas de 45 questoes (ou 50 no dia com idioma); ENEM 1998-2008: prova unica de 63, sem area no caderno
    if c["vestibular"]=="ENEM" and int(c["ano"])>=2009: assert all((v<=50) if SAS else (v in (45,50)) for v in cont.values()), ("áreas com contagem estranha",d["pid"],cont)   # SAS: questao nao extraida deixa a prova sem selo (nao_extraidas), nao barra a publicacao das outras
    def esp(q):
        k=0
        for campo in ("statement","apos_alternativas"):
            q[campo],n=ESP.corrige(q.get(campo) or ""); k+=n
            q[campo],n=re.subn(r"\bteXto\b","TEXTO",q[campo]); k+=n     # versalete lido errado
        for a in q["alternativas"]: a["texto"],n=ESP.corrige(a["texto"]); k+=n
        return k
    # padrao da plataforma: "EXAME ANO edicao - dia N - caderno cor" (cor em minusculo, masculino); prova de dia unico = dia 1
    COR={"amarela":"amarelo","branca":"branco","rosa":"rosa"}; cor_=COR.get(c["caderno"].lower(),c["caderno"].lower()); c=dict(c,caderno=cor_,edicao=c.get("edicao") or "regular"); EXAME=c["vestibular"].upper()
    nome=f"ENEM {c['ano']} {c['edicao']} - dia {c.get('dia') or 1} - caderno {cor_}"
    if c["vestibular"]!="ENEM": nome=f"{c['vestibular'].upper()} {c['ano']} {c['edicao']} - dia {c.get('dia') or 1}"   # padrao aprovado em 30/11: fora do ENEM nao ha caderno de cor (prova_completa_cor fica vazio)
    if SAS: nome=f"{CASA} {c['ano']} simulado {SAS_N} - dia {c.get('dia') or 1}"   # um nome unico por simulado + dia
    if c.get("prova_completa_nome"): nome=c["prova_completa_nome"]   # nome fixo do catalogo (quando "dia N" seria deduzido: UNIOESTE etapas/grupos)
    def num(r): return f"{r['numero']}-{'ING' if r['idioma']=='inglês' else 'ESP'}" if r["idioma"] else str(r["numero"])
    def campos(r): return {"number":num(r),"prova":c["arquivo"],"origem_texto":r["origem_texto"],**({"idioma":r["idioma"]} if r.get("idioma") else {}),**({"prova_completa":nome,
                           "prova_completa_cor":("" if SAS else c["caderno"]),"prova_completa_ordem":r["numero"]} if COMPLETA else {}),**({"tipo_prova":"simulado","instituicao":CASA,"simulado_n":SAS_N,"edicao":f"Simulado {CASA} {SAS_N}"} if SAS else {})}
    def limpa(r):
        aplica(r); esp(r)
        if corr.get("_soft_hifen"):   # hífen suave (U+00AD) do PDF: COM espaço depois = quebra de linha (ênclise mantém o hífen), SEM espaço = hífen da palavra
            _CL={"se","me","te","lhe","lhes","nos","vos","o","a","os","as","lo","la","los","las","no","na","nas"}
            def _sh(t):
                t=re.sub(r"([A-Za-zÀ-ÿ]+)\xad\s+([A-Za-zÀ-ÿ]+)",lambda m:m.group(1)+("-" if m.group(2).lower() in _CL else "")+m.group(2),t or "")
                t=re.sub(r"([A-Za-zÀ-ÿ]+)\xad([A-Za-zÀ-ÿ]+)",lambda m:m.group(1)+"-"+m.group(2),t)
                return t.replace("\xad","")
            r["statement"]=_sh(r["statement"]); r["apos_alternativas"]=_sh(r.get("apos_alternativas",""))
            for a in r["alternativas"]: a["texto"]=_sh(a["texto"])
        TIT=r"\s*\*\*(?:LINGUAGENS|CIÊNCIAS|MATEMÁTICA)[^*]{0,60}TECNOLOGIAS\s+Questões de \d+ a \d+\*\*"
        for a in r["alternativas"]:
            a["texto"],n=re.subn(TIT,"",a["texto"]); rel["título de área retirado"]+=n
        r["apos_alternativas"],n=re.subn(TIT,"",r["apos_alternativas"]); rel["título de área retirado"]+=n
        for a_ in r["alternativas"]:   # '**' solto no fim da alternativa (negrito aberto em outra linha): sai
            t_=a_["texto"].rstrip()
            if t_.count("**")%2==1 and t_.endswith("**"): a_["texto"]=t_[:-2].rstrip(); rel["** solto retirado da alternativa"]+=1
        assert not re.search(r"E SUAS TECNOLOGIAS\s+Questões",json.dumps([r["statement"],r["alternativas"]],ensure_ascii=False)),("título de área",r["origem_texto"])
        assert not any("PENDENTE" in a for a in r["alertas"]), r["origem_texto"]
        assert "(cid:" not in json.dumps(r,ensure_ascii=False), r["origem_texto"]
        assert not re.search(r"[\ue000-\uf8ff]",json.dumps({k:r[k] for k in ("statement","alternativas","apos_alternativas")},ensure_ascii=False)), ("símbolo sem tradução",r["origem_texto"])
    def fixos(r): return {"vestibular":EXAME,"exam":EXAME,"ano":str(c["ano"]),"edicao":c["edicao"],"dia":str(c["dia"] or ""),"formato":"objetiva",
                          "tipo_prova":"simulado" if SAS else "oficial","idioma":r["idioma"],"area_prova":r["area_prova"]}
    for x in d["casadas"]:
        f,q=idx[x["id_banco"]]; r=x["registro"]
        q.update(campos(r)); rel["atualizadas"]+=1; mexidos.add(f)
        if r["area_prova"] and q.get("area_prova")!=r["area_prova"]: rel["area_prova corrigida"]+=1; q["area_prova"]=r["area_prova"]
        if q["id"]>=10000 and (q.get("edicao") or "")!=c["edicao"] and (q.get("edicao") or "") in corr.get("_edicao_banco",{}).get(d["pid"],[]):
            q["edicao"]=c["edicao"]; rel["edição corrigida (estava trocada no banco)"]+=1
        n_esp=esp(q); dv=defeitos(q); limpa(r); dn=defeitos(r,len(r["imagens_src"]))
        # prova marcada em correcoes "_reextrai" (ex.: enfeite do cabecalho publicado como figura): a publicada com imagem
        # a mais que a extracao nova passa a ter o texto e as imagens da extracao nova
        if d["pid"] in corr.get("_reextrai",{}) and x["imgs_banco"]>x["imgs_novo"]: dv=dv+["imagem a mais (enfeite do cabeçalho)"]
        # questao publicada com texto embaralhado que nao da para detectar sozinho (colunas misturadas): correcoes "_substitui"
        if r["origem_texto"] in corr.get("_substitui",{}): dv=dv+["texto embaralhado: "+corr["_substitui"][r["origem_texto"]]]
        substituidos.add(r["origem_texto"])
        if q["id"]<10000:
            # banco antigo (texto copiado de site, sem PDF): passa a ter o texto e as imagens do PDF oficial da cor escolhida
            imgs=[webp(s_,f"{q['id']}_n{k}.webp") for k,s_ in enumerate(r["imagens_src"],1)]
            q.update({"statement":r["statement"],"alternativas":r["alternativas"],"apos_alternativas":r["apos_alternativas"],"fontes":r["fontes"],
                      "imagens":imgs,"tem_imagem":"sim" if imgs else "nao",**fixos(r)})
            rel["banco antigo: texto do PDF oficial"]+=1
        elif corr.get(r["origem_texto"],{}).get("atualiza_texto"):
            # correcao feita a mao que muda o texto de questao ja publicada (ex.: texto-base que estava colado na questao
            # vizinha): texto, fontes e imagens da extracao corrigida; id, gabarito, comentario e classificacao ficam
            imgs=[webp(s_,f"{q['id']}_n{k}.webp") for k,s_ in enumerate(r["imagens_src"],1)]
            q.update({"statement":r["statement"],"alternativas":r["alternativas"],"apos_alternativas":r["apos_alternativas"],"fontes":r["fontes"],
                      "imagens":imgs,"tem_imagem":"sim" if imgs else "nao"})
            rel["antigas com texto corrigido à mão"]+=1
            if corr[r["origem_texto"]].get("apaga_comentario") and q.get("analise_correta_texto"):
                # a questao antiga tinha o texto de OUTRA questao (numeracao trocada): o comentario era dessa outra e sai
                refazer.append({"id":q["id"],"gabarito":r["gabarito"],"gabarito_antigo":q["gabarito"],"motivo":"texto_corrigido","fonte":f"texto do {nome}","tinha_comentario":True})
                q.update(json.loads(json.dumps(VAZIO))); rel["comentário apagado (texto era de outra questão)"]+=1
            if q["gabarito"]!=r["gabarito"]: pass   # o teste de gabarito logo abaixo corrige e apaga o comentario
        elif dv and not dn:
            # questao antiga extraida com erro: texto e imagens da extracao nova (mesmo id, gabarito, comentario e classificacao)
            imgs=[webp(s_,f"{q['id']}_n{k}.webp") for k,s_ in enumerate(r["imagens_src"],1)]
            q.update({"statement":r["statement"],"alternativas":r["alternativas"],"apos_alternativas":r["apos_alternativas"],"fontes":r["fontes"],
                      "imagens":imgs,"tem_imagem":"sim" if imgs else "nao"})
            rel["antigas reextraídas"]+=1; reextraidas.append((q["id"],dv))
            if r["origem_texto"] in corr.get("_substitui",{}) and q.get("analise_correta_texto") and q["gabarito"]==r["gabarito"]:
                # o comentario foi escrito sobre o texto embaralhado: sai e vai para a lista a refazer
                refazer.append({"id":q["id"],"gabarito":r["gabarito"],"gabarito_antigo":q["gabarito"],"motivo":"texto_corrigido","fonte":f"texto do {nome}","tinha_comentario":True})
                q.update(json.loads(json.dumps(VAZIO))); rel["comentário apagado (texto embaralhado corrigido)"]+=1
        elif n_esp: rel["publicadas com palavras grudadas corrigidas"]+=1; espacadas.append(q["id"])
        if dv and dn: rel["antigas com defeito e extração nova também (ver à mão)"]+=1; ver.append((q["id"],dv,dn))
        if q["gabarito"]!=r["gabarito"]:
            refazer.append({"id":q["id"],"gabarito":r["gabarito"],"gabarito_antigo":q["gabarito"],"motivo":"gabarito_corrigido","fonte":f"gabarito oficial do {nome}",
                            "tinha_comentario":bool(q.get("analise_correta_texto"))})
            q["gabarito"]=r["gabarito"]; q.update(json.loads(json.dumps(VAZIO))); rel["gabarito corrigido"]+=1
    for x in PEND_CAS:   # gabarito oficial diferente do antigo: corrige e apaga o comentario, mesmo sem trocar o texto
        f,q=idx[x["id_banco"]]
        _r=x["registro"]
        if _r.get("idioma") and q.get("idioma")!=_r["idioma"]:   # banco antigo rotulou espanhol como inglês nas questões 1-5: idioma, número e origem passam a valer os do PDF
            q.update({"idioma":_r["idioma"],"number":num(_r),"origem_texto":_r["origem_texto"]}); rel["idioma corrigido (questão antiga pendente)"]+=1; mexidos.add(f)
        if x.get("gab_oficial") and x["gab_oficial"] not in ("anulada",) and q["gabarito"]!=x["gab_oficial"]:
            refazer.append({"id":q["id"],"gabarito":x["gab_oficial"],"gabarito_antigo":q["gabarito"],"motivo":"gabarito_corrigido","fonte":f"gabarito oficial do {nome}","tinha_comentario":bool(q.get("analise_correta_texto"))})
            q["gabarito"]=x["gab_oficial"]; q.update(json.loads(json.dumps(VAZIO))); rel["gabarito corrigido (questão antiga pendente de texto)"]+=1; mexidos.add(f)
    for r in d["novas"]:
        limpa(r)
        velho=proprios.get(r["origem_texto"])
        if velho: nid=velho[1]["id"]; rel["novas (id já usado numa rodada anterior)"]+=1
        else: nid=prox; prox+=1
        novos_ids.append(nid)
        imgs=[webp(s,f"{nid}_{k}.webp") for k,s in enumerate(r["imagens_src"],1)]
        q={"id":nid,"exam":EXAME,"prova":c["arquivo"],"ano":str(c["ano"]),"number":num(r),"subject":"","tema_n1":"","tema_n2":"","tema_n3":"","tema_n4":"",
           "statement":r["statement"],"fontes":r["fontes"],"alternativas":r["alternativas"],"apos_alternativas":r["apos_alternativas"],
           "gabarito":r["gabarito"],"tem_imagem":"sim" if imgs else "nao","imagens":imgs,"url":"","vestibular":EXAME,"edicao":c["edicao"],
           "dia":str(c["dia"] or ""),"formato":"objetiva","tipo_prova":"simulado" if SAS else "oficial","instituicao":CASA if SAS else "","simulado_n":SAS_N,"area_prova":r["area_prova"],
           "idioma":r["idioma"],"origem_texto":r["origem_texto"],**json.loads(json.dumps(VAZIO)),"nota_revisao":None,
           "area_codigo":area_cod(r["area_prova"]),"materia_codigo":"","assunto_codigo":"","subassunto_codigo":""}
        q.update(campos(r)); rel["novas"]+=1
        if velho:
            for k in ("area_codigo","materia_codigo","assunto_codigo","subassunto_codigo"):
                if velho[1].get(k): q[k]=velho[1][k]
            for k in VAZIO:
                if velho[1].get(k) and velho[1].get("gabarito")==q["gabarito"]: q[k]=velho[1][k]
            velho[1].clear(); velho[1].update(q); mexidos.add(velho[0])
        else: dados[nova_parte].append(q)
removidas=[]
for o in substituidos:
    if o in proprios:
        f,q=proprios[o]
        if any(x is q for x in dados[f]) and not any(c_["registro"]["origem_texto"]==o and c_["id_banco"]==q["id"] for ij in INTS for c_ in json.load(open(ij))["casadas"]):
            removidas.append(q["id"]); dados[f]=[x for x in dados[f] if x is not q]; mexidos.add(f)
if removidas: print("REMOVIDAS (cópias de questão que já existia no banco antigo):",len(removidas),sorted(removidas)[:10],"…")
for f,L in dados.items():
    if f not in mexidos: continue
    if fmt[f]: json.dump(L,open(f,"w"),ensure_ascii=False)
    else: json.dump(L,open(f,"w"),ensure_ascii=False,indent=0)
if refazer:   # gabarito trocado pelo oficial: comentario apagado -> lista a refazer (como em outubro)
    arq=DEST+"/final/"+os.environ.get("REFAZER","comentarios_a_refazer_2026-11.json")
    lista=json.load(open(arq)) if os.path.exists(arq) else []
    ja={x["id"] for x in lista}; lista+= [x for x in refazer if x["id"] not in ja]
    json.dump(lista,open(arq,"w"),ensure_ascii=False,indent=0)
    print("COMENTÁRIOS A REFAZER (gabarito corrigido):",[(x["id"],x["gabarito_antigo"],"->",x["gabarito"]) for x in refazer])
json.dump({"novos_ids":novos_ids,"removidas":removidas,"refazer":refazer,"espacadas":espacadas,"reextraidas":reextraidas,"ver":ver},open(DEST+"/../publica_saida.json","w"),ensure_ascii=False,indent=0)
print("reextraídas:",reextraidas); print("ver à mão:",ver)
print(dict(rel),"ids novos",novos_ids[:1],"…",novos_ids[-1:])

# Verificacao da fabrica v2, depois do publica.py: para cada prova, as questoes publicadas sao exatamente as prontas
# (as pendentes ficam de fora), sem repeticao, com o gabarito oficial relido do PDF, 5 alternativas, texto, classificacao
# e sem simbolo sem traducao. Prova completa (sem pendentes): tambem os campos prova_completa* em todas.
# Uso: verifica_lote.py <Banco-de-questoes> <pasta com int_<PID>.json> <PID>...
import json,glob,sys,os,re,collections
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica"]
from catalogo import CAT
import gab_uerj,gab_faminas,gab_enem,gab_generico,gab_unicamp,gab_upe,gab_uece,gab_puc,gab_fcm,gab_famema,gab_ufjf
DEST,TMP=sys.argv[1:3]; ok=True
Q=[q for f in glob.glob(DEST+"/final/partes/*.json") for q in json.load(open(f))]
FORA=set(); DECISAO={}
for cf in glob.glob(R+"/ferramentas_nuvem/enem/correcoes/*.json")+glob.glob(R+"/ferramentas_nuvem/fabrica/correcoes/*.json"):
    _j=json.load(open(cf)); FORA|=set(_j.get("_fora",{})); DECISAO.update(_j.get("_gabarito_decisao",{}))
def oficial(pid,nums):
    c=CAT[pid]
    if c.get("instituicao")=="Hexag" and c.get("vestibular")=="ENEM":   # simulados Hexag: resolucao oficial da casa, 3 leituras (gab_hexag.py)
        import gab_hexag; return gab_hexag.le_dia(R+"/"+CAT[(c.get("gabarito_ids") or c.get("resolucao_ids")).split()[0]]["caminho"],int(c.get("dia") or 1))[0] or {}
    if c.get("instituicao")=="SAS":   # simulados SAS: resolucao oficial da casa, releitura B (pdfplumber, gab_sas.py)
        import gab_sas; return gab_sas.le_melhor(R+"/"+CAT[(c.get("gabarito_ids") or c.get("resolucao_ids")).split()[0]]["caminho"])[0] or {}
    if c.get("vestibular")=="PUC-RJ":   # PUC-RJ: marcas lidas do PDF com gabarito (mutirao_pucrj/gabaritos/<PID>.json)
        import json as _j; gg=_j.load(open(R+f"/ferramentas_nuvem/fabrica/mutirao_pucrj/gabaritos/{pid}.json"))["gab"]
        return {(int(k),None):v for k,v in gg.items()}
    if c.get("vestibular")=="PUC-RS" and c.get("ano") in ("2018","2020"):   # PUC-RS 2018 (gabarito em imagem: transcricao visual) e 2020 (leitura B pdfplumber)
        _d=R+"/ferramentas_nuvem/fabrica/mutirao_pucrs"; sys.path.insert(0,_d)
        if c["ano"]=="2018": g_=json.load(open(_d+"/gabarito_2018_visual.json"))["tabelas"][pid]
        else:
            import gab_pucrs_2020 as _g0; g_=_g0.le_B(R+"/"+CAT[(c["gabarito_ids"] or "").split()[0]]["caminho"])
        return {(int(k_.split("-")[0]),{"ESP":"espanhol","ING":"inglês"}.get(k_.split("-")[1] if "-" in k_ else "",None)):v_ for k_,v_ in g_.items()}
    if c.get("vestibular")=="PUC-RS" and (c.get("ano") or "0")>="2021":   # PUC-RS 2021-2024: releitura do PDF oficial (pdfplumber), chave N / N-ESP / N-ING
        sys.path.insert(0,R+"/ferramentas_nuvem/fabrica/mutirao_pucrs"); import gab_pucrs_2124 as _g2
        g_=_g2.le_B(R+"/"+CAT[(c["gabarito_ids"] or "").split()[0]]["caminho"]); out_={}
        for k_,v_ in g_.items():
            n_=int(k_.split("-")[0]); out_[(n_,{"ESP":"espanhol","ING":"inglês"}.get(k_.split("-")[1] if "-" in k_ else "",None))]=v_
        return out_
    if c.get("vestibular")=="PUC-RS" and (c.get("gabarito_ids") or "").startswith("PRS-G"):   # PUC-RS 2016 inverno / 2017 verao: gabarito externo de um dia (gab_pucrs_dia.py, leitura B pdfplumber)
        sys.path.insert(0,R+"/ferramentas_nuvem/fabrica/mutirao_pucrs"); import gab_pucrs_dia as _gd
        g_=_gd.le_B(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"]); idi_="espanhol" if "_ESP" in c["arquivo"] else "inglês" if "_ING" in c["arquivo"] else None
        _gj=json.load(open(R+f"/ferramentas_nuvem/fabrica/mutirao_pucrs/gabaritos/{pid}.json"))["gab"]
        return {(int(n),None):v for (i_,n),v in g_.items() if i_==idi_ and str(n) in _gj}
    if c.get("vestibular")=="PUC-RS" and (c.get("ano") or "0")<"2018":   # PUC-RS 2011-2015: releitura do PDF oficial (pdfplumber, gab_pucrs_1116.py), filtrada por dia/idioma/bloco
        sys.path.insert(0,R+"/ferramentas_nuvem/fabrica/mutirao_pucrs"); import gab_pucrs_1116 as _gp
        g_=_gp.le_B(R+"/"+CAT[(c["gabarito_ids"] or "").split()[0]]["caminho"]); idi_="espanhol" if "_ESP" in c["arquivo"] else "inglês" if "_ING" in c["arquivo"] else None
        _gj=json.load(open(R+f"/ferramentas_nuvem/fabrica/mutirao_pucrs/gabaritos/{pid}.json"))["gab"]
        return {(int(n),None):v for (d_,i_,n),v in g_.items() if d_==int(c["dia"]) and i_==idi_ and str(n) in _gj}
    if c.get("vestibular")=="UNEB" and pid in ("P9504","P9508","P9510"):   # UNEB: tabela do caderno (Prova 1 / Codigo 1) com ing/esp/fra repetidos (gab_uneb.py); frances nao entra no banco
        import gab_uneb
        return {k:v for k,v in gab_uneb.le_pid(R+"/"+CAT[(c["gabarito_ids"] or "").split()[0]]["caminho"],pid).items() if k[1]!="francês"}
    if c.get("vestibular")=="UNIFAL":   # UNIFAL-MG: gab_unifal.py (2025 = foto lida a olho; 2026 = PDF, leitura B pdfplumber)
        import gab_unifal; return gab_unifal.le_b(R+"/"+CAT[(c["gabarito_ids"] or "").split()[0]]["caminho"],None,pid)
    if c.get("vestibular")=="UNAERP":   # UNAERP: tabela por Tipo (gab_unaerp.py); leitura B (pdfplumber)
        import gab_unaerp; return gab_unaerp.le_b(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"],None,pid)
    if c.get("vestibular")=="PUC-PR":   # PUC-PR: destaque ciano (leitura B por pixels) do arquivo definitivo/da propria prova
        import gab_pucpr; return gab_pucpr.le_b_pid(pid)
    if c.get("vestibular")=="FPS":   # FPS: quadro por tipo (gab_fps.py), leitura B (pdftotext -bbox); anulada = "anulada"
        import gab_fps
        return {k:v for k,v in gab_fps.le_b(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"],c.get("tipo_fps")).items()}
    if c.get("vestibular")=="UEMA":   # UEMA: tabela com colunas Inglesa/Espanhola (gab_uema.py); leitura B (pdfplumber)
        import gab_uema; return gab_uema.le_b(R+"/"+CAT[c["gabarito_ids"].split()[0]]["caminho"])
    if c.get("vestibular")=="UFU":   # UFU: tabela por tipo; inglês/espanhol repetem os numeros (gab_ufu.py): o bloco vem da ordem dos rótulos no gabarito
        import gab_ufu
        gp=(c["gabarito_ids"] or "").split()[0]; gpdf=R+"/"+CAT[gp]["caminho"]; g=gab_ufu.le_g(gp,gpdf,gab_ufu.TIPO.get(pid,1),c.get("dia")); ls=gab_ufu.langs_unicas(gpdf); out={}
        for (n,b),v in g.items():
            if b==1: out[(n,None)]=v
            if b>=1 and len(ls)>=b and n in {k for k,bb in g if bb==2}: out[(n,ls[b-1])]=v
        return out
    c=CAT[pid]; g=R+"/"+CAT[(c["gabarito_ids"] or "P9572").split()[0]]["caminho"]; melhor={}
    import gab_puc_sp
    import gab_fuvest
    for le in ((((lambda p,c_:{(n,None):v[0] for n,v in __import__('gab_pucgo').le(p).items()}),)) if CAT[pid].get('vestibular')=='PUC GOIÁS' else ())+((((lambda p,c_:__import__('gab_pucmg').le_pid(p,pid,'B')),) if CAT[pid].get('vestibular')=='PUC-MG' else ())+((((lambda p,c_:__import__('gab_uerr').le_b(p)),) if CAT[pid].get('vestibular')=='UERR' else ())+((lambda p,c_:__import__('gab_urca').le_b(p,int(CAT[pid]['dia']) if (c.get('gabarito_ids') or '').split()[:1]==['P9709'] else None)),) if CAT[pid].get('vestibular')=='URCA' else ())+(((lambda p,c_:__import__('gab_unitins').le_b(p,pid)),) if CAT[pid].get('vestibular')=='UNITINS' else ())+(((lambda p,c_:__import__('gab_unimontes').le(p,pid)),) if CAT[pid].get('vestibular')=='UNIMONTES' else ())+(((lambda p,c_:__import__('gab_uesb').le_b(p)),) if CAT[pid].get('vestibular')=='UESB' else ())+(((lambda p,c_:__import__('gab_ueg').le_b(p)),) if CAT[pid].get('vestibular')=='UEG' else ())+((((lambda p,c_:__import__('gab_unioeste').le_b(p,2 if 'grupo 2' in (CAT[pid].get('prova_completa_nome') or '') else None)),) if CAT[pid].get('vestibular')=='UNIOESTE' else ())+(((lambda p,c_:__import__('gab_uft').le_b(p,c_,pid)),) if CAT[pid].get('vestibular')=='UFT' else ()+((lambda p,c_:__import__('gab_ufsm').le_b(p,{'P8820':0,'P8821':1}.get(pid,0)),) if CAT[pid].get('vestibular')=='UFSM' else ())+((lambda p,c_:__import__('gab_ufms').le_b(p),) if CAT[pid].get('vestibular')=='UFMS' else ())+(((lambda p,c_:__import__('gab_ufrgs').le_b(p,c_,CAT[pid]['arquivo'])),) if CAT[pid].get('vestibular')=='UFRGS' else ())+((lambda p,c_:gab_uerj.le(p),) if CAT[pid].get("vestibular")=="UERJ" else ())+((__import__('gab_ufgd').le,__import__('gab_ufgd').le_b) if CAT[pid].get('vestibular')=='UFGD' else ())+((__import__('gab_ufla').le,__import__('gab_ufla').le_b) if CAT[pid].get('vestibular')=='UFLA' else ())+((gab_ufjf.le_b,gab_ufjf.le) if CAT[pid].get('vestibular')=='UFJF' else ())+((__import__('gab_ufg').le_b,__import__('gab_ufg').le) if CAT[pid].get('vestibular')=='UFG' else ())+((lambda p,c_:gab_fuvest.le(p,gab_fuvest.VERSAO[pid]),) if pid in gab_fuvest.VERSAO else ())+((lambda p,c_:__import__('gab_fatec').le(p),) if pid=='P0841' else ())+((lambda p,c_:__import__('gab_uss').le(p),) if CAT[pid].get('vestibular')=='USS' else ())+((((lambda p,c_:gab_puc_sp.le(p,c_,restart=(pid=="P7026"))),) if CAT[pid].get("vestibular")=="PUC-SP" else ())+((lambda p,c_:gab_famema.le_b(p,gab_famema.TIPO[pid]),) if pid in gab_famema.TIPO else ())+(((lambda p,c_:__import__('gab_anhembi').le(p)),) if pid=='P6022' else ())+((lambda p,c_:gab_puc.le(p,c_,pid),) if pid in gab_puc._spec() else ())+((lambda p,c_:gab_unicamp.le_pid(pid,p),) if pid in gab_unicamp.VERSAO else ())+((gab_uece.le2,) if CAT[pid].get("vestibular")=="UECE" else ())+((gab_fcm.le,) if CAT[pid].get("vestibular")=="FCM-MG" else ())+((gab_faminas.le,) if CAT[pid].get("vestibular")=="FAMINAS" else ())+(((lambda p,c_:__import__("gab_unemat").le(p,c_,pid)),) if CAT[pid].get("vestibular")=="UNEMAT" else ())+(((lambda p,c_:__import__("gab_ufam").le(p)),) if CAT[pid].get("vestibular")=="UFAM" else ())+(gab_upe.le,gab_enem.le,gab_generico.le))))):
        try: gg=le(g,c.get("caderno") or None)
        except (SystemExit,Exception): continue
        if sum(k in gg or (k[0],None) in gg for k in nums)>sum(k in melhor or (k[0],None) in melhor for k in nums): melhor=gg
    return melhor
for pid in sys.argv[3:]:
    d=json.load(open(f"{TMP}/int_{pid}.json"))
    todas={r["origem_texto"]:r for r in d["novas"]+[x["registro"] for x in d["casadas"]]}
    esperado=set(todas)-set(d.get("pendentes",[]))-FORA
    qs=[q for q in Q if (q.get("origem_texto") or "").startswith(pid+"-")]
    cont=collections.Counter(q["origem_texto"] for q in qs); pub=set(cont)
    chave=lambda r:(r["numero"],r["idioma"])
    g=oficial(pid,[chave(r) for r in todas.values()])
    def ofi(o): r=todas.get(o); return None if r is None else g.get(chave(r),g.get((r["numero"],None)))
    falta=sorted(esperado-pub); sobra=sorted(pub-esperado); rep=[o for o,n in cont.items() if n>1]
    gab=[(q["id"],q["gabarito"],ofi(q["origem_texto"])) for q in qs if q["gabarito"]!=ofi(q["origem_texto"]) and not (DECISAO.get(q["origem_texto"]) is not None and DECISAO.get(q["origem_texto"])==q["gabarito"])]
    sem5=[q["id"] for q in qs if [a["letra"] for a in q["alternativas"]] not in (list("ABCDE"),list("ABCD"))]
    vaz=[q["id"] for q in qs if (not q["statement"].strip() and not q.get("imagens")) or any(not a["texto"].strip() for a in q["alternativas"])]
    sub=[q["id"] for q in qs if not q.get("subassunto_codigo")]
    sim=[q["id"] for q in qs if re.search(r"\(cid:|PENDENTE|[-]",json.dumps([q["statement"],q["alternativas"],q.get("apos_alternativas","")],ensure_ascii=False))]
    comp=d.get("prova_completa",True); nomes={q.get("prova_completa") for q in qs}
    pc_ok=(len(nomes)==1 and None not in nomes and sorted(q.get("prova_completa_ordem") for q in qs)==sorted(r["numero"] for o,r in todas.items() if o in esperado)) if comp else nomes<={None,""}
    st="OK" if not (falta or sobra or rep or gab or sem5 or vaz or sub or sim) and pc_ok else "FALHA"; ok&=st=="OK"
    print(f"{st} {pid} publicadas {len(qs)}/{len(esperado)} (pendentes fora {len(d.get('pendentes',[]))}) | prova completa {'sim' if comp else 'não'} {'ok' if pc_ok else 'ERRADA'} | "
          f"faltam {falta[:5]} | sobram {sobra[:5]} | repetidas {rep[:5]} | gabarito ≠ oficial {gab[:5]} | alternativas {sem5[:5]} | vazio {vaz[:5]} | sem classificação {sub[:5]} | símbolo {sim[:5]}")
sys.exit(0 if ok else 1)

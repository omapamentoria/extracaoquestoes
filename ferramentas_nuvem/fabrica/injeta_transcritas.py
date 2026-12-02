#!/usr/bin/env python3
# Questao que o extrator nao achou (numero ilegivel, pagina escaneada...) transcrita lendo a imagem da pagina.
# _banco/transcricoes/<PID>.json -> "_novas": {"5": {"modelo": 4, "enunciado": "...", "alternativas": {"A": "..",..}, "fontes": [], "apos_alternativas": "",
#                                               "imagens": [{"id": 1, "arquivo": "img/Q005_img1.png"}]  (recortes feitos com recorta.py), "nota": "..."}}
# "modelo" = numero de uma questao vizinha ja extraida (copia area, textos-base, idioma, edicao...). O gabarito vem do PDF oficial (gab_upe).
# Roda depois do extrator (roda_lote.py chama); idempotente: troca a questao se ja existir.
import json,os,re,sys,copy,subprocess
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
def run(pid):
    tp=f"{R}/_banco/transcricoes/{pid}.json"
    if not os.path.exists(tp): return 0
    J=json.load(open(tp)); T=J.get("_novas") or {}; ID_=J.get("_idioma") or {}
    if not T and not ID_ and not J.get("_tb"): return 0
    c=CAT[pid]; pasta=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"; qs=json.load(open(pasta+"/questoes.json"))
    # "_idioma": {"18-23": {"None": "inglês", "inglês": "espanhol"}}: o extrator marcou o idioma trocado/ausente nessas questoes (conferido a mao)
    for faixa,mp in ID_.items():
        a_,b_=map(int,faixa.split("-"))
        for q in qs:
            if a_<=q["numero"]<=b_ and str(q.get("idioma")) in mp and not q.get("_idioma_ok"):
                novo=mp[str(q.get("idioma"))]; q["idioma"]=novo; q["_idioma_ok"]=True
                q["id"]=re.sub(r"-(ING|ESP)$","",q["id"])+{"inglês":"-ING","espanhol":"-ESP"}[novo]
                import gab_upe as _gu
                if c.get('vestibular')=='UESB': import gab_uesb as _gu
                _g=_gu.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"]); _o=_g.get((q["numero"],novo))
                if _o is not None: q["gabarito"]=None if _o=="anulada" else _o; q["anulada"]=(_o=="anulada")
    import gab_upe
    if c.get("vestibular")=="PUC-SP":   # PUC-SP: leitor proprio do gabarito (duas letras = anulada, decisao do Matheus)
        import gab_puc_sp; g=gab_puc_sp.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"],None,restart=(pid=="P7026"))
    elif c.get("vestibular")=="UFMS":
        import gab_ufms; g=gab_ufms.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    elif c.get("vestibular")=="UFSM":
        import gab_ufsm; g=gab_ufsm.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"],{"P8820":0,"P8821":1}.get(pid,0))
    elif c.get("vestibular")=="UNEMAT":
        import gab_unemat; g=gab_unemat.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"],None,pid)
    elif c.get("vestibular")=="UNIOESTE":
        import gab_unioeste; g=gab_unioeste.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"],2 if "grupo 2" in (c.get("prova_completa_nome") or "") else None)
    elif c.get("vestibular")=="UESB":
        import gab_uesb; g=gab_uesb.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    elif c.get("vestibular")=="UEMS":
        import gab_uems; g=gab_uems.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    elif c.get("vestibular")=="PUC-RJ":   # gabarito lido das marcas do PDF com gabarito (mutirao_pucrj/gabaritos)
        g={(int(k),None):v for k,v in json.load(open(f"{R}/ferramentas_nuvem/fabrica/mutirao_pucrj/gabaritos/{pid}.json"))["gab"].items()}
    elif c.get("vestibular")=="UEMA":
        import gab_uema; g=gab_uema.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    else: g=gab_upe.le(R+"/"+CAT[CAT[pid]["gabarito_ids"].split()[0]]["caminho"])
    if c.get("vestibular")=="UFMS" and any(isinstance(t,dict) and t.get("idioma") for t in T.values()):
        qs=[x for x in qs if not (x["numero"]<=5 and not x.get("idioma"))]
    n=0
    for num,t in T.items():
        num=int(str(num).split("-")[0]); idi=t.get("idioma")
        mod=[q for q in qs if q["numero"]==t.get("modelo") and q.get("idioma")==idi] or [q for q in qs if q["numero"]==t.get("modelo")]
        if mod: q=copy.deepcopy(mod[0])
        else:   # prova inteira em imagem (sem nenhuma questao extraida): registro base da propria prova
            q={"id":"","prova_id":pid,"idioma":idi,"vestibular":c["vestibular"],"ano":str(c["ano"]),"edicao":c.get("edicao") or "","fase_etapa":c.get("fase_etapa") or "","dia":str(c.get("dia") or ""),
               "caderno":"","numero":num,"area":t.get("area") or "","texto_base_id":None,"textos_base_ids":[],"enunciado":"","fontes":[],"alternativas":[],"apos_alternativas":"",
               "formato":"objetiva","itens":[],"gabarito_discursivo":None,"imagens":[],"gabarito":None,"anulada":False,"paginas":[],"caixas":{},"arquivo_origem":c["caminho"],
               "gabarito_origem":[CAT[pid]["gabarito_ids"].split()[0]],"alertas":[],"status_revisao":"transcrita à mão","recortes":[]}
        suf={"inglês":"-ING","espanhol":"-ESP",None:""}[idi]
        o=g.get((num,idi)) or g.get((num,None)) or t.get("gabarito")   # t["gabarito"]: lido à parte do gabarito oficial
        q.update(id=f"{pid}-Q{num:03d}"+suf,numero=num,idioma=idi,enunciado=t["enunciado"],fontes=t.get("fontes",[]),
                 alternativas=[{"letra":k,"texto":v} for k,v in sorted(t["alternativas"].items())],apos_alternativas=t.get("apos_alternativas",""),
                 imagens=[dict(i,pagina=i.get("pagina"),bbox=i.get("bbox")) for i in t.get("imagens",[])],gabarito=None if o in (None,"anulada") else o,anulada=(o=="anulada"),alertas=["ajuste à mão: "+t.get("nota","transcrita lendo a imagem da página")],
                 status_revisao="transcrita à mão",recortes=[])
        if "paginas" in t: q["paginas"]=t["paginas"]
        if t.get("sem_tb"): q["texto_base_id"]=None; q["textos_base_ids"]=[]   # copiada de um modelo que tinha texto-base; esta questao nao tem
        qs=[x for x in qs if not (x["numero"]==num and x.get("idioma")==idi)]+[q]; n+=1
    # "_tb": {"ESP1": {"texto": "...", "imagens": [], "questoes": ["1-ESP","2-ESP"]}}: texto-base compartilhado (id <PID>-T<chave>), ligado as questoes injetadas (so UFMS ate agora)
    TB=dict(J.get("_tb") or {}); TB.update({"A"+k:v for k,v in (J.get("_tb_auto") or {}).items()})   # _tb_auto: textos-base achados pelo parse_unioeste.py

    for n_ in (J.get("_sem_tb_num") or []):   # questao sem idioma cujo texto-base ligado pelo extrator estava errado
        for x in qs:
            if x["numero"]==n_ and not x.get("idioma"): x["texto_base_id"]=None; x["textos_base_ids"]=[]
    for k,nums in (J.get("_liga_tb") or {}).items():   # texto-base que o extrator ja criou, mas nao ligou a todas as questoes: {"T6": [11]} (questoes sem idioma)
        tid=f"{pid}-{k}"
        for x in qs:
            if x["numero"] in nums and not x.get("idioma") and tid not in (x.get("textos_base_ids") or []):
                x["textos_base_ids"]=(x.get("textos_base_ids") or [])+[tid]; x["texto_base_id"]=x["textos_base_ids"][0]
    if J.get("_tb_remove"):   # texto-base lixo do extrator (ex.: instrucoes da prova): "_tb_remove": ["T2","T3"]
        tp2=pasta+"/textos_base.json"
        if os.path.exists(tp2): json.dump([y for y in json.load(open(tp2)) if y["id"] not in [f"{pid}-{k}" for k in J["_tb_remove"]]],open(tp2,"w"),ensure_ascii=False,indent=1)
    if TB:
        tp2=pasta+"/textos_base.json"; tbs=json.load(open(tp2)) if os.path.exists(tp2) else []
        for k,v in TB.items():
            tid=f"{pid}-T{k}"; ids=[]
            for ref in v["questoes"]:
                nn,_,ss=str(ref).partition("-"); idi_={"ESP":"espanhol","ING":"inglês","":None}[ss]
                for x in qs:
                    if x["numero"]==int(nn) and x.get("idioma")==idi_:
                        ids.append(x["id"]); x["texto_base_id"]=x["texto_base_id"] if (x.get("textos_base_ids") and x["texto_base_id"]!=tid and False) else tid
                        x["textos_base_ids"]=[y for y in x.get("textos_base_ids",[]) if not y.startswith(pid+"-T")]+[tid] if x.get("_tb_ok") else [tid]
                        x["_tb_ok"]=True; x["texto_base_id"]=x["textos_base_ids"][0]
            tbs=[y for y in tbs if y["id"]!=tid]+[{"id":tid,"texto":v["texto"],"fontes":v.get("fontes",[]),"imagens":v.get("imagens",[]),"alertas":[],"paginas":v.get("paginas",[]),"caixas":{},"faixa_questoes":[min(int(r.split("-")[0]) for r in v["questoes"]),max(int(r.split("-")[0]) for r in v["questoes"])],"questoes":ids,"recortes":[],"idioma":idi_}]
        json.dump(tbs,open(tp2,"w"),ensure_ascii=False,indent=1)
    qs.sort(key=lambda x:(x["numero"],x.get("idioma") or ""))
    json.dump(qs,open(pasta+"/questoes.json","w"),ensure_ascii=False,indent=1); return n
if __name__=="__main__":
    for p in sys.argv[1:]: print(p,run(p),"questão(ões) injetada(s)")

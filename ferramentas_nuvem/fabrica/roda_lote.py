#!/usr/bin/env python3
# Fabrica v2 (docs/fabrica/ESTRATEGIA_V2.md): roda um lote de provas inteiro SEM IA e grava um relatorio curto.
#   1. baixa   prova e gabarito pelo drive_id (cache local), confere pdfinfo, normaliza MediaBox fora da origem
#   2. extrai  _banco/codigo/06_extrair.py (varias provas ao mesmo tempo)
#   3. gabarito leitura independente do PDF oficial (gab_enem.py ou gab_generico.py): tem que dar 100% igual a extracao;
#              se nao der, a prova fica VERMELHA e nada dela e publicado
#   4. casa    integra.py (casa pelo texto com o banco publicado, inclusive o banco antigo)
#   5. separa  prontas (nenhum alerta, gabarito conferido, texto que casa bem) x pendentes (recorte + texto + motivo em
#              _banco/pendentes/<lote>/<origem>.{png,json})
#   6. classifica as novas pelo vizinho mais parecido (TF-IDF) entre as questoes ja classificadas do banco
#   7. publica so as prontas (publica.py); prova_completa* so quando a prova inteira esta pronta
#   8. verifica (verifica_lote.py) e grava _banco/fabrica/<lote>/relatorio.{md,json}
# Uso: roda_lote.py --lote <nome> [--banco <Banco-de-questoes>] [--paralelo 3] [--reextrai] PID...
#      sem --banco: para depois do passo 6 (nao publica). Variaveis ID_BASE, PARTE, REFAZER: as do publica.py.
import argparse,collections,concurrent.futures as cf,glob,json,os,re,subprocess,sys,time
R="/home/user/extracaoquestoes"; EN=R+"/ferramentas_nuvem/enem"; FA=R+"/ferramentas_nuvem/fabrica"
sys.path[:0]=[EN,FA]
from catalogo import CAT
import corr as _corr
ap=argparse.ArgumentParser(); ap.add_argument("--lote",required=True); ap.add_argument("--banco"); ap.add_argument("--paralelo",type=int,default=3)
ap.add_argument("--reextrai",action="store_true"); ap.add_argument("pids",nargs="+"); A=ap.parse_args()
LOTE=A.lote; PIDS=A.pids
OUTD=f"{R}/_banco/fabrica/{LOTE}"; PEND=f"{R}/_banco/pendentes/{LOTE}"; TMP=f"{R}/_fabrica_tmp/{LOTE}"
for d in (OUTD,PEND,TMP+"/logs"): os.makedirs(d,exist_ok=True)
CORRF=f"{FA}/correcoes/{LOTE}.json"
if not os.path.exists(CORRF): os.makedirs(os.path.dirname(CORRF),exist_ok=True); json.dump({},open(CORRF,"w"))
CORR=_corr.carrega(CORRF); DECISAO=json.load(open(CORRF)).get("_gabarito_decisao",{})
TEMPO={}; REL={"lote":LOTE,"provas":{}}
def etapa(nome):
    def dec(f):
        def w(*a,**k):
            t=time.time(); print(f"[{time.strftime('%H:%M:%S')}] {nome}...",flush=True); r=f(*a,**k)
            TEMPO[nome]=round(time.time()-t,1); print(f"   {nome}: {TEMPO[nome]} s",flush=True); return r
        return w
    return dec
def sh(cmd,**k): return subprocess.run(cmd,capture_output=True,text=True,**k)
def gab_id(pid):
    _g=(CAT[pid].get("gabarito_ids") or CAT[pid].get("resolucao_ids") or "").split()   # simulados SAS: a resolucao oficial da casa faz o papel de gabarito
    return _g[0] if _g else None
def pasta(pid): c=CAT[pid]; return f"{R}/_banco/questoes/{c['vestibular'] or 'outros'}/{c['ano'] or 'sem_ano'}/{pid}"
def pdf_usado(pid):
    for alt in (f"{R}/_ocr/{pid}.pdf",f"{R}/_norm/{pid}.pdf"):
        if os.path.exists(alt): return alt
    return R+"/"+CAT[pid]["caminho"]
UNI_G=lambda pid: 2 if "grupo 2" in (CAT[pid].get("prova_completa_nome") or "") else None   # UNIOESTE: grupo do gabarito por grupo (2009-2013)
P={pid:{"estado":"verde","motivo":""} for pid in PIDS}   # estado da prova: verde / vermelha

# ---------------------------------------------------------------- 1. baixa
@etapa("baixa")
def baixa():
    def um(p):
        c=CAT[p]; f=R+"/"+c["caminho"]
        if not (os.path.exists(f) and "Pages:" in sh(["pdfinfo",f]).stdout):
            if not c.get("drive_id"): return p,"sem drive_id e sem arquivo"
            os.makedirs(os.path.dirname(f),exist_ok=True)
            sh(["curl","-sL","--retry","3",f"https://drive.usercontent.google.com/download?id={c['drive_id']}&export=download&confirm=t","-o",f])
        inf=sh(["pdfinfo","-box",f]).stdout
        if "Pages:" not in inf: return p,"PDF ilegível (pdfinfo)"
        pg=int(re.search(r"Pages:\s+(\d+)",inf).group(1))
        if c.get("paginas") and int(c["paginas"])!=pg: return p,f"páginas {pg} ≠ catálogo {c['paginas']}"
        mb=re.search(r"MediaBox:\s+([-\d.]+)\s+([-\d.]+)",inf)
        if mb and (abs(float(mb.group(1)))>0.5 or abs(float(mb.group(2)))>0.5) and c.get("papel")=="prova" and not os.path.exists(f"{R}/_norm/{p}.pdf"):
            sh(["python3",EN+"/normaliza_pdf.py",p])
        return p,""
    todos=[x for pid in PIDS for x in [pid,gab_id(pid)] if x]
    with cf.ThreadPoolExecutor(4) as ex:
        for p,err in ex.map(um,todos):
            if err:
                for pid in PIDS:
                    if p in (pid,gab_id(pid)): P[pid].update(estado="vermelha",motivo=f"download/PDF ({p}): {err}")

# ---------------------------------------------------------------- 2. extrai
@etapa("extrai")
def extrai():
    def um(pid):
        if P[pid]["estado"]!="verde": return pid,"pulada"
        if os.path.exists(pasta(pid)+"/questoes.json") and not A.reextrai: return pid,"já extraída (cache)"
        t=time.time(); r=sh(["timeout","1800","python3",R+"/_banco/codigo/06_extrair.py",pid],cwd=R)
        open(f"{TMP}/logs/extrai_{pid}.log","w").write(r.stdout+r.stderr)
        if r.returncode or not os.path.exists(pasta(pid)+"/questoes.json"):
            P[pid].update(estado="vermelha",motivo="extrator falhou (ver log)"); return pid,"FALHOU"
        return pid,f"{time.time()-t:.0f} s"
    with cf.ThreadPoolExecutor(A.paralelo) as ex:
        for pid,s in ex.map(um,PIDS): P[pid]["extracao"]=s

# ---------------------------------------------------------------- 3. gabarito
@etapa("gabarito")
def gabarito():
    import gab_enem,gab_generico,gab_upe,gab_fcm,gab_uece,gab_ufjf,gab_uerj
    for pid in PIDS:
        if P[pid]["estado"]!="verde": continue
        import injeta_transcritas; injeta_transcritas.run(pid)   # questoes que o extrator nao achou, transcritas a mao (_banco/transcricoes/<PID>.json "_novas")
        qs=json.load(open(pasta(pid)+"/questoes.json")); g=gab_id(pid); cor=CAT[pid].get("caderno") or None
        if CAT[pid].get("vestibular") in ("PUC-RJ","PUC-RS"):   # PUC-RJ: o gabarito vem marcado no PDF "com gabarito" do próprio vestibular (mutirao_pucrj/gabaritos/<PID>.json: 00_normaliza.py p/ 2021-22, 01_gabaritos_2023_2024.py)
            _gj=f"{FA}/mutirao_{'pucrj' if CAT[pid]['vestibular']=='PUC-RJ' else 'pucrs'}/gabaritos/{pid}.json"
            if not os.path.exists(_gj): P[pid].update(estado="vermelha",motivo="PUC-RJ/PUC-RS: sem gabarito lido do oficial"); continue
            gg=json.load(open(_gj))["gab"]
            _ch=lambda x:(str(x["numero"])+{"espanhol":"-ESP","inglês":"-ING"}[x["idioma"]]) if x.get("idioma") in ("espanhol","inglês") and (str(x["numero"])+{"espanhol":"-ESP","inglês":"-ING"}[x["idioma"]]) in gg else str(x["numero"])   # PUC-RS 2021+: Espanhol/Ingles repetem 1-10
            _num={_ch(x) for x in qs}
            for x in qs:
                o=gg.get(_ch(x))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w not in ("sem gabarito","sem gabarito (resposta esperada)")]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
            P[pid]["gabarito"]={"leitor":"gab_pucrj/gab_pucrs (gabarito do vestibular)","chaves":len(gg),"conferidas":len(qs),"divergencias":[]}
            P[pid]["nao_extraidas"]=sorted(int(k.split("-")[0]) for k in gg if k not in _num)
            _sl=[x for x in qs if x.get("formato")!="objetiva" and gg.get(_ch(x))]
            P[pid]["sem_letra"]=[x["id"] for x in _sl]; P[pid]["sem_letra_oficial"]={x["id"]:gg[_ch(x)] for x in _sl}
            continue
        if not g and pid in ("P9578","P9600"): g="P9572"   # UNICAMP 2018/2027: gabarito vem do site da Comvest (gab_unicamp.EXTRA/IMAGEM)
        if not g: P[pid].update(estado="vermelha",motivo="sem gabarito ligado no catálogo"); continue
        melhor=None
        if CAT[pid].get("instituicao")=="Hexag" and CAT[pid].get("vestibular")=="ENEM":   # simulados Hexag ENEM: resolucao oficial da casa ("NN Alternativa X"); 3 leituras independentes (gab_hexag.py), conferencia pelo bloco
            import gab_hexag
            _dia=int(CAT[pid].get("dia") or 1); _n0=len(qs)
            qs=[x for x in qs if (91<=int(x["numero"])<=180 if _dia==2 else 1<=int(x["numero"])<=90)]
            if len(qs)<_n0: P[pid]["fora_de_dia"]=_n0-len(qs)
            _vistas=collections.Counter()   # o extrator rotula as duas versoes (ingles e espanhol) das questoes 1-5 como "ingles": a 2a vez que o numero aparece (pagina depois) e o espanhol
            for x in qs:
                if x["numero"]<=5 and x.get("idioma")=="inglês":
                    _vistas[x["numero"]]+=1
                    if _vistas[x["numero"]]==2: x["idioma"]="espanhol"; x["id"]=x["id"].replace("-ING","-ESP")
            if any(v>2 for v in _vistas.values()): P[pid].update(estado="vermelha",motivo="gab_hexag: questão 1-5 com mais de duas versões de idioma"); continue
            _pg=R+"/"+CAT[g]["caminho"]; ghx,_err=gab_hexag.le_dia(_pg,_dia)
            if ghx is None: P[pid].update(estado="vermelha",motivo="gab_hexag: "+_err); continue
            _dis={f"{k[0]}{k[1] or ''}":v for k,v in gab_hexag.DISSENSO.get((_pg,_dia),{}).items()}; _okd=set(CORR.get("_gab_hexag_dissenso_ok",{}))
            _pend=[k for k in _dis if f"{pid}:{k}" not in _okd]
            if _pend: P[pid].update(estado="vermelha",motivo=f"gab_hexag: leituras discordam em {_pend} (voto 2x1): conferir pelo bloco e listar em _gab_hexag_dissenso_ok"); P[pid]["gab_dissenso"]=_dis; continue
            _co=gab_hexag.corretas(_pg,_dia); _ex=[f"{k[0]}{k[1] or ''}" for k,v in ghx.items() if _co.get(k) and _co[k]!={v}]
            P[pid]["gab_conteudo"]={"chaves":len(ghx),"explicacao_nao_confere":_ex,"dissenso_conferido":_dis}
            for x in qs:
                o=ghx.get((x["numero"],x.get("idioma"))) or ghx.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w not in ("sem gabarito","sem gabarito (resposta esperada)")]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("instituicao")=="SAS":   # simulados SAS: resolucao oficial da casa ("NN. Resposta correta: X"); leitura A (pdftotext) grava, leitura B (pdfplumber) confere (gab_sas.py)
            import gab_sas
            _dia=str(CAT[pid].get("dia") or ""); _n0=len(qs)   # arquivo com area de OUTRO dia colada (ex.: dia 2 com as Humanas 46-90 no fim): fora, o dia certo tem as suas
            qs=[x for x in qs if not ((_dia=="2" and int(x["numero"])<91) or (_dia=="1" and int(x["numero"])>90))]
            if len(qs)<_n0: P[pid]["fora_de_dia"]=_n0-len(qs)
            _pg=R+"/"+CAT[g]["caminho"]; gsa,_err=gab_sas.le_melhor(_pg)
            if gsa is None: P[pid].update(estado="vermelha",motivo="gab_sas: "+_err); continue
            _cf=gab_sas.conflitos(_pg)
            if _cf: P[pid].update(estado="vermelha",motivo=f"gab_sas: letras conflitantes na resolução ({len(_cf)} questões)"); continue
            _cg=gab_sas.cadernos(_pg); _cp=gab_sas.cor_prova(pdf_usado(pid))
            if _cg and _cp and _cp not in _cg: P[pid].update(estado="vermelha",motivo=f"gab_sas: resolução do caderno {_cg} e prova {_cp}"); continue
            _co=gab_sas.corretas(_pg); _ex=[f"{k[0]}{k[1] or ''}" for k,v in gsa.items() if not _co.get(k) or any(s!={v} for s in _co[k])]
            P[pid]["gab_conteudo"]={"cor_prova":_cp,"cadernos_resolucao":_cg,"chaves":len(gsa),"explicacao_nao_confere":_ex}
            for x in qs:
                o=gsa.get((x["numero"],x.get("idioma"))) or gsa.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        import gab_unicamp,gab_puc
        if pid in gab_puc._spec():   # PUC-Campinas: tabela por cor/curso (gab_puc.py); a leitura do extrator pode pegar a coluna errada
            try: gp=gab_puc.le(R+"/"+CAT[g]["caminho"],None,pid)
            except (SystemExit,Exception) as e: P[pid].update(estado="vermelha",motivo=f"gab_puc: {e}"); continue
            for x in qs:
                o=gp.get((x["numero"],None))
                if o is not None: x["gabarito"]=o; x["anulada"]=False; x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if pid in gab_unicamp.VERSAO:   # UNICAMP: tabela do caderno da prova (a leitura do extrator pega a primeira tabela do PDF)
            gu=gab_unicamp.le_pid(pid,R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gu.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        import gab_fuvest
        if pid in gab_fuvest.VERSAO:   # FUVEST: tabela por versao do caderno (V/K/Q/X/Z, V1-V4, S1-S4); leitura A grava, leitura B (gab_generico/enem) so confere se ler
            gfu=gab_fuvest.le(R+"/"+CAT[g]["caminho"],gab_fuvest.VERSAO[pid])
            for x in qs:
                o=gfu.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        import gab_puc_sp
        import gab_famema
        import gab_faminas
        if CAT[pid].get("vestibular")=="PUC-MG":   # PUC-MG: tabela por disciplina/area (gab_pucmg.py); leitura A (pdfplumber) grava, leitura B (pdftotext -bbox) confere; so a imagem (2021): duas leituras visuais
            import gab_pucmg
            gpm=gab_pucmg.le_pid(R+"/"+CAT[g]["caminho"],pid,"A")
            for x in qs:
                o=gpm.get((x["numero"],x.get("idioma"))) or gpm.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="FAMINAS":   # FAMINAS: tabela por tipo (a prova do Drive e a TIPO 01 BRANCA); o extrator nao le gabarito. Leitura A grava, leitura B (pdfplumber) confere
            gfa=gab_faminas.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gfa.get((x["numero"],x.get("idioma"))) or gfa.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFJF":   # UFJF/PISM: o extrator nao le a tabela; grava gab_ufjf.le (gab_ufjf.le_b confere) e tira discursivas (numero>20)
            gu=gab_ufjf.le(R+"/"+CAT[g]["caminho"]); _v=set(); _q=[]
            for x in qs:   # fica a 1a ocorrencia de cada numero (a objetiva vem antes da discursiva)
                if x["numero"] in {k[0] for k in gu} and x["numero"] not in _v: _v.add(x["numero"]); _q.append(x)
            qs=_q
            for x in qs:
                o=gu.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFG":   # UFG: tabela por secao de lingua (matutino); frances NAO e aceito (fica fora); leitura A (pdftotext) grava, leitura B (pdfplumber) confere
            import gab_ufg
            P[pid]["frances_fora"]=sorted(x["numero"] for x in qs if x.get("idioma")=="francês"); qs=[x for x in qs if x.get("idioma")!="francês"]
            gug=gab_ufg.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gug.get((x["numero"],x.get("idioma"))) or gug.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNEB" and pid in ("P9504","P9508","P9510"):   # UNEB: tabela do caderno (Prova 1 / Codigo 1); ing/esp/fra repetem 16-25; frances NAO e aceito (fica fora); leituras A (pdftotext) e B (pdfplumber) tem que bater (gab_uneb.py)
            import gab_uneb
            P[pid]["frances_fora"]=sorted(x["numero"] for x in qs if x.get("idioma")=="francês"); qs=[x for x in qs if x.get("idioma")!="francês"]
            gub=gab_uneb.le_pid(R+"/"+CAT[g]["caminho"],pid)
            for x in qs:
                o=gub.get((x["numero"],x.get("idioma"))) or gub.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFRGS":   # UFRGS: gabarito por disciplina (nome do arquivo da prova); leitura A (pdftotext) grava, leitura B (pdfplumber) confere
            import gab_ufrgs
            gur=gab_ufrgs.le(R+"/"+CAT[g]["caminho"],None,CAT[pid]["arquivo"])
            for x in qs:
                o=gur.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        UFU_MAP=None
        if CAT[pid].get("vestibular")=="UFU":   # UFU: tabela por tipo (o caderno do Drive e o Tipo 1); inglês/espanhol repetem os numeros (gab_ufu.py)
            import gab_ufu
            UFU_MAP,_lb,_ls=gab_ufu.aplica(qs,pid,g,R+"/"+CAT[g]["caminho"],gab_ufu.TIPO.get(pid,1),CAT[pid].get("dia"))
            P[pid]["idiomas_ufu"]={"blocos":{str(k):v for k,v in _lb.items()},"ordem_no_gabarito":_ls}
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        import gab_unemat
        if CAT[pid].get("vestibular")=="UNEMAT":   # UNEMAT 2013+: tabela Questão/Gabarito; língua estrangeira = número repetido (idioma pela ordem dos rótulos). Leitura A grava, leitura B (pdfplumber) confere
            gun=gab_unemat.le(R+"/"+CAT[g]["caminho"],cor,pid)
            for x in qs:
                o=gun.get((x["numero"],x.get("idioma"))) or gun.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNAERP":   # UNAERP: tabela por Tipo (1-5); o caderno do Drive e o Tipo da capa (gab_unaerp.TIPO); leitura A grava, leitura B (pdfplumber) confere
            import gab_unaerp
            gun_=gab_unaerp.le(R+"/"+CAT[g]["caminho"],None,pid)
            for x in qs:
                o=gun_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UEMA":   # UEMA: gabarito preliminar "NN L"; língua estrangeira = número repetido (1ª coluna inglês, 2ª espanhol); leitura A grava, leitura B (pdfplumber) confere
            import gab_uema
            gue=gab_uema.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gue.get((x["numero"],x.get("idioma"))) or gue.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFGD":   # UFGD: "N – Inglês/Espanhol X" e "N X" (X = anulada); leitura A (pdftotext) grava, leitura B (pdfplumber) confere
            import gab_ufgd
            gug_=gab_ufgd.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gug_.get((x["numero"],x.get("idioma"))) or gug_.get((x["numero"],None))
        if CAT[pid].get("vestibular")=="UFT":   # UFT/COPESE: tabelas numero/letra por turno (manha/tarde), ingles/espanhol 17-24 repetidos, EaD e Extravestibular por bloco (gab_uft.py); leitura A grava, leitura B (pdfplumber) confere
            import gab_uft
            gut=gab_uft.le(R+"/"+CAT[g]["caminho"],None,pid)
            for x in qs:
                o=gut.get((x["numero"],x.get("idioma"))) or (gut.get((x["numero"],None)) if not x.get("idioma") else None)
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNIOESTE":   # UNIOESTE: gabarito definitivo em linhas "NN = L" (* = anulada); leitura A (pdftotext) grava, leitura B (pdfplumber) confere
            import gab_unioeste
            gun_=gab_unioeste.le(R+"/"+CAT[g]["caminho"],UNI_G(pid))
            for x in qs:
                o=gun_.get((x["numero"],x.get("idioma"))) or gun_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFLA":   # UFLA/PAS: tabela QUESTÃO/RESPOSTA, língua estrangeira com 2 letras (inglês, espanhol); leitura A grava, leitura B (pdfplumber) confere onde le. Idioma ja marcado por mutirao_ufla/01_prepara.py
            import gab_ufla
            gul=gab_ufla.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gul.get((x["numero"],x.get("idioma"))) or gul.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNIFAL":   # UNIFAL-MG (CEBRASPE): gabarito oficial preliminar em tabela; 11-15 = inglês (vermelho) e espanhol (verde); 2025 e foto (leitura a olho em gab_unifal.IMAGEM); leitura A grava, leitura B confere
            import gab_unifal
            _pg=R+"/"+CAT[g]["caminho"]; gun=gab_unifal.le(_pg,None,pid)
            if gun!=gab_unifal.le_b(_pg,None,pid): P[pid].update(estado="vermelha",motivo="gab_unifal: duas leituras diferentes"); continue
            for x in qs:
                o=gun.get((x["numero"],x.get("idioma"))) or gun.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFAM":   # UFAM/COMPEC: tabela NN. L (lingua estrangeira: 3 letras Ingles/Espanhol/Frances); leitura A grava, leitura B (pdfplumber) confere. Idioma ja marcado por mutirao_ufam/01_prepara.py
            import gab_ufam
            gum=gab_ufam.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gum.get((x["numero"],x.get("idioma"))) or gum.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFMS":   # UFMS: tabelas horizontais QUESTAO/GABARITO; 01-05 repetem em espanhol e ingles (idioma ja marcado em correcoes/ufms.json ou mutirao_ufms); leitura A grava, leitura B (pdfplumber) confere
            import gab_ufms
            gms=gab_ufms.le(R+"/"+CAT[g]["caminho"])
            if gms!=gab_ufms.le_b(R+"/"+CAT[g]["caminho"]): P[pid].update(estado="vermelha",motivo="gab_ufms: duas leituras diferentes"); continue
            for x in qs:
                o=gms.get((x["numero"],x.get("idioma"))) or gms.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UFSM":   # UFSM: tabelas Questão/Alternativa (gab_ufsm.py); 38-40 repetem em espanhol e inglês (idioma marcado por mutirao_ufsm/01_idiomas+02_junta_idiomas); 2023: 1 página por prova; leitura A grava, leitura B confere
            import gab_ufsm
            gsm=gab_ufsm.le(R+"/"+CAT[g]["caminho"],{"P8820":0,"P8821":1}.get(pid,0))
            if gsm!=gab_ufsm.le_b(R+"/"+CAT[g]["caminho"],{"P8820":0,"P8821":1}.get(pid,0)): P[pid].update(estado="vermelha",motivo="gab_ufsm: duas leituras diferentes"); continue
            for x in qs:
                o=gsm.get((x["numero"],x.get("idioma"))) or gsm.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNITINS":   # UNITINS: tabelas por disciplina; 46-50 com 2 letras (ingles, espanhol); 2019 em 2 cadernos (gab_unitins.py); leitura A grava, leitura B confere
            import gab_unitins
            _pg=R+"/"+CAT[g]["caminho"]; gun_=gab_unitins.le(_pg,pid)
            if gun_!=gab_unitins.le_b(_pg,pid): P[pid].update(estado="vermelha",motivo="gab_unitins: duas leituras diferentes"); continue
            for x in qs:
                o=gun_.get((x["numero"],x.get("idioma"))) or gun_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UEG":   # UEG: 1 pagina, numero + letra abaixo; 1..4 (2026: 1..5) repetem em espanhol (1o grupo) e ingles (2o); a 1a questao da prova vem sem idioma = espanhol; leitura A grava, leitura B confere
            import gab_ueg
            gug=gab_ueg.le(R+"/"+CAT[g]["caminho"])
            if gug!=gab_ueg.le_b(R+"/"+CAT[g]["caminho"]): P[pid].update(estado="vermelha",motivo="gab_ueg: duas leituras diferentes"); continue
            for x in qs:
                if x["numero"]==1 and not x.get("idioma") and (1,"espanhol") in gug: x["idioma"]="espanhol"
                o=gug.get((x["numero"],x.get("idioma"))) or gug.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="FPS":   # FPS: quadro "NN L" por disciplina do tipo A/1 (gab_fps.py); Grupo I tem ingles/espanhol com numeros repetidos; leitura A (pdftotext -layout) grava, leitura B (pdftotext -bbox) confere
            import gab_fps
            _pg=R+"/"+CAT[g]["caminho"]; gfp=gab_fps.le(_pg,CAT[pid].get("tipo_fps"))
            if gfp!=gab_fps.le_b(_pg,CAT[pid].get("tipo_fps")): P[pid].update(estado="vermelha",motivo="gab_fps: duas leituras diferentes"); continue
            for x in qs:
                o=gfp.get((x["numero"],x.get("idioma"))) or gfp.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="PUC-PR":   # PUC-PR: o gabarito e o destaque ciano da propria prova (arquivo definitivo do site quando existe); leitura A (vetores) grava, leitura B (pixels) confere. Q38-40 repetem em ingles/espanhol
            import gab_pucpr
            gpp=gab_pucpr.le_pid(pid)
            for x in qs:
                o=gpp.get((x["numero"],x.get("idioma"))) or gpp.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UESB":   # UESB: gabarito oficial por formato (2020 numerico, 2022/23 tabela PROVA 01, 2024 "(Correta: X)" no caderno oficial); frances NAO e aceito (fica fora); leitura A grava, leitura B confere
            import gab_uesb
            P[pid]["frances_fora"]=sorted(x["numero"] for x in qs if x.get("idioma")=="francês"); qs=[x for x in qs if x.get("idioma")!="francês"]
            gue_=gab_uesb.le(R+"/"+CAT[g]["caminho"])
            if gue_!=gab_uesb.le_b(R+"/"+CAT[g]["caminho"]): P[pid].update(estado="vermelha",motivo="gab_uesb: duas leituras diferentes"); continue
            for x in qs:
                o=gue_.get((x["numero"],x.get("idioma"))) or gue_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="UNIMONTES":   # UNIMONTES: gabarito por caderno (numero da capa, gab_unimontes.CADERNO); N = anulada; Q16-19 em espanhol e ingles. Leitura A (pdftotext) grava, leitura B (pdfplumber) confere
            import gab_unimontes
            gum_=gab_unimontes.le(R+"/"+CAT[g]["caminho"],pid)
            if gum_!=gab_unimontes.le_b(R+"/"+CAT[g]["caminho"],pid): P[pid].update(estado="vermelha",motivo="gab_unimontes: duas leituras diferentes"); continue
            for x in qs:
                o=gum_.get((x["numero"],x.get("idioma"))) or gum_.get((x["numero"],None))
        if CAT[pid].get("vestibular")=="URCA":   # URCA: 1 pagina, linha de numeros + linha de letras por materia; Nula = anulada; 46-60 repetem em espanhol e ingles; 2020.2 = 1 PDF com os 2 dias; leitura A grava, leitura B (pdfplumber) confere
            import gab_urca
            _dia=int(CAT[pid]["dia"]) if g=="P9709" else None
            gur_=gab_urca.le(R+"/"+CAT[g]["caminho"],_dia)
            if gur_!=gab_urca.le_b(R+"/"+CAT[g]["caminho"],_dia): P[pid].update(estado="vermelha",motivo="gab_urca: duas leituras diferentes"); continue
            for x in qs:
                if CAT[pid].get("dia")=="2" and x["numero"]>=46 and not x.get("idioma"): x["idioma"]="inglês"   # o PDF do Drive so tem a prova de INGLÊS (46-60); o espanhol nao esta no arquivo
                o=gur_.get((x["numero"],x.get("idioma"))) or gur_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if pid in gab_famema.TIPO:   # Famema 2022 (FGV): tabela por curso e tipo; leitura A grava, leitura B (por posicao) confere
            gf=gab_famema.le(R+"/"+CAT[g]["caminho"],bloco=gab_famema.TIPO[pid])
            for x in qs:
                o=gf.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if pid=="P6022":   # Anhembi Morumbi 2023.1 (Consultec): colunas "N. L"; leitura A grava, leitura B (pdfplumber) tem que dar igual
            import gab_anhembi
            _ga=gab_anhembi.le(R+"/"+CAT[g]["caminho"])
            if _ga!=gab_anhembi.le_b(R+"/"+CAT[g]["caminho"]): P[pid].update(estado="vermelha",motivo="gab_anhembi: duas leituras diferentes"); continue
            for x in qs:
                o=_ga.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="PUC GOIÁS":   # PUC-GO: tabela "N - DISCIPLINA letra" (TIPO 1); duas leituras (pdftotext e pdfplumber) tem de bater
            import gab_pucgo
            _pa=gab_pucgo.le(R+"/"+CAT[g]["caminho"]); _pb=gab_pucgo.le_b(R+"/"+CAT[g]["caminho"])
            if _pa!=_pb or sorted(_pa)!=list(range(1,61)): P[pid].update(estado="vermelha",motivo="gabarito PUC-GO: leituras A e B diferem"); continue
            for x in qs:
                o=_pa.get(x["numero"])
                if o is not None:
                    x["gabarito"]=o[0]; x["anulada"]=False
                    for _al in x.get("alternativas",[]): _al["texto"]=re.sub(r"^[A-E]\s*\(\s*\)\s*","",_al["texto"])   # tira o marcador "A ( )" que ficou no texto
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="USS":   # USS: linhas de numeros + linhas de letras; espanhol/ingles repetem a faixa (gab_uss.py); leitura A grava, leitura B (pdfplumber) confere
            import gab_uss
            gus_=gab_uss.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gus_.get((x["numero"],x.get("idioma"))) or gus_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=None if o=="anulada" else o; x["anulada"]=(o=="anulada")
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        if CAT[pid].get("vestibular")=="FATEC" and pid=="P0841":   # FATEC 2025.1: tabela "PROVA TIPO A" (o caderno do Drive); leitura A grava, leitura B (pdfplumber) confere (gab_fatec.py)
            import gab_fatec
            gfa_=gab_fatec.le(R+"/"+CAT[g]["caminho"])
            for x in qs:
                o=gfa_.get((x["numero"],None))
                if o is not None:
                    x["gabarito"]=o; x["anulada"]=False
                    x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
        for nome,le in ((("gab_hexag_b",lambda p,c:(__import__("gab_hexag").le_dia(p,int(CAT[pid].get("dia") or 1))[0] or {})),) if CAT[pid].get("instituicao")=="Hexag" and CAT[pid].get("vestibular")=="ENEM" else ())+((("gab_sas_b",lambda p,c:(__import__("gab_sas").le_melhor(p)[0] or {})),) if CAT[pid].get("instituicao")=="SAS" else ())+((("gab_uss_b",lambda p,c:__import__("gab_uss").le_b(p)),) if CAT[pid].get("vestibular")=="USS" else ())+((("gab_fatec_b",lambda p,c:__import__("gab_fatec").le_b(p)),) if pid=="P0841" else ())+((("gab_pucpr_b",lambda p,c:__import__("gab_pucpr").le_b_pid(pid)),) if CAT[pid].get("vestibular")=="PUC-PR" else ())+((("gab_unaerp_b",lambda p,c:__import__("gab_unaerp").le_b(p,None,pid)),) if CAT[pid].get("vestibular")=="UNAERP" else ())+((("gab_pucgo_b",lambda p,c:{(n,None):v[0] for n,v in __import__("gab_pucgo").le_b(p).items()}),) if CAT[pid].get("vestibular")=="PUC GOIÁS" else ())+((("gab_anhembi_b",lambda p,c:__import__("gab_anhembi").le_b(p)),) if pid=="P6022" else ())+((("gab_unifal_b",lambda p,c:__import__("gab_unifal").le_b(p,c,pid)),) if CAT[pid].get("vestibular")=="UNIFAL" else ())+((("gab_urca_b",lambda p,c:__import__("gab_urca").le_b(p,int(CAT[pid]["dia"]) if g=="P9709" else None)),) if CAT[pid].get("vestibular")=="URCA" else ())+((("gab_unimontes_b",lambda p,c:__import__("gab_unimontes").le_b(p,pid)),) if CAT[pid].get("vestibular")=="UNIMONTES" else ())+((("gab_uesb_b",__import__("gab_uesb").le_b),) if CAT[pid].get("vestibular")=="UESB" else ())+((("gab_uneb_b",lambda p,c:(__import__("gab_uneb").le2022_b(p,1) if pid=="P9504" else __import__("gab_uneb").le_b(p,1))),) if CAT[pid].get("vestibular")=="UNEB" and pid in ("P9504","P9508","P9510") else ())+((("gab_ueg_b",lambda p,c:__import__("gab_ueg").le_b(p)),) if CAT[pid].get("vestibular")=="UEG" else ())+((("gab_unioeste_b",lambda p,c:__import__("gab_unioeste").le_b(p,UNI_G(pid))),) if CAT[pid].get("vestibular")=="UNIOESTE" else ())+((("gab_ufsm_b",lambda p,c:gab_ufsm.le_b(p,{"P8820":0,"P8821":1}.get(pid,0))),) if CAT[pid].get("vestibular")=="UFSM" else ())+((("gab_ufms",lambda p,c:gab_ufms.le_b(p)),) if CAT[pid].get("vestibular")=="UFMS" else ())+((("gab_puc_sp",lambda p,c:gab_puc_sp.le(p,c,restart=(pid=="P7026"))),) if CAT[pid].get("vestibular")=="PUC-SP" else ())+((("gab_famema",lambda p,c:gab_famema.le_b(p,gab_famema.TIPO[pid])),) if pid in gab_famema.TIPO else ())+((("gab_puc",lambda p,c:gab_puc.le(p,c,pid)),) if pid in gab_puc._spec() else ())+((("gab_unicamp",lambda p,c:gab_unicamp.le_pid(pid,p)),) if pid in gab_unicamp.VERSAO else ())+((("gab_fuvest",lambda p,c:gab_fuvest.le(p,gab_fuvest.VERSAO[pid])),) if pid in gab_fuvest.VERSAO else ())+((("gab_fcm",gab_fcm.le),) if LOTE=="fcm_mg" else ())+((("gab_uece2",gab_uece.le2),) if CAT[pid].get("vestibular")=="UECE" else ())+((("gab_faminas_b",gab_faminas.le_b),) if CAT[pid].get("vestibular")=="FAMINAS" else ())+((("gab_pucmg_b",lambda p,c:__import__("gab_pucmg").le_pid(p,pid,"B")),) if CAT[pid].get("vestibular")=="PUC-MG" else ())+((("gab_unemat_b",lambda p,c:gab_unemat.le_b(p,c,pid)),) if CAT[pid].get("vestibular")=="UNEMAT" else ())+((("gab_uema_b",__import__("gab_uema").le_b),) if CAT[pid].get("vestibular")=="UEMA" else ())+((("gab_ufu",lambda p,c:UFU_MAP),) if UFU_MAP is not None else ())+((("gab_ufjf",gab_ufjf.le),("gab_ufjf_b",gab_ufjf.le_b)) if CAT[pid].get("vestibular")=="UFJF" else ())+((("gab_ufrgs_b",lambda p,c:__import__("gab_ufrgs").le_b(p,c,CAT[pid]["arquivo"])),("gab_ufrgs_a",lambda p,c:__import__("gab_ufrgs").le(p,c,CAT[pid]["arquivo"]))) if CAT[pid].get("vestibular")=="UFRGS" else ())+((("gab_uerj",gab_uerj.le),) if CAT[pid].get("vestibular")=="UERJ" else ())+((("gab_ufam_b",__import__("gab_ufam").le_b),) if CAT[pid].get("vestibular")=="UFAM" else ())+((("gab_uft_b",lambda p,c:__import__("gab_uft").le_b(p,c,pid)),) if CAT[pid].get("vestibular")=="UFT" else ())+((("gab_ufla_a",__import__("gab_ufla").le),("gab_ufla_b",__import__("gab_ufla").le_b)) if CAT[pid].get("vestibular")=="UFLA" else ())+((("gab_ufgd_b",__import__("gab_ufgd").le_b),) if CAT[pid].get("vestibular")=="UFGD" else ())+((("gab_ufg_b",lambda p,c:__import__("gab_ufg").le_b(p,c)),) if CAT[pid].get("vestibular")=="UFG" else ())+((("gab_unitins_b",lambda p,c:__import__("gab_unitins").le_b(p,pid)),) if CAT[pid].get("vestibular")=="UNITINS" else ())+((("gab_fps_b",lambda p,c:__import__("gab_fps").le_b(p,CAT[pid].get("tipo_fps"))),) if CAT[pid].get("vestibular")=="FPS" else ())+(("gab_upe",gab_upe.le),("gab_enem",gab_enem.le),("gab_generico",gab_generico.le)):
            try: gg=le(R+"/"+CAT[g]["caminho"],cor)
            except (SystemExit,Exception) as e: continue
            dif=[]
            for x in qs:
                k=(x["numero"],x.get("idioma")) if (x["numero"],x.get("idioma")) in gg else (x["numero"],None)
                o=gg.get(k); b="anulada" if x.get("anulada") else x.get("gabarito")
                if (o is None or o!=b) and not (DECISAO.get(x["id"]) is not None and DECISAO.get(x["id"])==b): dif.append((x["id"],o,b))   # DECISAO: gabarito escolhido pelo Matheus entre respostas oficiais (correcoes/<lote>.json, "_gabarito_decisao")
            if melhor is None or len(dif)<len(melhor[1]): melhor=(nome,dif,len(gg),sorted({k[0] for k in gg}))
            if not dif: break
        if not melhor: P[pid].update(estado="vermelha",motivo="gabarito oficial não lido"); continue
        # leitura do extrator errada (ex.: letra do caderno marcada) e a leitura independente do oficial CONFIRMADA a mao com a
        # resolucao da questao: correcoes/<lote>.json "_gab_oficial": {origem: letra}. So vale se for igual ao oficial.
        fix=CORR.get("_gab_oficial",{}); aplicou=False
        for x in qs:
            o_,e_=x["id"],fix.get(x["id"])
            if e_ and any(d[0]==o_ and d[1]==e_ for d in melhor[1]): x["gabarito"]=e_; x["anulada"]=(e_=="anulada"); aplicou=True
        if aplicou:
            json.dump(qs,open(pasta(pid)+"/questoes.json","w"),ensure_ascii=False,indent=1)
            melhor=(melhor[0],[d for d in melhor[1] if fix.get(d[0])!=d[1]],melhor[2],melhor[3])
        P[pid]["gabarito"]={"leitor":melhor[0],"chaves":melhor[2],"conferidas":len(qs),"divergencias":melhor[1][:20]}
        # questoes que o gabarito oficial tem e o extrator nao achou: pendentes "não extraída" (a prova nao fica completa)
        P[pid]["nao_extraidas"]=sorted(set(melhor[3])-{x["numero"] for x in qs})
        # letra oficial diferente da extraida (ou oficial ausente) = numeracao/cor errada: prova VERMELHA. Ja a questao que o
        # extrator nao leu direito (sem letra, ex.: virou "discursiva" por falta de alternativas) so vira pendente
        sem_letra={o for o,ofi,ext in melhor[1] if ext is None and ofi is not None}
        P[pid]["sem_letra"]=sorted(sem_letra); P[pid]["sem_letra_oficial"]={o:ofi for o,ofi,ext in melhor[1] if o in sem_letra}; graves=[x for x in melhor[1] if x[0] not in sem_letra]
        if graves: P[pid].update(estado="vermelha",motivo=f"gabarito: {len(graves)} divergência(s) entre o PDF oficial e a extração")

# ---------------------------------------------------------------- 4. casa com o banco
@etapa("casa")
def casa():
    if not A.banco: return
    def um(pid):
        if P[pid]["estado"]!="verde": return pid,None
        r=sh(["python3",EN+"/integra.py",A.banco+"/final/partes",pasta(pid),f"{TMP}/int_{pid}.json",CORRF],cwd=R)
        open(f"{TMP}/logs/integra_{pid}.log","w").write(r.stdout+r.stderr)
        if r.returncode: P[pid].update(estado="vermelha",motivo="integra.py falhou"); return pid,None
        return pid,r.stdout
    with cf.ThreadPoolExecutor(A.paralelo) as ex: list(ex.map(um,PIDS))
    # a mesma questao do banco antigo so pode virar a questao de UMA prova (ex.: FPS: Grupo I e Medicina dia 2 do mesmo dia dividem Portugues/Matematica/Fisica):
    # a prova seguinte que casar com o mesmo id antigo cria registro novo
    if CAT[PIDS[0]].get("vestibular")=="FPS":
        usados=set()
        for pid in PIDS:
            f=f"{TMP}/int_{pid}.json"
            if P[pid]["estado"]!="verde" or not os.path.exists(f): continue
            d=json.load(open(f)); mov=0
            for x in list(d["casadas"]):
                if x["id_banco"]<121560:
                    if x["id_banco"] in usados: d["casadas"].remove(x); d["novas"].append(x["registro"]); mov+=1
                    else: usados.add(x["id_banco"])
            if mov: json.dump(d,open(f,"w"),ensure_ascii=False); print("   ",pid,"casou com id antigo ja usado por outra prova:",mov,"viram novas")

# ---------------------------------------------------------------- 5. separa prontas x pendentes
TIPOS=[  # (tipo, regex do alerta) — o primeiro que casar da o tipo; alerta "ajuste à mão" nao bloqueia
    ("símbolo",r"PENDENTE: há um trecho desenhado|símbolos lidos de glifos|caractere estranho"),
    ("transcrição",r"PENDENTE: o texto deste trecho|texto desenhado no PDF"),
    ("fórmula",r"é pequena \(pode ser fórmula"),
    ("tabela",r"tabela transcrita automaticamente"),
    ("figura",r"pode estar cortada|tem texto dentro|texto curto solto junto da imagem|figura na pág"),
    ("texto depois das alternativas",r"há texto depois das alternativas"),
    ("hífen",r"hífen incerto"),
    ("alternativas",r"alternativa vazia|alternativas com texto idêntico|alternativas fora|alternativas encontradas|letras fora de ordem|alternativas em tabela"),
    ("gabarito",r"sem gabarito"),
]
def tipo_alerta(a):
    if a.startswith("ajuste à mão"): return None
    for t,rx in TIPOS:
        if re.search(rx,a): return t
    return "outro"
def problemas(r):
    """motivos que impedem publicar sem olhar (lista de (tipo, texto))"""
    m=[]
    if r["origem_texto"] in CORR.get("_fora",{}): m.append(("fora de propósito",CORR["_fora"][r["origem_texto"]]))   # incerta: nao se publica
    if r["origem_texto"] not in CORR:   # questao com correcao feita olhando a imagem: os alertas ja foram resolvidos
        for a in r.get("alertas",[]):
            t=tipo_alerta(a)
            if t: m.append((t,a))
    import copy; x=copy.deepcopy(r); _corr.aplica(x,CORR)
    s=json.dumps([x["statement"],x["alternativas"],x.get("apos_alternativas","")],ensure_ascii=False)
    if "(cid:" in s or re.search(r"[-]",s): m.append(("símbolo","símbolo sem tradução no texto ((cid:) ou U+E000–U+F8FF)"))
    al=x["alternativas"]
    if [a["letra"] for a in al] not in (list("ABCDE"),list("ABCD")): m.append(("alternativas","alternativas fora do padrão A–E"))
    elif any(not a["texto"].strip() for a in al): m.append(("alternativas","alternativa vazia"))
    if not re.sub(r"\{\{[^}]+\}\}","",x["statement"]).strip() and not x["imagens_src"]: m.append(("enunciado","enunciado vazio"))
    if re.search(r"\n\s*\(?A\)\s.+\n\s*\(?B\)\s",x["statement"]) and not CORR.get(r["origem_texto"],{}).get("itens_no_enunciado_ok"): m.append(("alternativas","alternativas dentro do enunciado"))
    refs={int(k) for k in re.findall(r"\{\{img:(\d+)\}\}",s)}
    if refs!=set(range(1,len(x["imagens_src"])+1)): m.append(("figura","imagens desencontradas do texto"))
    if x["gabarito"] not in list("ABCDE")+["anulada"]: m.append(("gabarito","sem gabarito"))
    return m
def recorte(pid,q,dest):
    """recorte das regioes da questao (caixas por pagina) num PNG so, empilhado"""
    import cv2,numpy as np
    pdf=pdf_usado(pid); partes=[]; DPI=110; s=DPI/72
    for pg,cx in sorted((q.get("caixas") or {}).items(),key=lambda kv:int(kv[0])):
        if not cx: continue
        x0=max(0,min(b[0] for b in cx)-6); y0=max(0,min(b[1] for b in cx)-6); x1=max(b[2] for b in cx)+6; y1=max(b[3] for b in cx)+6
        base=f"{TMP}/crop_{q['id']}_{pg}"
        sh(["pdftoppm","-r",str(DPI),"-f",pg,"-l",pg,"-x",str(int(x0*s)),"-y",str(int(y0*s)),"-W",str(int((x1-x0)*s)),"-H",str(int((y1-y0)*s)),"-png","-singlefile",pdf,base])
        if os.path.exists(base+".png"): partes.append(cv2.imread(base+".png")); os.remove(base+".png")
    if not partes: return False
    w=max(p.shape[1] for p in partes)
    partes=[cv2.copyMakeBorder(p,0,4,0,w-p.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for p in partes]
    cv2.imwrite(dest,np.vstack(partes)); return True
@etapa("separa")
def separa():
    for f in glob.glob(PEND+"/*"):
        if os.path.isfile(f): os.remove(f)   # a lista de pendentes e refeita a cada rodada
    for pid in PIDS:
        st=P[pid]; st.update(prontas=[],pendentes={},novas=0,casadas=0,do_banco_antigo=0,gab_corrigido=[])
        if st["estado"]!="verde" or not A.banco:
            if os.path.exists(pasta(pid)+"/questoes.json") and st["estado"]!="verde":
                st["pendentes"]={q["id"]:[("prova vermelha",st["motivo"])] for q in json.load(open(pasta(pid)+"/questoes.json"))}
            continue
        d=json.load(open(f"{TMP}/int_{pid}.json")); qs={q["id"]:q for q in json.load(open(pasta(pid)+"/questoes.json"))}
        regs=[(r,None) for r in d["novas"]]+[(x["registro"],x) for x in d["casadas"]]
        for r,x in regs:
            # questao que o extrator leu sem letra (ex.: alternativas numa linha so) e que foi corrigida a mao olhando o recorte:
            # o gabarito passa a ser o do PDF oficial (leitura independente), nunca outro
            o_=r["origem_texto"]
            if o_ in st.get("sem_letra_oficial",{}) and o_ in CORR and o_ not in CORR.get("_fora",{}) and r.get("gabarito") in (None,st["sem_letra_oficial"][o_]) and st["sem_letra_oficial"][o_] in list("ABCDE")+["anulada"]:
                r["gabarito"]=st["sem_letra_oficial"][o_]; st["sem_letra"]=[x for x in st["sem_letra"] if x!=o_]
            m=problemas(r)
            if r["origem_texto"] in st.get("sem_letra",[]): m.append(("gabarito","o extrator não leu a letra desta questão (o oficial tem)"))
            if x and x["sim"]<0.97 and r["origem_texto"] not in CORR.get("_casa",{}): m.append(("casamento",f"semelhança {x['sim']} com a questão {x['id_banco']} do banco"))
            if m: st["pendentes"][r["origem_texto"]]=m
            else: st["prontas"].append(r["origem_texto"])
            if x:
                st["casadas"]+=1; st["do_banco_antigo"]+=x["id_banco"]<10000
                if x["gab_banco"]!=x["gab_oficial"]: st["gab_corrigido"].append([x["id_banco"],x["gab_banco"],x["gab_oficial"]])
            else: st["novas"]+=1
        for o,m in st["pendentes"].items():
            q=qs[o]; img=f"{PEND}/{o}.png"; ok=recorte(pid,q,img)
            r=next(r for r,_ in regs if r["origem_texto"]==o)
            json.dump({"origem":o,"prova":pid,"arquivo":CAT[pid]["caminho"],"paginas":q.get("paginas"),"motivos":[{"tipo":t,"texto":a} for t,a in m],
                       "recorte":os.path.basename(img) if ok else None,"statement":r["statement"],"alternativas":r["alternativas"],
                       "apos_alternativas":r.get("apos_alternativas",""),"imagens":[os.path.relpath(i,R) for i in r["imagens_src"]],"gabarito":r["gabarito"]},
                      open(f"{PEND}/{o}.json","w"),ensure_ascii=False,indent=1)
        for n in st.get("nao_extraidas",[]):
            o=f"{pid}-Q{n:03d}"; st["pendentes"][o]=[("não extraída","o extrator não achou o cabeçalho desta questão no PDF")]
            json.dump({"origem":o,"prova":pid,"arquivo":CAT[pid]["caminho"],"paginas":None,"motivos":[{"tipo":"não extraída","texto":"o extrator não achou o cabeçalho desta questão no PDF"}],
                       "recorte":None,"statement":"","alternativas":[],"apos_alternativas":"","imagens":[],"gabarito":None},open(f"{PEND}/{o}.json","w"),ensure_ascii=False,indent=1)
        # int_*.json para o publica.py: pendentes de fora; prova_completa so com a prova inteira pronta
        d["pendentes"]=sorted(st["pendentes"]); d["prova_completa"]=not [o_ for o_ in st["pendentes"] if not str(CORR.get("_fora",{}).get(o_,"")).startswith("francês")]   # francês fora por decisão: não impede a prova completa
        json.dump(d,open(f"{TMP}/int_{pid}.json","w"),ensure_ascii=False)

# ---------------------------------------------------------------- 6. classifica as novas (vizinho mais parecido)
AREA={"NATUREZA":"naturezas","HUMANAS":"humanas","MATEM":"exatas","LINGUAGENS":"linguagens"}
def limpa_txt(s): return re.sub(r"\{\{[^}]+\}\}|\\[()]|[*_#]|<[^>]+>"," ",s or "").lower()
@etapa("classifica")
def classifica():
    if not A.banco: return
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.preprocessing import normalize
    base=[q for f in glob.glob(A.banco+"/final/partes/*.json") for q in json.load(open(f)) if q.get("subassunto_codigo") and (q.get("origem_texto") or "").split("-")[0] not in PIDS]   # sem as proprias questoes deste lote (rodadas anteriores)
    txt=lambda st,al:limpa_txt(st)[-2500:]+" "+" ".join(limpa_txt(a["texto"]) for a in al)
    V=TfidfVectorizer(strip_accents="unicode",ngram_range=(1,2),min_df=2,max_df=0.5,sublinear_tf=True,max_features=400000)
    X=V.fit_transform([txt(q["statement"],q["alternativas"]) for q in base]); X=normalize(X)
    areas=[q.get("area_codigo") for q in base]
    mats=[q.get("materia_codigo") for q in base]
    def ufjf_materia(pid,num):   # UFJF/PISM: a materia de cada questao vem dos titulos do gabarito oficial (4 materias de 5 questoes)
        import subprocess as _sp
        g=gab_id(pid); t=_sp.run(["pdftotext","-layout",R+"/"+CAT[g]["caminho"],"-"],capture_output=True,text=True).stdout
        N={"língua portuguesa":"portugues","literaturas":"literatura","matemática":"matematica","química":"quimica","física":"fisica","biologia":"biologia","geografia":"geografia","história":"historia"}
        seq=[N[m.lower()] for m in re.findall(r"(?i)língua portuguesa|literaturas|matemática|química|física|biologia|geografia|história",t)][:4]
        return seq[(num-1)//5] if len(seq)==4 and 1<=num<=20 else None
    def ufrgs_materia(pid,num):   # UFRGS: a materia de cada questao vem do titulo da secao do gabarito oficial (disciplinas do nome do arquivo)
        import gab_ufrgs,subprocess as _sp
        g=gab_id(pid); t=_sp.run(["pdftotext","-layout",R+"/"+CAT[g]["caminho"],"-"],capture_output=True,text=True).stdout
        N={"biologia":"biologia","espanhol":"espanhol","fisica":"fisica","geografia":"geografia","historia":"historia","ingles":"ingles","literatura":"literatura","matematica":"matematica","quimica":"quimica","portugues":"portugues"}
        pads=[gab_ufrgs.TIT[d.lower()] for d in gab_ufrgs.disciplinas(CAT[pid]["arquivo"])]
        for tit,mp in gab_ufrgs._parse(t,None):
            n_=gab_ufrgs._n(tit)
            if num in mp and any(re.fullmatch(p_,n_) or (p_=="literatura" and n_.startswith("literatura")) for p_ in pads):
                return next((v for k,v in N.items() if n_.startswith(k) or (k=="portugues" and "portugues" in n_)),None)
        return None
    REL["classificacao"]=cl={}
    for pid in PIDS:
        if P[pid]["estado"]!="verde": continue
        d=json.load(open(f"{TMP}/int_{pid}.json"))
        for r in d["novas"]:
            if r["origem_texto"] in d["pendentes"]: continue
            for a_,b_,n_ in CORR.get("_area",{}).get(pid,[]):   # faixa de questoes -> area (prova com varias areas e titulo nao lido pelo extrator)
                if a_<=r["numero"]<=b_: r["area_prova"]=n_
            ar=next((v for k,v in AREA.items() if k in (r.get("area_prova") or "").upper()),None)
            v=normalize(V.transform([txt(r["statement"],r["alternativas"])])); sims=(X@v.T).toarray().ravel()
            if ar: sims=sims*[a==ar for a in areas]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UFJF":
                _m=ufjf_materia(r["origem_texto"].split("-")[0],int(r["origem_texto"][-3:]))
                if _m: sims=sims*[m==_m for m in mats]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UFRGS":
                _m=ufrgs_materia(r["origem_texto"].split("-")[0],int(r["origem_texto"][-3:]))
                if _m: sims=sims*[m==_m for m in mats]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UFLA":   # UFLA/PAS: a materia vem da faixa de numeros do caderno (cabecalho da prova)
                _p=r["origem_texto"].split("-")[0]; _n=r["numero"]
                _f=[(1,10,{"biologia"}),(11,20,{"fisica"}),(21,30,{"matematica"}),(31,40,{"quimica"})] if _p=="P8800" else \
                   [(1,8,{"geografia"}),(9,16,{"historia"}),(17,22,{"filosofia","sociologia"}),(23,30,{"ingles"} if r.get("idioma")=="inglês" else {"espanhol"}),(31,40,{"portugues","literatura"})] if _p=="P8799" else \
                   [(1,7,{"biologia"}),(8,14,{"fisica"}),(15,21,{"quimica"}),(22,30,{"matematica"}),(31,35,{"geografia"}),(36,40,{"historia"}),(41,45,{"filosofia","sociologia"}),(46,50,{"ingles"} if r.get("idioma")=="inglês" else {"espanhol"}),(51,60,{"portugues","literatura"})]
                _m=next((m_ for a_,b_,m_ in _f if a_<=_n<=b_),None)
                if _m: sims=(X@v.T).toarray().ravel()*[m in _m for m in mats]   # ignora area_prova do extrator (cabecalho errado)
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UNIFAL":   # UNIFAL-MG: materia pela faixa de numeros do caderno (1-10 Portugues/Literatura, 11-15 lingua, 16-20 Artes, 21-25 Ed. Fisica, 26-35 Mat, 36-40 Qui, 41-45 Fis, 46-50 Bio, 51-55 His, 56-60 Geo, 61-65 Fil, 66-70 Soc)
                _n=r["numero"]; _f=[(1,6,{"portugues"}),(7,10,{"literatura","portugues"}),(11,15,{"ingles"} if r.get("idioma")=="inglês" else {"espanhol"}),(16,20,{"artes"}),(21,25,{"educacao_fisica"}),(26,35,{"matematica"}),(36,40,{"quimica"}),(41,45,{"fisica"}),(46,50,{"biologia"}),(51,55,{"historia"}),(56,60,{"geografia"}),(61,65,{"filosofia"}),(66,70,{"sociologia"})]
                _m=next((m_ for a_,b_,m_ in _f if a_<=_n<=b_),None)
                if _m: sims=(X@v.T).toarray().ravel()*[m in _m for m in mats]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UFSM":   # UFSM: materia pela faixa de numeros do gabarito (ensino medio/tecnicos); 2024-1: so 38-40 (idioma), o resto sem restricao de area
                _p=r["origem_texto"].split("-")[0]; _n=r["numero"]; P_LP={"portugues","literatura"}
                _f={"P9297":[(1,12,P_LP),(13,24,{"matematica"}),(25,38,{"fisica","quimica","biologia"}),(39,50,{"historia","geografia","filosofia","sociologia"})],
                    "P9299":[(1,10,P_LP),(11,20,{"matematica"}),(21,26,{"biologia"}),(27,32,{"fisica"}),(33,38,{"quimica"}),(39,42,{"historia"}),(43,46,{"geografia"}),(47,48,{"filosofia"}),(49,50,{"sociologia"})]}.get(_p)
                if _f: _m=next((m_ for a_,b_,m_ in _f if a_<=_n<=b_),None)
                else: _m={"inglês":{"ingles"},"espanhol":{"espanhol"}}.get(r.get("idioma")) if _n>=38 else None
                sims=(X@v.T).toarray().ravel()*([m in _m for m in mats] if _m else 1)
                if not _f and _n<38: sims=sims*[m not in ("ingles","espanhol") for m in mats]   # 2024-1: ate a 37 nao ha lingua estrangeira
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UNIMONTES":   # UNIMONTES: a materia vem da secao da prova ("PROVA DE ...", gravada pelo mutirao_unimontes/01_prepara.py)
                _mm=json.load(open(f"{FA}/correcoes/unimontes_materia.json")).get(r["origem_texto"])
                if _mm: sims=(X@v.T).toarray().ravel()*[m==_mm for m in mats]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UNITINS":   # UNITINS: a materia vem da faixa de numeros (ordem das provas na capa do caderno)
                _p=r["origem_texto"].split("-")[0]; _n=r["numero"]; _PL={"portugues","literatura"}; _H={"historia","sociologia","filosofia"}; _G={"geografia","sociologia"}
                _idi={"ingles"} if r.get("idioma")=="inglês" else {"espanhol"}
                _f=[(1,10,{"fisica"}),(11,20,{"biologia"}),(21,30,{"matematica"}),(31,40,_H),(41,50,_G),(51,60,{"quimica"})] if _p=="P9652" else \
                   [(1,15,_PL),(16,20,_idi)] if _p=="P9654" else \
                   [(1,5,{"fisica"}),(6,10,{"matematica"}),(11,15,{"quimica"}),(16,20,{"biologia"}),(21,25,_H),(26,30,_G),(31,45,_PL),(46,50,_idi)] if _p=="P9667" else \
                   [(1,5,{"fisica"}),(6,10,{"biologia"}),(11,15,{"matematica"}),(16,20,_H),(21,25,_G),(26,30,{"quimica"}),(31,45,_PL),(46,50,_idi)]
                _m=next((m_ for a_,b_,m_ in _f if a_<=_n<=b_),None)
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="PUC GOIÁS":   # PUC-GO: a materia de cada questao vem da legenda do gabarito oficial (B, F, FIS, G, H, I, L, M, P, Q)
                import gab_pucgo
                _p=r["origem_texto"].split("-")[0]; _d=gab_pucgo.le(R+"/"+CAT[gab_id(_p)]["caminho"]).get(r["numero"],(None,None))[1]
                _m={"B":{"biologia"},"F":{"filosofia","sociologia"},"FIS":{"fisica"},"G":{"geografia"},"H":{"historia"},"I":{"ingles"},"L":{"literatura"},"M":{"matematica"},"P":{"portugues"},"Q":{"quimica"}}.get(_d)
                if _m: sims=(X@v.T).toarray().ravel()*[m in _m for m in mats]
            if CAT[r["origem_texto"].split("-")[0]].get("vestibular")=="UNAERP":   # UNAERP: a materia vem da faixa de numeros do gabarito oficial (Portugues 1-10, Geografia 11-18, Historia 19-26, Fisica 27-34, Matematica 35-44, Quimica 45-52, Biologia 53-60)
                _m=next((m_ for a_,b_,m_ in [(1,10,{"portugues","literatura"}),(11,18,{"geografia"}),(19,26,{"historia"}),(27,34,{"fisica"}),(35,44,{"matematica"}),(45,52,{"quimica"}),(53,60,{"biologia"})] if a_<=r["numero"]<=b_),None)
                if _m: sims=(X@v.T).toarray().ravel()*[m in _m for m in mats]
            top=sims.argsort()[::-1][:10]; voto=collections.Counter()
            for i in top: voto[base[i]["subassunto_codigo"]]+=sims[i]
            sub,peso=voto.most_common(1)[0]; conf=round(peso/max(1e-9,sum(voto.values())),2)
            cl[r["origem_texto"]]={"subassunto":sub,"confianca":conf,"sim1":round(float(sims[top[0]]),2),"vizinho":base[top[0]]["id"],
                                   "baixa":bool(conf<0.35 or sims[top[0]]<0.25)}
    # conferência feita à mão (correcoes/<lote>_classif.txt, uma linha "origem subassunto"): vale mais que o vizinho mais parecido
    cf=f"{FA}/correcoes/{LOTE}_classif.txt"; REL["classif_corrigidas"]=0
    if os.path.exists(cf):
        for L_ in open(cf):
            if L_.strip() and not L_.startswith("#"):
                o_,sub_=L_.split()
                if o_ in cl: REL["classif_corrigidas"]+=cl[o_]["subassunto"]!=sub_; cl[o_].update(subassunto=sub_,baixa=False,conferida=True)
    if os.path.exists(cf):   # so com o arquivo de conferencia: as demais de confianca baixa foram revistas e o vizinho estava certo
        for v_ in cl.values():
            if v_["baixa"]: v_["baixa"]=False; v_["conferida"]=True
    json.dump(cl,open(f"{OUTD}/classificacao.json","w"),ensure_ascii=False,indent=0)

# ---------------------------------------------------------------- 7. publica
@etapa("publica")
def publica():
    if not A.banco: return
    ints=[f"{TMP}/int_{pid}.json" for pid in PIDS if P[pid]["estado"]=="verde"]
    if not ints: return
    r=sh(["python3",EN+"/publica.py",A.banco,CORRF]+ints,cwd=R)
    open(f"{TMP}/logs/publica.log","w").write(r.stdout+r.stderr); REL["publica"]=r.stdout[-3000:]
    if r.returncode: print(r.stdout[-2000:],r.stderr[-3000:]); raise SystemExit("publica.py falhou")
    parte=A.banco+"/final/partes/banco_parte_%s.json"%os.environ.get("PARTE","28")
    cl=REL.get("classificacao",{}); linhas=[f"{q['id']} {cl[q['origem_texto']]['subassunto']}" for q in json.load(open(parte))
                                            if q.get("origem_texto") in cl and not q.get("subassunto_codigo")]
    open(f"{OUTD}/classif.txt","w").write("\n".join(linhas)+"\n")
    if linhas:
        r=sh(["python3",EN+"/grava_classif.py",parte,f"{OUTD}/classif.txt","0"],cwd=R); REL["grava_classif"]=r.stdout.strip()[:500]
        if r.returncode: print(r.stderr[-2000:]); raise SystemExit("grava_classif.py falhou")

# ---------------------------------------------------------------- 8. verifica e relatorio
@etapa("verifica")
def verifica():
    if not A.banco: return
    vp=[pid for pid in PIDS if P[pid]["estado"]=="verde"]
    if not vp: return
    r=sh(["python3",FA+"/verifica_lote.py",A.banco,f"{TMP}"]+vp,cwd=R); REL["verifica"]=r.stdout.strip(); REL["verifica_ok"]=r.returncode==0
    print(r.stdout[-3000:],r.stderr[-2000:])
def relatorio():
    REL["tempo_s"]=TEMPO; tp=collections.Counter(); tot=collections.Counter()
    for pid in PIDS:
        st=P[pid]; REL["provas"][pid]={k:v for k,v in st.items() if k!="pendentes"}
        REL["provas"][pid]["pendentes"]={o:[t for t,_ in m] for o,m in st.get("pendentes",{}).items()}
        for m in st.get("pendentes",{}).values(): tp[m[0][0]]+=1
        tot["prontas"]+=len(st.get("prontas",[])); tot["pendentes"]+=len(st.get("pendentes",{}))
        for k in ("novas","casadas","do_banco_antigo"): tot[k]+=st.get(k,0)
        tot["gab_corrigido"]+=len(st.get("gab_corrigido",[]))
    cl=REL.get("classificacao",{}); REL["totais"]=dict(tot); REL["pendentes_por_tipo"]=dict(tp.most_common())
    json.dump(REL,open(f"{OUTD}/relatorio.json","w"),ensure_ascii=False,indent=1)
    L=[f"# Fábrica v2 — lote {LOTE}","",f"Gerado por `ferramentas_nuvem/fabrica/roda_lote.py` em {time.strftime('%d/%m/%Y %H:%M')} (sem IA).","",
       "| Prova | Arquivo | Estado | Questões | Prontas | Pendentes | Novas | Já no banco (antigo) | Gabaritos corrigidos | Prova completa |","|---|---|---|---|---|---|---|---|---|---|"]
    for pid in PIDS:
        st=P[pid]; n=len(st.get("prontas",[]))+len(st.get("pendentes",{}))
        L.append(f"| {pid} | {CAT[pid]['arquivo']} | {st['estado']}{' ('+st['motivo']+')' if st['motivo'] else ''} | {n} | {len(st.get('prontas',[]))} | {len(st.get('pendentes',{}))} | {st.get('novas',0)} | {st.get('casadas',0)} ({st.get('do_banco_antigo',0)}) | {len(st.get('gab_corrigido',[]))} | {'sim' if st['estado']=='verde' and not st.get('pendentes') else 'não'} |")
    L+=["",f"**Total:** {tot['prontas']} prontas sem IA, {tot['pendentes']} pendentes, {tot['novas']} novas, {tot['casadas']} já no banco, {tot['gab_corrigido']} gabaritos corrigidos pelo oficial.","",
        "## Pendentes por tipo (o primeiro motivo de cada questão)",""]+[f"- {t}: {n}" for t,n in tp.most_common()]
    L+=["","Recortes, texto extraído e motivo de cada pendente: `_banco/pendentes/%s/`. Mutirão: `ferramentas_nuvem/fabrica/mutirao.py %s`."%(LOTE,LOTE),"",
        "## Classificação automática (vizinho mais parecido)","",f"- classificadas: {len(cl)}; confiança baixa (para confirmar): {sum(v['baixa'] for v in cl.values())}","",
        "## Tempo de cada etapa",""]+[f"- {k}: {v} s" for k,v in TEMPO.items()]
    if "verifica" in REL: L+=["","## Verificação","","```",REL["verifica"],"```"]
    open(f"{OUTD}/relatorio.md","w").write("\n".join(L)+"\n"); print("\n".join(L))

baixa(); extrai(); gabarito(); casa(); separa(); classifica(); publica(); verifica(); relatorio()

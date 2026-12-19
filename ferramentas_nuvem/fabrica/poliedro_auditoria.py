# Junta os resultados dos lotes Poliedro (_fabrica_tmp/<lote>/int_*.json + _banco/fabrica/<lote>/relatorio.json) numa auditoria de gabarito.
# Uso: poliedro_auditoria.py <lote>...   -> _banco/fabrica/poliedro_auditoria.json (acumula por prova) e imprime o resumo por ano
import json,glob,os,sys,collections
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT,poli_n
OUT=R+"/_banco/fabrica/poliedro_auditoria.json"; A=json.load(open(OUT)) if os.path.exists(OUT) else {}
for lote in sys.argv[1:]:
    if lote.endswith("b"): continue   # rodada incremental (so completa provas ja auditadas): nao sobrescreve os gabaritos errados achados na primeira
    rel=json.load(open(f"{R}/_banco/fabrica/{lote}/relatorio.json"))["provas"]
    for pid,v in rel.items():
        c=CAT[pid]
        if v.get("estado")!="verde":
            A[pid]={"ano":c["ano"],"simulado":poli_n(pid),"dia":c["dia"],"lote":lote,"estado":"vermelha","motivo":v.get("motivo"),"conferidas":0,"ja_no_banco":0,"novas":0,"gabarito_banco_errado":[],"explicacao_contradiz":[]}; continue
        f=f"{R}/_fabrica_tmp/{lote}/int_{pid}.json"
        d=json.load(open(f)) if os.path.exists(f) else {"casadas":[],"novas":[]}
        dif=[(x["id_banco"],x["numero"],x["idioma"],x["gab_banco"],x["gab_oficial"],bool(x["tem_coment"])) for x in d["casadas"] if x["gab_banco"]!=x["gab_oficial"]]
        gc=v.get("gab_conteudo") or {}
        A[pid]={"ano":c["ano"],"simulado":poli_n(pid),"dia":c["dia"],"lote":lote,"estado":"verde","chaves_oficiais":(v.get("gabarito") or {}).get("chaves"),
                "conferidas":len(d["casadas"])+len(d["novas"]),"ja_no_banco":len(d["casadas"]),"novas":len(d["novas"]),
                "gabarito_banco_errado":dif,"explicacao_contradiz":gc.get("explicacao_contradiz",[]),"explicacao_confirma":gc.get("explicacao_confirma"),
                "pendentes":v.get("pendentes"),"completa":v.get("prova_completa")}
json.dump(A,open(OUT,"w"),ensure_ascii=False,indent=0)
por=collections.defaultdict(lambda:[0,0,0,0,0])
for p,a in A.items():
    s=por[a["ano"]]; s[0]+=1; s[1]+=a["conferidas"]; s[2]+=a["ja_no_banco"]; s[3]+=len(a["gabarito_banco_errado"]); s[4]+=len(a.get("explicacao_contradiz",[]))
print("ano | provas | conferidas | já no banco | gabaritos do banco errados | explicação contradiz")
for a in sorted(por): print(a,*por[a],sep=" | ")

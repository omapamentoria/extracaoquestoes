# Junta os resultados dos lotes SAS (_fabrica_tmp/<lote>/int_*.json + _banco/fabrica/<lote>/relatorio.json) numa auditoria de gabarito.
# Uso: sas_auditoria.py <lote>...   -> _banco/fabrica/sas_auditoria.json (acumula por prova) e imprime o resumo por ano
import json,glob,os,sys,collections
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT,sas_n
OUT=R+"/_banco/fabrica/sas_auditoria.json"; A=json.load(open(OUT)) if os.path.exists(OUT) else {}
for lote in sys.argv[1:]:
    rel=json.load(open(f"{R}/_banco/fabrica/{lote}/relatorio.json"))["provas"]
    for f in sorted(glob.glob(f"{R}/_fabrica_tmp/{lote}/int_*.json")):
        d=json.load(open(f)); pid=d["pid"]; c=CAT[pid]; v=rel.get(pid,{})
        if v.get("estado")!="verde": continue
        dif=[(x["id_banco"],x["numero"],x["idioma"],x["gab_banco"],x["gab_oficial"],bool(x["tem_coment"])) for x in d["casadas"] if x["gab_banco"]!=x["gab_oficial"]]
        gc=v.get("gab_conteudo") or {}
        A[pid]={"ano":c["ano"],"simulado":sas_n(pid),"dia":c["dia"],"lote":lote,"chaves_oficiais":(v.get("gabarito") or {}).get("chaves"),
                "conferidas":len(d["casadas"])+len(d["novas"]),"ja_no_banco":len(d["casadas"]),"novas":len(d["novas"]),
                "gabarito_banco_errado":dif,"explicacao_nao_confere":gc.get("explicacao_nao_confere",[]),"cor":gc.get("cor_prova")}
json.dump(A,open(OUT,"w"),ensure_ascii=False,indent=0)
por=collections.defaultdict(lambda:[0,0,0,0,0])
for p,a in A.items():
    s=por[a["ano"]]; s[0]+=1; s[1]+=a["conferidas"]; s[2]+=a["ja_no_banco"]; s[3]+=len(a["gabarito_banco_errado"]); s[4]+=len(a["explicacao_nao_confere"])
print("ano | provas | conferidas | já no banco | gabaritos do banco errados | explicação não confere")
for a in sorted(por): print(a,*por[a],sep=" | ")

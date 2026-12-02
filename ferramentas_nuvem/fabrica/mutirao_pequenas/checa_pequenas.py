# Checagem própria das instituições pequenas: python3 checa_pequenas.py <banco> <parte> [<parte>...]
import json,re,sys,glob,collections
B=sys.argv[1]; PARTES=sys.argv[2:]
tax={l.split()[0] for l in open("/home/user/extracaoquestoes/unificacao/classif/taxonomia.txt",encoding="utf-8") if re.match(r"^A\d{3}-\d\d\s",l)}
ids=collections.Counter()
for f in glob.glob(B+"/final/partes/banco_parte_*.json"):
    for q in json.load(open(f)): ids[str(q["id"])]+=1
print("ids repetidos no banco inteiro:",[i for i,c in ids.items() if c>1][:10])
for p in PARTES:
    qs=json.load(open(f"{B}/final/partes/banco_parte_{p}.json")); por=collections.defaultdict(list)
    for q in qs: por[q["prova_completa"]].append(q)
    print("parte",p,len(qs),"questões")
    for pc,L in sorted(por.items()):
        ords=sorted(q["prova_completa_ordem"] for q in L if q.get("idioma") in (None,"","None","inglês")) 
        ok_ord=all(isinstance(o,int) for o in ords) and ords==list(range(1,len(ords)+1))
        bad_g=[q["id"] for q in L if q["gabarito"] not in list("ABCDE")+["anulada"]]
        bad_c=[q["id"] for q in L if q.get("subassunto_codigo") not in tax]
        bad_n=[q["id"] for q in L if q.get("nota_revisao") not in (None,"") and not isinstance(q["nota_revisao"],(int,float))]
        import os
        miss=[im for q in L for im in re.findall(r"\{\{img:(\d+)\}\}",q["statement"]) if not os.path.exists(f"{B}/imagens/{q['id']}_{im}.webp")]
        print(f"  {pc}: {len(L)} q, ordem {'ok' if ok_ord else 'PROBLEMA'}, gab ruim {bad_g}, classif ruim {len(bad_c)}, nota_revisao texto {bad_n}, imagens faltando {miss[:3]}")

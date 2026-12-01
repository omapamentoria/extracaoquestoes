# Grava no parte publicado a classificação conferida (correcoes/uece_classif.txt: "origem subassunto"); o publica.py não regrava questão já publicada.
# Uso: 05_aplica_classif.py <banco_parte_55.json>
import json,sys
R="/home/user/extracaoquestoes"
M=json.load(open(R+"/docs/plataforma/mapa_banco_2026-09-30.json"))
SUB={s["codigo"]:s for s in M["subassuntos"] if s["ativo"]}; ASS={a["codigo"]:a for a in M["assuntos"]}; MAT={m["codigo"]:m for m in M["materias"]}
cl=dict(l.split() for l in open(R+"/ferramentas_nuvem/fabrica/correcoes/uece_classif.txt") if l.startswith("P"))
f=sys.argv[1]; raw=open(f).read(); L=json.loads(raw); n=0
for q in L:
    s=cl.get(q["origem_texto"])
    if not s: continue
    a=ASS[SUB[s]["assunto_codigo"]]; m=MAT[a["materia_codigo"]]
    novo={"area_codigo":m["area_codigo"],"materia_codigo":m["codigo"],"assunto_codigo":a["codigo"],"subassunto_codigo":s}
    if any(q.get(k)!=v for k,v in novo.items()): q.update(novo); n+=1
json.dump(L,open(f,"w"),ensure_ascii=False,indent=None if raw.count("\n")<=1 else 1)
print("classificações gravadas/alteradas:",n,"de",len(L))

# UNEMAT, depois do roda_lote: (1) idioma nas questões do banco antigo casadas (o publica.py não marca); (2) as entradas novas de gabarito corrigido
# saem de comentarios_a_refazer_2026-11.json para um arquivo próprio; (3) notas de gabarito em final/notas_gabarito_unemat.json. Idempotente.
import json,glob,subprocess,re,collections
B="/home/user/banco-de-questoes"
n=0
for f in glob.glob(B+"/final/partes/*.json"):
    Q=json.load(open(f)); ch=False
    for q in Q:
        o=q.get("origem_texto") or ""
        if q.get("vestibular")=="UNEMAT" and re.search(r"-Q\d+-(ING|ESP)$",o):
            idi="inglês" if o.endswith("ING") else "espanhol"
            if q.get("idioma")!=idi: q["idioma"]=idi; ch=True; n+=1
    if ch: json.dump(Q,open(f,"w"),ensure_ascii=False,indent=1)
print("idioma marcado em",n)
F=B+"/final/comentarios_a_refazer_2026-11.json"
old=json.loads(subprocess.run(["git","-C",B,"show","HEAD:final/comentarios_a_refazer_2026-11.json"],capture_output=True,text=True).stdout)
cur=json.load(open(F)); ids={x["id"] for x in old}; novo=[x for x in cur if x["id"] not in ids]
json.dump(novo,open(B+"/final/comentarios_a_refazer_2026-12_unemat.json","w"),ensure_ascii=False,indent=1)
json.dump(old,open(F,"w"),ensure_ascii=False,indent=1)   # volta ao que estava
print("gabaritos corrigidos (comentário a refazer):",len(novo))
notas={}
for x in novo:
    notas[str(x["id"])]=f"Gabarito corrigido: o banco antigo trazia {x['gabarito_antigo']}; o gabarito oficial da própria prova ({x['fonte'].replace('gabarito oficial do ','')}) traz {x['gabarito']}. Comentário apagado para ser refeito."
Q=[q for f in glob.glob(B+"/final/partes/*.json") for q in json.load(open(f)) if q.get("vestibular")=="UNEMAT"]
for q in Q:
    pc=q.get("prova_completa") or ""
    if pc.startswith(("UNEMAT 2022","UNEMAT 2023")): notas.setdefault(str(q["id"]),"Gabarito PRELIMINAR da UNEMAT (o Drive não traz o definitivo); tratado como oficial por decisão do Matheus.")
    if pc.startswith("UNEMAT 2024"): notas.setdefault(str(q["id"]),"Gabarito oficial após recursos (divulgado em 15/12/2023); o Drive só traz o preliminar, mas o definitivo foi baixado e usado.")
    if pc=="UNEMAT 2013 2º semestre - dia 2": notas.setdefault(str(q["id"]),"Gabarito do Caderno II (vespertino) de 2013/2; o banco antigo usava o do Caderno I em várias questões.")
json.dump(notas,open(B+"/final/notas_gabarito_unemat.json","w"),ensure_ascii=False,indent=1); print(len(notas),"notas")

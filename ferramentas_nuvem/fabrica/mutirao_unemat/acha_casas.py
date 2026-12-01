# Depois que um texto-base foi movido para o começo de uma questão, a semelhança com a questão do banco antigo cai e o integra.py a trata como NOVA
# (duplicata). Aqui: para cada questão nova, compara só as ALTERNATIVAS (e o fim do enunciado) com as questões do banco antigo da mesma banca/ano que
# ficaram sem par; se forem iguais, grava o par em casas.json (que o 02_correcoes.py lê como "_casa"). Uso: acha_casas.py PID...
import json,glob,re,sys,difflib
R="/home/user/extracaoquestoes"; F=R+"/ferramentas_nuvem/fabrica/mutirao_unemat/casas.json"; B="/home/user/banco-de-questoes/final/partes"
C=json.load(open(F)); norm=lambda s:re.sub(r"\W+","",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|\\[()]","",s or "").lower())
banco={}
for f in glob.glob(B+"/*.json"):
    for q in json.load(open(f)):
        if str(q.get("vestibular") or q.get("exam")).upper()=="UNEMAT" and int(q["id"])<970000: banco[int(q["id"])]=q
def altkey(al): return "|".join(norm(a["texto"]) for a in al)
for pid in sys.argv[1:]:
    d=json.load(open(f"{R}/_fabrica_tmp/unemat/int_{pid}.json")); usados={v[0] for v in C.values()}
    for r in d["novas"]:
        ka=altkey(r["alternativas"]); best=(0,None)
        for i in d["banco_sem_par"]:
            q=banco.get(i)
            if not q or i in usados: continue
            s=difflib.SequenceMatcher(None,ka,altkey(q["alternativas"])).ratio()
            if s>best[0]: best=(s,i)
        if best[0]>=0.9:
            q=banco[best[1]]; sf=difflib.SequenceMatcher(None,norm(r["statement"])[-300:],norm(q["statement"])[-300:]).ratio()
            print(pid,r["origem_texto"],"->",best[1],"alts",round(best[0],3),"fim do enunciado",round(sf,3),"| número no banco",q.get("number"))
            if sf>=0.6 or (best[0]>=0.97 and str(q.get("number"))==str(r["numero"])): C[r["origem_texto"]]=[best[1],round(best[0],3)]; usados.add(best[1])
json.dump(C,open(F,"w"),indent=1,ensure_ascii=False)

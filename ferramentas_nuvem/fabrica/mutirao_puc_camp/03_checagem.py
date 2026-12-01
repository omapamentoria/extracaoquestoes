#!/usr/bin/env python3
# Checagem própria da PUC-Campinas: todas as questões de cada prova, ordem sem repetir/faltar, nome da prova, imagens existentes,
# gabarito = oficial (releitura pelo gab_puc.py), classificação conferida (correcoes/puc_camp_classif.txt), ids sem repetição no banco todo.
import json,glob,re,os,sys,collections
R="/home/user/extracaoquestoes"; BC=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica"]
from catalogo import CAT
import gab_puc
prov=json.load(open(R+"/ferramentas_nuvem/fabrica/mutirao_puc_camp/provas.json"))
NQ={}
Q=json.load(open(BC+"/final/partes/banco_parte_54.json")); ok=True
def erro(m):
    global ok; ok=False; print("ERRO",m)
# ids únicos no banco inteiro
ids=collections.Counter(q["id"] for f in glob.glob(BC+"/final/partes/*.json") for q in json.load(open(f)))
rep=[i for i,n in ids.items() if n>1]
if rep: erro(f"ids repetidos no banco: {rep[:5]}")
if not all(510000<=q["id"]<530000 for q in Q): erro("id fora da faixa 510000-529999")
classif={l.split()[0]:l.split()[1] for l in open(R+"/ferramentas_nuvem/fabrica/correcoes/puc_camp_classif.txt") if l.strip() and not l.startswith("#")}
pr=collections.defaultdict(list)
for q in Q: pr[q["prova_completa"]].append(q)
print(len(Q),"questões,",len(pr),"provas")
for nome,qs in sorted(pr.items()):
    ordem=sorted(int(q["prova_completa_ordem"]) for q in qs)
    esp=list(range(1,max(ordem)+1))
    if ordem!=esp: erro(f"{nome}: ordem {ordem[:5]}... não é 1..{max(ordem)} sem repetir")
    if not re.fullmatch(r"PUC-CAMPINAS \d{4} (regular|1º semestre|2º semestre) - dia [12]",nome): erro(f"nome fora do padrão: {nome}")
    # gabarito oficial relido
    pid=qs[0]["origem_texto"].split("-Q")[0]; g=gab_puc.le(R+"/"+CAT[CAT[pid]["gabarito_ids"]]["caminho"],None,pid)
    for q in qs:
        n=int(q["prova_completa_ordem"]); o=g.get((n,None))
        if q["gabarito"]!=o: erro(f"{q['id']} {q['origem_texto']} gabarito {q['gabarito']} ≠ oficial {o}")
        if q["origem_texto"] not in classif: erro(f"{q['id']} sem classificação conferida")
        if len(q["alternativas"])!=5 or [a["letra"] for a in q["alternativas"]]!=list("ABCDE"): erro(f"{q['id']} alternativas")
        s=json.dumps([q["statement"],q["alternativas"],q.get("apos_alternativas","")],ensure_ascii=False)
        refs=[int(x) for x in re.findall(r"\{\{img:(\d+)\}\}",s)]
        imgs=q.get("imagens") or []
        if sorted(set(refs))!=list(range(1,len(imgs)+1)): erro(f"{q['id']} imagens {refs} x {len(imgs)}")
        for im in imgs:
            f=im if im.startswith("/") else BC+"/imagens/"+os.path.basename(im)
            if not os.path.exists(f) and not os.path.exists(BC+"/"+im): erro(f"{q['id']} imagem inexistente {im}")
        for k in ("prova_completa","prova_completa_ordem"):
            if not q.get(k): erro(f"{q['id']} sem {k}")
    print(f"{nome}: {len(qs)} questões, ordem 1–{max(ordem)}, gabarito igual ao oficial")
print("TUDO OK" if ok else "COM ERROS")

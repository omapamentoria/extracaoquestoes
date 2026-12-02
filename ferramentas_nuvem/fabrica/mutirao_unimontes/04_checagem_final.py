#!/usr/bin/env python3
# UNIMONTES: checagem final no clone do Banco (ordem, nome da prova, imagens, gabarito, classificacao valida, ids unicos no banco inteiro).
# Uso: 04_checagem_final.py <Banco-de-questoes>
import sys,json,glob,re,os,collections
B=sys.argv[1]; R="/home/user/extracaoquestoes"
tax=open(R+"/unificacao/classif/taxonomia.txt",encoding="utf-8").read()
sub={}; area=mat=ass=None
for l in tax.split("\n"):
    m=re.match(r"# ÁREA (\w+)",l); 
    if m: area=m.group(1)
    m=re.match(r"## MATÉRIA (\w+)",l)
    if m: mat=m.group(1)
    m=re.match(r"### ASSUNTO (A\d+)",l)
    if m: ass=m.group(1)
    m=re.match(r"^(A\d+-\d+)\s",l)
    if m: sub[m.group(1)]=(area,mat,ass)
todos=collections.Counter(); meus=[]
for f in glob.glob(B+"/final/partes/*.json"):
    for q in json.load(open(f)):
        todos[q["id"]]+=1
        if f.endswith("banco_parte_94.json"): meus.append(q)
erros=[]
dup=[i for i,n in todos.items() if n>1]
if dup: erros.append(("ids repetidos no banco",dup[:5]))
provas=collections.defaultdict(list)
for q in meus:
    provas[q["prova_completa"]].append(q)
    s=q.get("subassunto_codigo")
    if s not in sub: erros.append(("subassunto invalido",q["id"],s)); continue
    a,m,at=sub[s]
    if (q.get("area_codigo"),q.get("materia_codigo"),q.get("assunto_codigo"))!=(a,m,at): erros.append(("classificacao incoerente",q["id"],(q.get("area_codigo"),q.get("materia_codigo"),q.get("assunto_codigo")),(a,m,at)))
    if q["gabarito"] not in list("ABCDE")+["anulada"]: erros.append(("gabarito",q["id"],q["gabarito"]))
    if q.get("nota_revisao") not in (None,"") and not isinstance(q["nota_revisao"],(int,float)): erros.append(("nota_revisao texto",q["id"]))
    for im in q.get("imagens",[]):
        p=B+"/"+im if isinstance(im,str) else None
    if not isinstance(q.get("prova_completa_ordem"),int): erros.append(("ordem nao inteira",q["id"],q.get("prova_completa_ordem")))
    if re.search(r"[\ue000-\uf8ff]",json.dumps(q,ensure_ascii=False)): erros.append(("simbolo PUA",q["id"]))
    if re.search(r"\(cid:",json.dumps(q,ensure_ascii=False)): erros.append(("(cid:",q["id"]))
nomes={}
for nome,qs in sorted(provas.items()):
    ordens=sorted((q["prova_completa_ordem"],q.get("idioma")) for q in qs)
    nums=collections.Counter(o for o,i in ordens)
    esp=[o for o,n in nums.items() if n>1]
    faltam=[n for n in range(1,46) if n not in nums]
    rep_ok=all(set(i for o,i in ordens if o==x)=={"espanhol","inglês"} for x in esp)
    print(f"{nome:50s} questões {len(qs)}  ordens 1–{max(nums)}  faltam {faltam}  repetidas(só língua) {esp}  repetição só entre idiomas: {rep_ok}  anuladas {sum(q['gabarito']=='anulada' for q in qs)}")
    if faltam or not rep_ok: erros.append(("ordem",nome,faltam,esp))
# imagens existem
miss=0
for q in meus:
    for im in q.get("imagens",[]):
        arq=im if isinstance(im,str) else (im.get("arquivo") or im.get("url") or "")
        if arq and not os.path.exists(B+"/imagens/"+arq) and not arq.startswith("http"): miss+=1
print("total",len(meus),"questões; imagens ausentes:",miss,"; ids únicos:",not dup)
print("ERROS:",erros[:20] if erros else "nenhum")

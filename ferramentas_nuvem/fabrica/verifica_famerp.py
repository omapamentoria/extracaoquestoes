#!/usr/bin/env python3
# Checagem própria da FAMERP (30/11/2026): cada prova com 80 questões, ordem 1–80 sem repetir, formato do prova_completa,
# imagens existentes, marcadores {{img}}/{{fonte}} batendo com as listas, nada de código solto, classificação preenchida.
# Uso: verifica_famerp.py <Banco-de-questoes>
import json,glob,re,os,sys,collections
B=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes"
Q=[]
for f in glob.glob(B+"/final/partes/*.json"):
    Q+=[q for q in json.load(open(f)) if (q.get("exam") or q.get("vestibular") or "").upper()=="FAMERP" and q.get("prova_completa")]
por=collections.defaultdict(list)
for q in Q: por[q["prova_completa"]].append(q)
erros=[]; fmt=re.compile(r"^FAMERP \d{4} regular - dia \d+$")
for nome,L in sorted(por.items()):
    ordem=sorted(int(q["prova_completa_ordem"]) for q in L)
    if ordem!=list(range(1,81)): erros.append((nome,"ordem 1–80 com falha",[n for n,c in collections.Counter(ordem).items() if c>1],[n for n in range(1,81) if n not in ordem]))
    if not fmt.match(nome): erros.append((nome,"formato do nome"))
    for q in L:
        i=q["id"]; t=json.dumps([q["statement"],q["alternativas"],q.get("apos_alternativas","")],ensure_ascii=False)
        if q.get("prova_completa_cor"): erros.append((i,"cor preenchida"))
        if q.get("idioma"): erros.append((i,"idioma preenchido"))
        if q["gabarito"] not in list("ABCDE")+["anulada"]: erros.append((i,"gabarito",q["gabarito"]))
        if "(cid:" in t or re.search(r"[-]",t): erros.append((i,"símbolo solto"))
        refs=sorted({int(x) for x in re.findall(r"\{\{img:(\d+)\}\}",t)})
        if refs!=list(range(1,len(q["imagens"])+1)): erros.append((i,"imagens x marcadores",refs,len(q["imagens"])))
        for im in q["imagens"]:
            if not os.path.exists(f"{B}/imagens/{im}"): erros.append((i,"imagem faltando",im))
        fr=sorted({int(x) for x in re.findall(r"\{\{fonte:(\d+)\}\}",t)})
        if fr and fr!=list(range(1,len(q.get("fontes") or [])+1)): erros.append((i,"fontes x marcadores",fr,len(q.get("fontes") or [])))
        if not q.get("subassunto_codigo"): erros.append((i,"sem classificação"))
        if [a["letra"] for a in q["alternativas"]]!=list("ABCDE") or any(not a["texto"].strip() for a in q["alternativas"]): erros.append((i,"alternativas"))
print({k:len(v) for k,v in sorted(por.items())}); print("total",len(Q),"questões em",len(por),"provas; erros:",len(erros))
for e in erros[:60]: print(" ",e)

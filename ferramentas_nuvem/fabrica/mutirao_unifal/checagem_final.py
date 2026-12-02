#!/usr/bin/env python3
# Checagem propria do lote UNIFAL (alem do verifica_lote.py): ids unicos no banco inteiro, ordem inteira, nome da prova, imagens, gabarito x leitor, classificacao valida, lixo de extracao.
import json,glob,os,re,sys,collections
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica"); import gab_unifal
B=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes"; R="/home/user/extracaoquestoes"
todas=[q for f in sorted(glob.glob(B+"/final/partes/*.json")) for q in json.load(open(f))]
ids=collections.Counter(q["id"] for q in todas); dup=[i for i,n in ids.items() if n>1]; mine=[q for q in todas if str(q.get("origem_texto") or "").startswith(("P9605-","P9607-"))]
M=json.load(open(R+"/docs/plataforma/mapa_banco_2026-09-30.json")); SUB={s["codigo"] for s in M["subassuntos"] if s["ativo"]}
G={"P9605":gab_unifal.le(None,None,"P9605"),"P9607":gab_unifal.le(R+"/DRIVE NOVO/Públicas/UNIFAL/2027/gabarito da prova objetiva",None,"P9607")}
erros=[]
print("questoes do lote:",len(mine),"| ids duplicados no banco inteiro:",dup[:5],"| faixa de ids:",min(q["id"] for q in mine),max(q["id"] for q in mine))
for pid,nome in (("P9605","UNIFAL 2025 regular - dia 1"),("P9607","UNIFAL 2026 regular - dia 1")):
    qs=[q for q in mine if q["origem_texto"].startswith(pid)]
    ordem=sorted(q["prova_completa_ordem"] for q in qs)
    esperado=sorted(list(range(1,71))+list(range(11,16)))
    if len(qs)!=75 or ordem!=esperado or any(not isinstance(q["prova_completa_ordem"],int) for q in qs): erros.append((pid,"ordem",ordem[:12]))
    if {q["prova_completa"] for q in qs}!={nome}: erros.append((pid,"nome",{q["prova_completa"] for q in qs}))
    if len({q["number"] for q in qs})!=75: erros.append((pid,"number repetido"))
    for q in qs:
        n=int(str(q["number"]).split("-")[0]); idi=q.get("idioma"); o=G[pid].get((n,idi)) or G[pid].get((n,None))
        if q["gabarito"]!=o: erros.append((q["id"],"gabarito",q["gabarito"],o))
        if q.get("nota_revisao") not in (None,"") and not isinstance(q["nota_revisao"],(int,float)): erros.append((q["id"],"nota_revisao texto"))
        if q["subassunto_codigo"] not in SUB: erros.append((q["id"],"subassunto invalido"))
        if (idi and str(q["number"])!=f"{n}-{'ING' if idi=='inglês' else 'ESP'}") or (not idi and n in range(11,16) and False): erros.append((q["id"],"number x idioma"))
        if (n in range(11,16))!=bool(idi): erros.append((q["id"],"idioma fora de 11-15"))
        t=q["statement"]+" ".join(a["texto"] for a in q["alternativas"])
        for ph in re.findall(r"\{\{img:(\d+)\}\}",t):
            if int(ph)>len(q["imagens"]): erros.append((q["id"],"img sem arquivo",ph))
        for im in q["imagens"]:
            p=B+"/imagens/"+os.path.basename(im if isinstance(im,str) else im.get("arquivo",""))
            if not os.path.exists(p): erros.append((q["id"],"arquivo de imagem ausente",im))
        for ph in re.findall(r"\{\{fonte:(\d+)\}\}",t):
            if int(ph)>len(q.get("fontes") or []): erros.append((q["id"],"fonte sem texto",ph))
        if len(q["fontes"] or [])!=len(set(re.findall(r"\{\{fonte:\d+\}\}",t))): erros.append((q["id"],"fonte orfa/faltando",q["fontes"]))
        if re.search(r"UNIFAL_MG|Espaço livre|\(cid:|\x0e|\x0f|\x10|PENDENTE",t): erros.append((q["id"],"lixo"))
print("ERROS:",erros if erros else "nenhum")
print("imagens do lote:",sorted(os.path.basename(i if isinstance(i,str) else i['arquivo']) for q in mine for i in q['imagens'])[:40])

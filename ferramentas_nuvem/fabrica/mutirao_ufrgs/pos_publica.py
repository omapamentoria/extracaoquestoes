# Depois do roda_lote (UFRGS): ajusta prova_completa/idioma das provas por disciplina (pre-2017) e do dia 2 (so ingles). Uso: pos_publica.py <banco_parte_81.json>
import json,sys,re
MAT={"BIO":"Biologia","ESP":"Espanhol","FIS":"Física","GEO":"Geografia","HIS":"História","ING":"Inglês","LIT":"Literatura","MAT":"Matemática","POR":"Português","QUI":"Química"}
f=sys.argv[1]; raw=open(f).read(); compacto=raw.count("\n")<=1; d=json.loads(raw)
for q in d:
    if q.get("exam")!="UFRGS": continue
    m=re.search(r"UFRGS_(\d{4})_([A-Z]{3})\.pdf",q.get("prova",""))
    if m:   # prova de uma disciplina so (2008-2016, 2018-2020)
        ano,sg=m.groups()
        dia={"FIS":1,"LIT":1,"ING":1,"ESP":1,"POR":2,"BIO":3,"QUI":3,"GEO":3,"HIS":4,"MAT":4}[sg]   # cadernos pela numeracao do gabarito oficial (1-75 / 1-25 / 1-75 / 1-50)
        q["prova_completa"]=f"UFRGS {ano} regular - dia {dia}"; q["dia"]=str(dia)
        if sg=="ING": q["idioma"]="inglês"
        if sg=="ESP": q["idioma"]="espanhol"
    elif re.search(r"UFRGS 2023-1 (ING, FIS|PORT, HIST)",q.get("prova","").upper().replace("UFRGS 2023-1","UFRGS 2023-1")) or "2023-1" in q.get("prova",""):   # 2023-1: o catalogo nao traz o dia; ING/FIS/QUI/GEO/BIO = dia 2, PORT/HIST/MAT/RED = dia 1
        dia="2" if "ING, FIS" in q["prova"].upper() else "1"; q["dia"]=dia; q["prova_completa"]=f"UFRGS 2023 regular - dia {dia}"
        if dia=="2" and int(q.get("prova_completa_ordem") or 0)<=15: q["idioma"]="inglês"
    elif "ING, FIS, QUI, GEO" in q.get("prova","").upper() and int(q.get("prova_completa_ordem") or 0)<=15: q["idioma"]="inglês"
open(f,"w").write(json.dumps(d,ensure_ascii=False,separators=(",",":")) if compacto else json.dumps(d,ensure_ascii=False,indent=1))
print("ok")

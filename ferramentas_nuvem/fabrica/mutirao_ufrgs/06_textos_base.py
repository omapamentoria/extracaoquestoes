# Textos-base da UFRGS: limpa cabecalho/numero de pagina, tira a proposta de REDACAO, liga o texto a TODAS as questoes do grupo
# ("Instrução: As questões 12 a 19 ..."). Uso: 06_textos_base.py PID...   (rodar depois do 00_limpa_textos_base.py)
import sys,json,glob,re
FIXO={"P9165":{"QUÍMICA":(31,45)},"P9164":{"NESTA PROVA, SERÃO":(46,60)}}   # tabela periodica / simbolos: valem para a disciplina inteira
for pid in sys.argv[1:]:
    qf=glob.glob(f"/home/user/extracaoquestoes/_banco/questoes/UFRGS/*/{pid}/questoes.json")[0]; tf=qf.replace("questoes.json","textos_base.json")
    qs=json.load(open(qf)); tb=json.load(open(tf)); por={q["numero"]:q for q in qs}; novos=[]
    for t in tb:
        x=t["texto"]
        if "REDAÇÃO" in x[:40]:
            for q in qs: q["textos_base_ids"]=[i for i in (q.get("textos_base_ids") or []) if i!=t["id"]]; q["texto_base_id"]=(q["textos_base_ids"] or [None])[0] if q.get("texto_base_id")==t["id"] else q.get("texto_base_id")
            continue
        x=re.sub(r"UFRGS\s*[–-]\s*CV\s*/?\s*\d{4}\s*[–-]\s*\d[ºo°]\s*DIA\s*","",x)
        x=re.sub(r"^\s*\d{1,3}\s*(?:\n+|\s+)(?=\*\*|\S)","",x,count=1) if re.match(r"^\s*\d{1,3}\s*(\n|\s)\s*\*\*",x) else x
        x=re.sub(r"\n+\s*\d{1,3}\s*$","",x).strip()
        x=x.replace("Informaçõesparaaresoluçãodequestões","Informações para a resolução de questões").replace("**QUÍMICA**\n\n","",1) if "Informaçõesparaaresolu" in x else x
        x=re.sub(r"^QUÍMICA\s*\n+","",x) if x.startswith("QUÍMICA") else x
        t["texto"]=x
        m=re.search(r"quest(?:ões|ão)\s*(?:de\s*)?\**(\d{1,2})\**\s*(?:a|e)\s*\**(\d{1,2})",x)
        faixa=(int(m.group(1)),int(m.group(2))) if m else None
        for k,v in FIXO.get(pid,{}).items():
            if k in x[:60]: faixa=v
        if faixa:
            ids=[por[n]["id"] for n in range(faixa[0],faixa[1]+1) if n in por]; t["faixa_questoes"]=list(faixa); t["questoes"]=ids
            for n in range(faixa[0],faixa[1]+1):
                if n in por:
                    q=por[n]; q["textos_base_ids"]=list(dict.fromkeys((q.get("textos_base_ids") or [])+[t["id"]])); q["texto_base_id"]=q.get("texto_base_id") or t["id"]
        novos.append(t)
    json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1); json.dump(novos,open(tf,"w"),ensure_ascii=False,indent=1); print(pid,len(tb),"->",len(novos))

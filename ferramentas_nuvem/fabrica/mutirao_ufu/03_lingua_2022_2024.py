# P9433 (2022) e P9449 (2024): o extrator engoliu o bloco de INGLÊS (Q41-48) dentro da Q48 de espanhol. Refaz o inglês pelo texto do PDF
# (formatação em negrito/itálico reaplicada a partir do texto markdown do extrator) e limpa a Q48 de espanhol.
import sys,re,json,os; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufu']
from catalogo import CAT; import lingua; from ufuh import *
CFG={"P9433":{"ano":2022,"imgs":{}},"P9449":{"ano":2024,"imgs":{41:(1,"depois1"),43:(2,"depois1"),46:(3,"inicio")}}}
def formata(txt,md):
    """reaplica **negrito** e *itálico* do markdown (md) sobre o texto simples (txt) quando o trecho aparece uma única vez"""
    spans=set(re.findall(r"\*\*([^*\n]{3,80})\*\*",md))|set(re.findall(r"(?<![*\w])\*([^*\n]{3,80})\*(?![*\w])",md))
    for sp in sorted(spans,key=len,reverse=True):
        if txt.count(sp)==1 and "{{" not in sp:
            ital=("**"+sp+"**") if ("**"+sp+"**") in md else ("*"+sp+"*")
            txt=txt.replace(sp,ital)
    return txt
for pid,cfg in CFG.items():
    c=CAT[pid]; pa=f"{R}/_banco/questoes/UFU/{cfg['ano']}/{pid}"; qs=json.load(open(pa+"/questoes.json"))
    q48=[x for x in qs if x["numero"]==48 and x.get("idioma") in (None,"espanhol")][0]
    md=q48["apos_alternativas"]+"\n"+q48["alternativas"][-1]["texto"]
    t=lingua.texto(R+"/"+c["caminho"]); ing=[k for k,l in enumerate(t) if l.strip()=="INGLÊS"][0]
    ini=next(k for k,l in enumerate(t) if k>ing and lingua.MARC.match(l)); b=lingua.bloco(t,ini); assert sorted(b)==list(range(41,49)),sorted(b)
    novas={}
    for n,q in b.items():
        en=q["enunciado"]; fontes=list(q["fontes"]); im=[]
        if n in cfg["imgs"]:
            k,pos=cfg["imgs"][n]; arq=[i for i in q48["imagens"] if i["id"]==k][0]
            ps=en.split("\n\n")
            if pos=="depois1": ps.insert(1,"{{img:1}}")
            else:
                # Q46 (2024): foto no alto; a legenda (1º parágrafo) vira fonte 1 e a de "Disponível" vira fonte 2
                ps=["{{img:1}}"]+ps; 
            en="\n\n".join(ps); im=[{"id":1,"arquivo":arq["arquivo"],"pagina":arq["pagina"],"bbox":arq["bbox"]}]
            if pos=="inicio":
                leg=ps[1]; fontes=[leg]+fontes; en=en.replace(leg,"{{fonte:1}}",1)
                for j in range(len(fontes)-1,0,-1): en=en.replace("{{fonte:%d}}"%j,"{{fonte:%d}}"%(j+1)) if False else en
                en=en.replace("{{fonte:1}}\n\n","{{fonte:1}}\n\n",1)
                # renumera a fonte "Disponível" (era 1) para 2
                en=re.sub(r"\{\{fonte:1\}\}(?=\n\nSobre|\n\nTome|\n\nConsid)","{{fonte:2}}",en) if "{{fonte:2}}" not in en else en
        novas[str(n)]={"modelo":47,"idioma":"inglês","enunciado":formata(en,md),"alternativas":q["alternativas"],"fontes":[formata(f,md) for f in fontes],"apos_alternativas":"","imagens":im,"nota":"bloco de inglês refeito pelo texto do PDF (o extrator o engoliu dentro da Q48 de espanhol)"}
    os.makedirs(R+"/_banco/transcricoes",exist_ok=True); tp=f"{R}/_banco/transcricoes/{pid}.json"
    J=json.load(open(tp)) if os.path.exists(tp) else {}; J["_novas"]=novas; json.dump(J,open(tp,"w"),ensure_ascii=False,indent=1)
    # Q48 de espanhol: tira o que não é dela
    o=f"{pid}-Q048-ESP"; kw={"motivo":"bloco de inglês (Q41–48) estava colado no fim da Q48 de espanhol; removido (refeito à parte); fontes/imagens que eram do inglês saíram daqui","apos_alternativas":"","fontes":[q48["fontes"][0]]}
    kw["statement_sub"]=[[r"(?s)\n\n\{\{fonte:2\}\}.*\{\{fonte:9\}\}",""]]
    kw["alt_sub"]={"D":[r"(?s)\s*\*\*LÍNGUA ESTRANGEIRA.*\Z",""]} if len(q48["alternativas"][-1]["texto"])>200 else {}
    if cfg["ano"]==2024: kw["remove_imagens"]=[1,2,3]; kw["statement_sub"]=[[r"(?s)\n\n\{\{fonte:2\}\}.*\{\{fonte:9\}\}",""]]
    if not kw["alt_sub"]: del kw["alt_sub"]
    add(o,**kw); print(pid,'ok',{n:(len(v['enunciado']),len(v['fontes'])) for n,v in novas.items()})

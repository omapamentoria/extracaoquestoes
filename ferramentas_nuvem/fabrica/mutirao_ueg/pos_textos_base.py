#!/usr/bin/env python3
# UEG: texto-base no lugar certo (rodar DEPOIS do roda_lote.py, sobre banco_parte_97.json; idempotente).
#  - tira o rótulo "**Questão N**" que o extrator deixou no meio do enunciado;
#  - questões de espanhol/inglês que dividem texto com a questão anterior (o extrator só pôs o texto na 1ª): copia o texto-base;
#  - texto-base ligado à questão errada (P8099 Q12/13, P8102 Q13/Q15) e textos que o extrator perdeu (lidos do PDF).
import json,re,subprocess,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
F=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes/final/partes/banco_parte_97.json"
D=json.load(open(F)); by={q["origem_texto"]:q for q in D}
def corpo_sem_enunciado(q):
    """texto-base de uma questão = tudo menos o último parágrafo (o enunciado próprio); rótulo '**Questão N**' marca o fim"""
    s=q["statement"]; m=re.search(r"\n\n\*\*Quest[ãa]o\s*\d+\*\*\s*\n+",s,re.I)
    return s[:m.start()] if m else s.rsplit("\n\n",1)[0]
def estem(q):
    s=q["statement"]; m=re.search(r"\n\n\*\*Quest[ãa]o\s*\d+\*\*\s*\n+",s,re.I)
    return s[m.end():] if m else s.rsplit("\n\n",1)[1]
def shift(t,kind,n): return re.sub(r"\{\{%s:(\d+)\}\}"%kind,lambda m:"{{%s:%d}}"%(kind,int(m.group(1))+n),t)
# 1) rótulos "**Questão N**" no meio do enunciado
for q in D:
    q["statement"]=re.sub(r"\n\n\*\*Quest[ãa]o\s*\d+\*\*\s*\n+","\n\n",q["statement"],flags=re.I)
# estem de P8099-Q003-ESP etc. dependem do último parágrafo; (rótulos já saíram: por isso 'copia' usa o último parágrafo)
def copia2(src,tgts):
    # após remover o rótulo o enunciado próprio é o último parágrafo
    s=by[src]; base=s["statement"].rsplit("\n\n",1)[0]
    for t in tgts:
        q=by[t]
        if base[:80] in q["statement"]: continue
        nf,ni=len(s["fontes"]),len(s["imagens"])
        q["statement"]=base+"\n\n"+shift(shift(q["statement"],"fonte",nf),"img",ni)
        q["fontes"]=list(s["fontes"])+list(q.get("fontes",[])); q["imagens"]=list(s["imagens"])+list(q.get("imagens",[]))
# 2) espanhol: Q2 (e 3, 4) recebem o texto da Q1; P8099 Q4 recebe a tira da Q3
copia2("P8090-Q001",["P8090-Q002-ESP"]); copia2("P8092-Q001",["P8092-Q002-ESP"])
copia2("P8095-Q001",["P8095-Q002-ESP","P8095-Q003-ESP","P8095-Q004-ESP"])
copia2("P8097-Q001",["P8097-Q002-ESP"]); copia2("P8099-Q001",["P8099-Q002-ESP"]); copia2("P8099-Q003-ESP",["P8099-Q004-ESP"])
copia2("P8100-Q001",["P8100-Q002-ESP"]); copia2("P8100-Q003-ESP",["P8100-Q004-ESP"]); copia2("P8102-Q001",["P8102-Q002-ESP"])
# inglês de P8099: Q3 usa o texto da Q1
copia2("P8099-Q001-ING",["P8099-Q003-ING"])
# 3) textos perdidos pelo extrator (cache da extração e texto do PDF)
def cache(pid): return {x["id"]:x for x in json.load(open(f"{R}/_banco/questoes/UEG/{CAT[pid]['ano']}/{pid}/questoes.json"))}
def poe(origem,base,fontes):
    q=by[origem]
    if base[:60] in q["statement"]: return
    nf=len(fontes); q["statement"]=base+"\n\n"+shift(q["statement"],"fonte",nf); q["fontes"]=list(fontes)+list(q.get("fontes",[]))
# P8097 inglês 1-2: lista "9 Social Media Trends" (estava depois das alternativas da Q4-ESP)
a=cache("P8097")["P8097-Q004-ESP"]["apos_alternativas"]; m=re.match(r"(Read the following list.*?questions \*\*1\*\* and \*\*2\*\*\.)\s*(.*)\Z",a,re.S)
lista=m.group(1)+"\n\n"+m.group(2).strip()+"\n\n{{fonte:1}}"
fl=["Disponível em: www.blog.hootsuite.com/social-media-trends/ 09 jun. 22. Acesso em: 17 out. 2022."]
for o in ("P8097-Q001-ING","P8097-Q002-ING"):
    q=by[o]; q["statement"]=re.sub(r"^\{\{fonte:1\}\}\n\n","",q["statement"]); q["fontes"]=[]
    poe(o,lista,fl)
# P8097 inglês 3: TED Talk (texto do PDF, p. 6)
pdf=R+"/"+CAT["P8097"]["caminho"]
t=subprocess.run(["pdftotext","-f","6","-l","6","-layout",pdf,"-"],capture_output=True,text=True).stdout
i=t.index("The Danger of a Single Story"); j=t.index("Disponível em:",i)
corpo=t[i:j]; paras=[re.sub(r"\s*\n\s*"," ",p).strip() for p in re.split(r"\n\s*\n",corpo.strip()) if p.strip()]
tl=corpo.strip().split("\n",1); titulo=tl[0].strip(); paras=[re.sub(r"\s*\n\s*"," ",p).strip() for p in re.split(r"\n\s*\n",tl[1].strip()) if p.strip()]; txt="\n\n".join(paras)
fim=t.index("(adapted).",j); fonte3=re.sub(r"\s+"," ",t[j:fim+len("(adapted)."):]).strip()
poe("P8097-Q003-ING","Read the following text, which is part of a transcription of a TED-Talk video, and answer question **3**.\n\n**"+titulo+"**\n\n"+txt+"\n\n{{fonte:1}}",[fonte3])
# P8102 espanhol 3-5: "El Mito de La Caverna"
q2=cache("P8102")["P8102-Q002-ESP"]; a=q2["apos_alternativas"].strip()
for o in ("P8102-Q003-ESP","P8102-Q004-ESP","P8102-Q005-ESP"): poe(o,a+"\n\n{{fonte:1}}",q2["fontes"])
# 4) texto-base ligado à questão errada
t5=[x for x in json.load(open(f"{R}/_banco/questoes/UEG/2024/P8099/textos_nao_ligados.json")) if x["id"]=="P8099-T5"][0]["texto"].strip()
for o in ("P8099-Q012","P8099-Q013"):
    q=by[o]
    if "Evaristo" in q["statement"][:3000] and "A história do átomo" not in q["statement"][:3000]: continue
    own=q["statement"].rsplit("\n\n",1)[1]; q["statement"]=t5+"\n\n"+own; q["fontes"]=[]; q["imagens"]=[]; q["tem_imagem"]="nao"
# P8102 Q13: texto 6-13 + charge da Q12 antes do enunciado
q12,q13=by["P8102-Q012"],by["P8102-Q013"]
if "{{img" not in q13["statement"]:
    charge=q12["statement"].rsplit("\n\n",1)[0]; charge=re.sub(r"^Observe a charge a seguir para responder às questões \*\*12\*\* e \*\*13\*\*\.\n\n","",charge)
    corpo,own=q13["statement"].rsplit("\n\n",1); nf,ni=len(q13["fontes"]),len(q13["imagens"])
    q13["statement"]=corpo+"\n\n"+shift(shift(charge,"fonte",nf),"img",ni)+"\n\n"+own
    q13["fontes"]=list(q13["fontes"])+list(q12["fontes"]); q13["imagens"]=list(q13["imagens"])+list(q12["imagens"]); q13["tem_imagem"]="sim"
# P8102 Q15: base certa = a do grupo 14-18 (a da Q14)
q14,q15=by["P8102-Q014"],by["P8102-Q015"]
if "Leia os textos e observe as imagens" not in q15["statement"][:100]:
    own=q15["statement"].rsplit("\n\n",1)[1]; q15["statement"]=q14["statement"].rsplit("\n\n",1)[0]+"\n\n"+own
    q15["fontes"]=list(q14["fontes"]); q15["imagens"]=list(q14["imagens"]); q15["tem_imagem"]="sim" if q15["imagens"] else "nao"
for q in D: q["tem_imagem"]="sim" if q.get("imagens") else "nao"
json.dump(D,open(F,"w"),ensure_ascii=False,indent=1)
print("ok")

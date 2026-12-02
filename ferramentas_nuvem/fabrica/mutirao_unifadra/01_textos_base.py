#!/usr/bin/env python3
# UNIFADRA (parte 119): arruma textos-base e restos da Redacao ANTES do roda_lote.py (sem --reextrai). Idempotente.
#  - 2025 (P7420): o texto "Latim em po" (Q4-7) ficou depois das alternativas da Q3 e o poema de Bilac (Q8-10) depois da Q7;
#    a frase "Leia ... para responder as questoes" entrou na alternativa E da Q3; as fontes das duas ficaram coladas na fonte 2.
#  - Q40 das 3 provas: a proposta de Redacao (fora do banco, por regra) ficou colada na alternativa E, nas fontes e depois das alternativas.
#  - hifens de fim de linha (conferidos no recorte): sucediam, homogeneizando, saturaram, espetada, entrevistara, embrulhados, tropicalistas.
import json,re
R="/home/user/extracaoquestoes/_banco/questoes/Unifadra/"
L=lambda p:json.load(open(p)); S=lambda p,d:json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
def novo(pid,n,texto,fontes,pag,a,b):
    return {"id":f"{pid}-T{n}","texto":texto,"fontes":fontes,"imagens":[],"alertas":[],"paginas":pag,"faixa_questoes":[a,b],
            "questoes":[f"{pid}-Q{k:03d}" for k in range(a,b+1)],"recortes":[]}
def liga(qs,tid,a,b):
    for q in qs:
        if a<=q["numero"]<=b: q["texto_base_id"]=tid; q["textos_base_ids"]=[tid]
def tira_redacao(q,fontes_fisica):
    """Q40: tira a Redacao (alternativa E, apos_alternativas e fontes da proposta)"""
    e=q["alternativas"][-1]; e["texto"]=re.sub(r"\s*\*\*Red[Aa][çc][ãa]?[Oo]\*\*\s*$","",e["texto"],flags=re.I).rstrip()
    q["apos_alternativas"]=""
    n=len(fontes_fisica)
    for k in range(n+1,len(q["fontes"])+1): q["enunciado"]=q["enunciado"].replace("\n\n{{fonte:%d}}"%k,"")
    q["fontes"]=q["fontes"][:n]
def sub1(t,a,b):
    return t.replace(a,b)
# ---------------------------------------------------------------- P7420 (2025)
d=R+"2025/P7420/"; qs=L(d+"questoes.json"); tb=L(d+"textos_base.json")
if not any(t["id"]=="P7420-T3" for t in tb):
    q3,q7,q40=qs[2],qs[6],qs[39]
    ap=q3["apos_alternativas"].strip(); assert ap.startswith("Em certas regiões") and "homogenei-zando" in ap and "suce-diam" in ap
    ap=ap.replace("suce-diam","sucediam").replace("homogenei-zando","homogeneizando")
    assert "<sup>1</sup>" in ap or "ladinização" in ap
    t3=("Leia um trecho do livro *Latim em pó: um passeio pela formação do nosso português*, do pesquisador brasileiro Caetano W. Galindo, para responder às questões de **04** a **07**.\n\n"
        +ap+"\n\n{{fonte:1}}\n\n<sup>1</sup> ladinização: processo de tornar os escravizados mais integrados à sociedade colonial e suas práticas.")
    T3=novo("P7420",3,t3,["(*Latim em pó: um passeio pela formação do nosso português*, 2022.)"],[3],4,7)
    ae=q3["alternativas"][4]; assert ae["texto"].startswith("Cubismo. Leia um trecho"); ae["texto"]="Cubismo."
    q3["apos_alternativas"]=""; q3["fontes"]=q3["fontes"][:1]; q3["enunciado"]=q3["enunciado"].replace("\n\n{{fonte:2}}","")
    ap7=q7["apos_alternativas"].strip(); assert ap7.startswith("Leia o poema")
    q7["apos_alternativas"]=""; q7["fontes"]=q7["fontes"][:1]; q7["enunciado"]=q7["enunciado"].replace("\n\n{{fonte:2}}","")
    poema=ap7+"\n\n{{fonte:1}}\n\n<sup>1</sup> danação sulfúrea: condenação infernal.\n<sup>2</sup> cilício: instrumento de penitência.\n<sup>3</sup> ascética: que evita os prazeres.\n<sup>4</sup> ridente: que ri.\n<sup>5</sup> em esto: em êxtase.\n<sup>6</sup> dissipado: desperdiçado."
    T4=novo("P7420",4,poema,["(Olavo Bilac. *Tarde*, 2021.)"],[4],8,10)
    tb+= [T3,T4]; tb.sort(key=lambda t:t["faixa_questoes"][0])
    liga(qs,"P7420-T3",4,7); liga(qs,"P7420-T4",8,10)
    tira_redacao(q40,q40["fontes"][:1])
    q3["alertas"]=[]; q7["alertas"]=[]
    S(d+"questoes.json",qs); S(d+"textos_base.json",tb)
# ---------------------------------------------------------------- P7424 (2026)
d=R+"2026/P7424/"; qs=L(d+"questoes.json")
q40=qs[39]
if q40["apos_alternativas"].strip():
    tira_redacao(q40,[])
    q28=qs[27]; assert "satu-raram" in q28["enunciado"]; q28["enunciado"]=q28["enunciado"].replace("satu-raram","saturaram")
    S(d+"questoes.json",qs)
# ---------------------------------------------------------------- P7427 (2027)
d=R+"2027/P7427/"; qs=L(d+"questoes.json"); tb=L(d+"textos_base.json")
q40=qs[39]
if q40["apos_alternativas"].strip():
    tira_redacao(q40,[])
    def troca(a,b,onde):
        for q in qs:
            for x in q["alternativas"]: x["texto"]=x["texto"].replace(a,b)
            q["enunciado"]=q["enunciado"].replace(a,b)
        for t in tb: t["texto"]=t["texto"].replace(a,b)
    for a,b in (("espe-tada","espetada"),("entrevis-tara","entrevistara"),("embru-lhados","embrulhados"),("tropi-calistas","tropicalistas")): troca(a,b,0)
    S(d+"questoes.json",qs); S(d+"textos_base.json",tb)
print("ok")

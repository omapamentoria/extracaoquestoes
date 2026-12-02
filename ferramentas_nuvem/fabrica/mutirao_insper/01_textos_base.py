#!/usr/bin/env python3
# Insper (parte 114): arruma os textos-base ANTES do roda_lote.py (sem --reextrai). Idempotente (so age se ainda nao foi feito).
#  - 2026.2 (P6505): o extrator perdeu o texto "Mapa" (Q1-3) e deixou o artigo (Q4-8), a tirinha (Q9-10) e o poema (Q11-15)
#    colados depois das alternativas da questao anterior; a frase "Leia ... para responder as questoes" entrou na alternativa E.
#  - 2026.1 (P6508): o artigo de Marcelo Viana (Q11-15) ficou depois da Q10 (e a fonte dele dentro da Q10).
#  - 2026 reaplicacao (P6511): "texto politico." (T5) era so o fim de um enunciado, nao um texto-base.
#  - 2027.1 (P6514): a proposta de redacao ficou colada depois da Q60 (redacao fica fora do banco).
import json,re
R="/home/user/extracaoquestoes/_banco/questoes/Insper/"
L=lambda p:json.load(open(p)); S=lambda p,d:json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
def novo(pid,n,texto,fontes,imagens,pag,a,b):
    return {"id":f"{pid}-T{n}","texto":texto,"fontes":fontes,"imagens":imagens,"alertas":[],"paginas":pag,"faixa_questoes":[a,b],
            "questoes":[f"{pid}-Q{k:03d}" for k in range(a,b+1)],"recortes":[]}
def liga(qs,pid,tid,a,b):
    for q in qs:
        if a<=q["numero"]<=b: q["texto_base_id"]=tid; q["textos_base_ids"]=[tid]
# ---------------------------------------------------------------- P6505
d=R+"2026/P6505/"; qs=L(d+"questoes.json"); tb=L(d+"textos_base.json")
if not tb:
    q3,q8,q10=qs[2],qs[7],qs[9]
    t1=("Leia o texto “Mapa”, do escritor português Manuel Jorge Marmelo, para responder às questões de **01** a **03**.\n\n"
        "A minha geografia infantil não teria chegado a ser uma geografia sequer — se não fossem as viagens para fora do Porto. "
        "Na cidade, não havia nada disso, nada de montes e vales, quase nada de rios, nenhuma planície. O Porto que eu então conhecia, "
        "aquele em que me movia à vontade, era casas e ruas. As ruas no meio e as casas à volta. Não era, portanto, uma geografia. "
        "Era um pequeno mapa, mais pequeno que o mapa da minha cidade, que nem é grande. Nas viagens, porém, o mundo ganhava enfim os seus espaços. "
        "O comboio<sup>1</sup> e o automóvel seguiam entre montes, acompanhavam os contornos do mundo, avançavam pelas margens de rios, "
        "atravessavam pontes. Eram ainda ruas e estradas, mas o horizonte mudava constantemente. Depois, quando comecei a viajar até mais longe, "
        "o mundo voltou a perder a sua geografia, voltou a ser um mapa. Um mapa quase do tamanho do mundo. Que nem é uma coisa grande.\n\n"
        "{{fonte:1}}\n\n<sup>1</sup> comboio: trem.")
    T1=novo("P6505",1,t1,["(Ana Paula Tavares *et al*. *Verbetes para um dicionário afetivo*, 2021. Adaptado.)"],[],[3],1,3)
    ap=q3["apos_alternativas"].strip(); assert ap.endswith("“Por que a ciência") and ap.startswith("Em janeiro")
    ap=ap[:-len("(Eduardo Facchini e Mariana Domingues Facchini. “Por que a ciência")].rstrip()
    ap="<sup>1</sup> "+ap; assert "\n\n5 A gestão" in ap; ap=ap.replace("\n\n5 A gestão","\n\n<sup>5</sup> A gestão")
    T2=novo("P6505",2,"Leia o artigo para responder às questões de **04** a **08**.\n\n"+ap+"\n\n{{fonte:1}}",
            ["(Eduardo Facchini e Mariana Domingues Facchini. “Por que a ciência "+q3["fontes"][0]],[],[3,4],4,8)
    q3["apos_alternativas"]=""; q3["fontes"]=[]; q3["enunciado"]=q3["enunciado"].replace("\n\n{{fonte:1}}","")
    ae=q3["alternativas"][4]; assert ae["texto"].endswith(" Leia o artigo para responder às questões de **04** a **08**."); ae["texto"]=ae["texto"].replace(" Leia o artigo para responder às questões de **04** a **08**.","")
    ap8=q8["apos_alternativas"].strip(); assert ap8.endswith("{{img:1}}") and len(q8["imagens"])==1
    T3=novo("P6505",3,ap8,[],q8["imagens"],[4],9,10); q8["imagens"]=[]; q8["apos_alternativas"]=""
    poema="""Leia o poema “Poética”, de Manuel Bandeira, publicado em 1930 no livro *Libertinagem*, para responder às questões de **11** a **15**.

Estou farto do lirismo comedido  
Do lirismo bem-comportado  
Do lirismo funcionário público com livro de ponto  
[expediente protocolo e manifestações de apreço  
[ao sr. diretor

Estou farto do lirismo que para e vai averiguar no  
[dicionário o cunho vernáculo de um vocábulo

Abaixo os puristas

Todas as palavras sobretudo os barbarismos universais  
Todas as construções sobretudo as sintaxes de exceção  
Todos os ritmos sobretudo os inumeráveis

Estou farto do lirismo namorador  
Político  
Raquítico  
Sifilítico  
De todo lirismo que capitula ao que quer que seja fora de  
[si mesmo.

De resto não é lirismo  
Será contabilidade tabela de co-senos secretário do  
[amante exemplar com cem modelos de cartas e as  
[diferentes maneiras de agradar às mulheres, etc.

Quero antes o lirismo dos loucos  
O lirismo dos bêbados  
O lirismo difícil e pungente dos bêbados  
O lirismo dos clowns de Shakespeare

— Não quero mais saber do lirismo que não é libertação.

{{fonte:1}}"""
    assert "Quero antes o lirismo dos loucos" in q10["apos_alternativas"]
    T4=novo("P6505",4,poema,q10["fontes"],[],[5],11,15)
    q10["apos_alternativas"]=""; q10["fontes"]=[]; q10["enunciado"]=q10["enunciado"].replace("{{fonte:1}}\n\n","")
    tb=[T1,T2,T3,T4]
    for t in tb: liga(qs,"P6505",t["id"],t["faixa_questoes"][0],t["faixa_questoes"][1])
    S(d+"questoes.json",qs); S(d+"textos_base.json",tb); S(d+"textos_nao_ligados.json",[])
# ---------------------------------------------------------------- P6508
d=R+"2026/P6508/"; qs=L(d+"questoes.json"); tb=L(d+"textos_base.json")
if len(tb)==1:
    q10=qs[9]; ap=q10["apos_alternativas"].strip(); assert ap.startswith("Na noite de 29") and len(q10["fontes"])==2
    ae=q10["alternativas"][4]; intro=" Leia o trecho inicial do artigo “Vidas e nações moldadas pela matemática”, do matemático brasileiro Marcelo Viana, para responder às questões de **11** a **15**."
    assert ae["texto"].endswith(intro); ae["texto"]=ae["texto"][:-len(intro)]
    T2=novo("P6508",2,intro.strip()+"\n\n"+ap+"\n\n{{fonte:1}}",[q10["fontes"][1]],[],[5],11,15)
    q10["fontes"]=q10["fontes"][:1]; q10["enunciado"]=q10["enunciado"].replace("\n\n{{fonte:2}}",""); q10["apos_alternativas"]=""
    T2["texto"]=T2["texto"].replace("(1811- 1832)","(1811-1832)")
    tb.append(T2); liga(qs,"P6508","P6508-T2",11,15)
    S(d+"questoes.json",qs); S(d+"textos_base.json",tb)
# ---------------------------------------------------------------- P6511
d=R+"2026/P6511/"; qs=L(d+"questoes.json"); tb=L(d+"textos_base.json")
if any(t["id"]=="P6511-T5" for t in tb):
    tb=[t for t in tb if t["id"]!="P6511-T5"]
    for q in qs:
        if q["numero"]==44: q["texto_base_id"]=None; q["textos_base_ids"]=[]
    S(d+"questoes.json",qs); S(d+"textos_base.json",tb)
# ---------------------------------------------------------------- P6514
d=R+"2027/P6514/"; qs=L(d+"questoes.json")
if qs[59]["apos_alternativas"]:
    assert "Os rascunhos não serão considerados" in qs[59]["apos_alternativas"]; qs[59]["apos_alternativas"]=""; S(d+"questoes.json",qs)
print("ok")

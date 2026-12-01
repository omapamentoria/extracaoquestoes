# UNEMAT 2013-2016: o extrator deixa o texto-base da(s) questão(ões) seguinte(s) no fim da questão anterior (apos_alternativas), com a fonte
# (marcador {{fonte:N}}) e às vezes a imagem presas à questão errada, e põe títulos de área ("**LINGUAGENS, ... TECNOLOGIAS**") na última alternativa.
# Aqui as peças são recolocadas SEM mudar nenhuma palavra (só mudam de questão). Idempotente por marcador "_bases_movidas". Rodar ANTES do roda_lote.
import json,re,glob,sys
R="/home/user/extracaoquestoes"
TIT=re.compile(r"\s*\*{0,2}(?:CIÊNCIAS DA NATUREZA|CIÊNCIAS HUMANAS|MATEMÁTICA|LINGUAGENS,? CÓDIGOS|Ciências da Natureza|Ciências Humanas|Matemática|Linguagens,? Códigos)[^*\n]*TECNOLOGIAS\*{0,2}\s*$",re.I)
COM=re.compile(r"\s*\*\*(?:Com base no texto|As questões de número)[^*]*\*\*\s*$")
def carrega(pid):
    f=glob.glob(f"{R}/_banco/questoes/UNEMAT/*/{pid}/questoes.json")[0]; return f,json.load(open(f))
def por_id(qs,i): return [q for q in qs if q["id"]==i][0]
def shift(t,pref,n):   # soma n aos marcadores {{pref:k}}
    return re.sub(r"\{\{%s:(\d+)\}\}"%pref,lambda m:"{{%s:%d}}"%(pref,int(m.group(1))+n),t or "")
def tira_marcador(q,pref,k):   # remove {{pref:k}} do texto da questão e renumera os seguintes
    f=lambda t:re.sub(r"\{\{%s:(\d+)\}\}"%pref,lambda m:"" if int(m.group(1))==k else "{{%s:%d}}"%(pref,int(m.group(1))-(1 if int(m.group(1))>k else 0)),t or "")
    q["enunciado"]=re.sub(r"\n{3,}","\n\n",f(q["enunciado"])).strip(); q["apos_alternativas"]=f(q["apos_alternativas"])
    for a in q["alternativas"]: a["texto"]=f(a["texto"])
def limpa_alts(qs):
    for q in qs:
        for a in q["alternativas"]:
            for rx in (TIT,COM): a["texto"]=rx.sub("",a["texto"])
def move(qs,src,dests,fonte=None,img=None,cabecalho=None,base=None,fonte_texto=None):
    """leva o texto-base (apos_alternativas de `src`, ou `base`) para o começo das questões `dests`; `fonte`: índice (0-based) da fonte de `src` que é do texto-base;
    `img`: índice da imagem de `src` que é do texto-base"""
    s=por_id(qs,src); b=(base if base is not None else s["apos_alternativas"]).strip()
    if cabecalho: b=cabecalho+"\n\n"+b
    F=fonte_texto; I=None
    if fonte is not None:
        F=s["fontes"].pop(fonte); tira_marcador(s,"fonte",fonte+1)
    if img is not None:
        I=s["imagens"].pop(img); tira_marcador(s,"img",img+1)
        b=re.sub(r"\{\{img:%d\}\}"%(img+1),"{{img:1}}",b) if "{{img:" in b else b
    if base is None: s["apos_alternativas"]=""
    for d in dests:
        q=por_id(qs,d); nb=b
        nF=1 if F else 0; nI=1 if I else 0
        for pref,n in (("fonte",nF),("img",nI)):
            q["enunciado"]=shift(q["enunciado"],pref,n); q["apos_alternativas"]=shift(q["apos_alternativas"],pref,n)
            for a in q["alternativas"]: a["texto"]=shift(a["texto"],pref,n)
        if F: nb=nb+"\n\n{{fonte:1}}"; q["fontes"]=[F]+q["fontes"]
        if I: q["imagens"]=[dict(I,id=1)]+[dict(i,id=i["id"]+1) for i in q["imagens"]]
        q["enunciado"]=nb+"\n\n"+q["enunciado"]
def aplica(pid,fn):
    f,qs=carrega(pid)
    if any(q.get("_bases_movidas") for q in qs): return f"{pid} já feito"
    limpa_alts(qs); fn(qs)
    for q in qs: q["_bases_movidas"]=True
    json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1); return f"{pid} ok"
def p9561(qs):
    move(qs,"P9561-Q042",["P9561-Q043-ING","P9561-Q044-ING"],fonte=0)
    move(qs,"P9561-Q044-ING",["P9561-Q043-ESP","P9561-Q044-ESP"],fonte=1,img=0)
    move(qs,"P9561-Q032",["P9561-Q033","P9561-Q034"],fonte=0)
    s=por_id(qs,"P9561-Q040"); cab="**Com base no texto abaixo, responda as questões 41 e 42.**"
    tira_marcador(s,"fonte",2)   # a fonte do diálogo (Suassuna) tinha ficado ao lado da fonte da Gioconda
    F=s["fontes"].pop(1)
    for d in ("P9561-Q041","P9561-Q042"):
        q=por_id(qs,d); q["enunciado"]=shift(q["enunciado"],"fonte",1); q["fontes"]=[F]+q["fontes"]
        for a in q["alternativas"]: a["texto"]=shift(a["texto"],"fonte",1)
        q["enunciado"]=cab+"\n\n"+s["apos_alternativas"].strip()+"\n\n{{fonte:1}}\n\n"+q["enunciado"]
    s["apos_alternativas"]=""
def p9559(qs):
    move(qs,"P9559-Q028",["P9559-Q029-ING","P9559-Q030-ING"],fonte=1)
    move(qs,"P9559-Q030-ING",["P9559-Q029-ESP"],fonte=1,img=0)
    move(qs,"P9559-Q022",["P9559-Q023","P9559-Q024"],fonte_texto="Fonte: Época, 21/10/2013, p.77 (fragmento).")   # a fonte do "Baú de canções" não foi lida pelo extrator; copiada do PDF
    # texto 2 (tirinhas) da Q30 espanhol: estava no fim do enunciado e na alternativa E da Q29 espanhol
    q29=por_id(qs,"P9559-Q029-ESP"); q30=por_id(qs,"P9559-Q030-ESP")
    cab="\n\n**Com base no texto 2, responda a questão 30:**\n\n{{fonte:2}}\n\n**Texto 2:**"
    assert q29["enunciado"].endswith(cab.replace("{{fonte:2}}","{{fonte:2}}")),repr(q29["enunciado"][-120:])
    q29["enunciado"]=q29["enunciado"][:-len(cab)]
    e_=q29["alternativas"][-1]; assert e_["texto"].endswith("\n\n{{img:2}}"),repr(e_["texto"][-30:]); e_["texto"]=e_["texto"][:-len("\n\n{{img:2}}")]
    F2=q29["fontes"].pop(1); I2=q29["imagens"].pop(1)
    q30["enunciado"]="**Com base no texto 2, responda a questão 30:**\n\n**Texto 2:**\n\n{{img:1}}\n\n{{fonte:1}}\n\n"+q30["enunciado"]; q30["fontes"]=[F2]; q30["imagens"]=[dict(I2,id=1)]
    for q in (q30,):
        for a in q["alternativas"]: a["texto"]=a["texto"]
def p9557(qs):
    q18=por_id(qs,"P9557-Q018"); tira_marcador(q18,"img",1); q18["imagens"].pop(0)   # a imagem era só a faixa "LINGUAGENS, CÓDIGOS E SUAS TECNOLOGIAS" (2185x148), não é figura da questão
    limpa_alts(qs)
    move(qs,"P9557-Q002",["P9557-Q003","P9557-Q004"],fonte=1,cabecalho="**As questões de número 03 e 04 tomarão como base o texto abaixo:**")
    move(qs,"P9557-Q006",["P9557-Q007","P9557-Q008"],fonte=1,cabecalho="**As questões de número 07 e 08 tomarão como base o texto abaixo:**")
    move(qs,"P9557-Q010",["P9557-Q011","P9557-Q012","P9557-Q013"],fonte=1)
    move(qs,"P9557-Q014",["P9557-Q015","P9557-Q016"],fonte=1)
    move(qs,"P9557-Q018",["P9557-Q019-ING","P9557-Q020-ING"],fonte=0)
    move(qs,"P9557-Q020-ING",["P9557-Q021-ING","P9557-Q022-ING"],fonte=1)
    move(qs,"P9557-Q020-ESP",["P9557-Q021-ESP","P9557-Q022-ESP"],cabecalho="**As questões de número 21 e 22 terão como base o texto abaixo:**")
    por_id(qs,"P9557-Q024-ESP")["apos_alternativas"]=""   # só o rodapé de página
if __name__=="__main__":
    print(aplica("P9561",p9561)); print(aplica("P9559",p9559)); print(aplica("P9563",lambda qs:None)); print(aplica("P9565",lambda qs:None)); print(aplica("P9557",p9557))

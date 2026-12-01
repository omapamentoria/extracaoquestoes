# UNEMAT 2022-2 e 2023-2: no PDF há DUAS provas de língua estrangeira (espanhol e inglês, Q34 e Q35). O extrator deixou a prova de inglês
# dentro de outras peças (2022: no fim da Q35 espanhola; 2023: dentro dos textos-base T3/T4 ligados por engano às questões em espanhol).
# Aqui as peças são separadas (texto copiado do que o extrator leu; conferido com o texto bruto do PDF). Idempotente. Rodar ANTES do roda_lote.
import json,re,copy
R="/home/user/extracaoquestoes"
def carrega(pid,ano):
    d=f"{R}/_banco/questoes/UNEMAT/{ano}/{pid}"; return d,json.load(open(d+"/questoes.json")),json.load(open(d+"/textos_base.json"))
def alts(s):
    ms=list(re.finditer(r"(?m)^\(([A-E])\)[ \t]*",s)); assert [m.group(1) for m in ms]==list("ABCDE"),[m.group(1) for m in ms]
    ant=s[:ms[0].start()].strip(); out={}
    for i,m in enumerate(ms): out[m.group(1)]=s[m.end():(ms[i+1].start() if i+1<len(ms) else len(s))].strip()
    return ant,out
def novo(modelo,sufixo,idioma,enunciado,fontes,al,bases=None):
    q=copy.deepcopy(modelo); q["id"]=re.sub(r"-(ING|ESP)$","",q["id"])+sufixo; q["idioma"]=idioma; q["enunciado"]=enunciado; q["fontes"]=fontes
    q["alternativas"]=[{"letra":k,"texto":v} for k,v in al.items()]; q["apos_alternativas"]=""; q["imagens"]=[]; q["gabarito"]=None; q["anulada"]=False
    q["alertas"]=[]; q["status_revisao"]="idioma separado à mão (texto lido pelo extrator, conferido com o PDF)"
    if bases is not None: q["textos_base_ids"]=bases; q["texto_base_id"]=bases[0] if bases else None
    return q
def marca_esp(q):
    q["idioma"]="espanhol"; q["id"]=re.sub(r"-(ING|ESP)$","",q["id"])+"-ESP"
def p2022():
    d,qs,tb=carrega("P9567","2022")
    if any(q["id"].endswith(("-ESP","-ING")) for q in qs): return "2022 já feito"
    q34=[q for q in qs if q["numero"]==34][0]; q35=[q for q in qs if q["numero"]==35][0]
    apos=q35["apos_alternativas"]; i=apos.index("**Questão 34.**"); j=apos.index("**Questão 35.**"); k=apos.index("**REDAÇÃO**")
    c34=apos[i+len("**Questão 34.**"):j].strip(); c35=apos[j+len("**Questão 35.**"):k].strip()
    e34,a34=alts(c34); e35,a35=alts(c35)
    e34=e34.replace("\n\nPara que","\n\n{{fonte:1}}\n\nPara que",1); e35=e35.replace("\n\nNo texto,","\n\n{{fonte:1}}\n\nNo texto,",1)
    assert "{{fonte:1}}" in e34 and "{{fonte:1}}" in e35
    f_borges,f_parade,f_jet=q35["fontes"]
    n34=novo(q34,"-ING","inglês",e34,[f_parade],a34,[]); n35=novo(q35,"-ING","inglês",e35,[f_jet],a35,[])
    # espanhol: fica o que o extrator leu; a Q35 perde o bloco de inglês e as fontes do inglês
    marca_esp(q34); marca_esp(q35); q35["apos_alternativas"]=""; q35["fontes"]=[f_borges]
    q35["enunciado"]=re.sub(r"\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n\{\{fonte:3\}\}","{{fonte:1}}",q35["enunciado"]); assert "{{fonte:2}}" not in q35["enunciado"]
    qs+= [n34,n35]; qs.sort(key=lambda x:(x["numero"],x["id"]))
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); return "2022 ok"
ESP_BASE=("**Texto para as Questões 34 e 35.**\n\n“[...]\n\nAgachándose y poniendo la mano izquierda en una de las partes verticales, y la derecha en la horizontal correspondiente, "
"se está en posesión momentánea de un peldaño o escalón. Cada uno de estos peldaños, formados como se ve por dos elementos, se sitúa un tanto más arriba y adelante que el anterior, "
"principio que da sentido a la escalera, ya que cualquiera otra combinación producirá formas quizá más bellas o pintorescas, pero incapaces de trasladar de una planta baja a un primer piso.\n\n"
"Las escaleras se suben de frente, pues hacia atrás o de costado resultan particularmente incómodas. La actitud natural consiste en mantenerse de pie, los brazos colgando sin esfuerzo, "
"la cabeza erguida aunque no tanto que los ojos dejen de ver los peldaños inmediatamente superiores al que se pisa, y respirando lenta y regularmente. Para subir una escalera se comienza por "
"levantar esa parte del cuerpo situada a la derecha abajo, envuelta casi siempre en cuero o gamuza, y que salvo excepciones cabe exactamente en el escalón.\n\n"
"Puesta en el primer peldaño dicha parte, que para abreviar llamaremos pie, se recoge la parte equivalente de la izquierda (también llamada pie, pero que no ha de confundirse con el pie antes citado), "
"y llevándola a la altura del pie, se le hace seguir hasta colocarla en el segundo peldaño, con lo cual en éste descansará el pie, y en el primero descansará el pie. [...] Llegado en esta forma al segundo peldaño, "
"basta repetir alternadamente los movimientos hasta encontrarse con el final de la escalera. Se sale de ella fácilmente, con un ligero golpe de talón que la fija en su sitio, del que no se moverá hasta el momento del descenso. [...]”.\n\n{{fonte:1}}")
def p2023():
    d,qs,tb=carrega("P9569","2023")
    if any(q["id"].endswith(("-ESP","-ING")) for q in qs): return "2023 já feito"
    q34=[q for q in qs if q["numero"]==34][0]; q35=[q for q in qs if q["numero"]==35][0]; B={t["id"]:t for t in tb}
    t3,t4=B["P9569-T3"],B["P9569-T4"]
    def parte(t,m):
        i=t["texto"].index(m); base=t["texto"][:i].rstrip(); resto=t["texto"][i+len(m):].strip(); return base,resto
    b3,r3=parte(t3,"**Questão 34.**"); b4,r4=parte(t4,"**Questão 35.**")
    e34,a34=alts(r3); e35,a35=alts(r4)
    n34=novo(q34,"-ING","inglês",e34,[],a34,["P9569-T3"]); n35=novo(q35,"-ING","inglês",e35,[],a35,["P9569-T4"])
    t3["texto"]=b3; t4["texto"]=b4
    tb.append({"id":"P9569-T5","texto":ESP_BASE,"fontes":["CORTÁZAR, J. Instrucciones para subir una escalera. **Historias de Cronopios y de Famas**, 1962. (Adaptado)"],"imagens":[],"alertas":[],"paginas":[16,17],"caixas":{},"faixa_questoes":[34,35],"questoes":["P9569-Q034-ESP","P9569-Q035-ESP"],"recortes":[]})
    for q in (q34,q35): marca_esp(q); q["textos_base_ids"]=["P9569-T5"]; q["texto_base_id"]="P9569-T5"
    q35["apos_alternativas"]=""
    t3["questoes"]=["P9569-Q034-ING"]; t4["questoes"]=["P9569-Q035-ING"]
    qs+=[n34,n35]; qs.sort(key=lambda x:(x["numero"],x["id"]))
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1); return "2023 ok"
if __name__=="__main__": print(p2022()); print(p2023())

# UNEMAT 2015-2 e 2016-2: as duas provas de língua estrangeira (espanhol e inglês, Q43 e Q44) vêm inteiras (texto + enunciado + alternativas) e o extrator
# deixou a de inglês dentro de apos_alternativas da Q44 em espanhol. Aqui são separadas em questões próprias (palavra por palavra do que o extrator leu;
# só se juntam linhas partidas e se reposiciona o marcador de fonte). 2015: também a Q26 (a prova rotulou duas questões como "QUESTÃO 25"). Idempotente.
import json,re,sys
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unemat")
import importlib; L=importlib.import_module("03_linguas_2022_2023")
def alts_inline(s):
    pos=[]; i=0
    for l in "ABCDE":
        m=re.compile(r"(?:^|\s)\(%s\)\s"%l).search(s,i); assert m,(l,s[-200:]); pos.append((l,m.start(),m.end())); i=m.end()
    ant=s[:pos[0][1]].strip(); out={}
    for k,(l,a,b) in enumerate(pos): out[l]=re.sub(r"\s*\n+\s*"," ",s[b:(pos[k+1][1] if k+1<len(pos) else len(s))]).strip()
    return ant,out
def plano(t): return re.sub(r"[ ]{2,}\n"," ",t)
def junta(base):   # linha de ponta partida pelo extrator ("one\n\nday\n\nbe")
    return re.sub(r"(?<=[a-z,])\s*\n\n(?=[a-z])"," ",plano(base))
def par(pid,ano,esp_ids,ing,f_idx,corte=None):
    d,qs,_=L.carrega(pid,ano)
    if any(q["id"].endswith(("-ESP","-ING")) for q in qs): return pid+" já feito"
    src=[q for q in qs if q["numero"]==44][0]; q43=[q for q in qs if q["numero"]==43][0]; apos=src["apos_alternativas"]
    if corte: apos=apos[:apos.index(corte)].rstrip()
    i44=apos.index("**QUESTÃO 44**"); c43=apos[:i44]; c44=apos[i44+len("**QUESTÃO 44**"):]
    c43=c43[c43.index("**QUESTÃO 43**")+len("**QUESTÃO 43**"):]
    novos=[]
    for n,c,(marca,fi) in ((43,c43,ing[0]),(44,c44,ing[1])):
        ant,al=alts_inline(c); k=ant.index(marca); base=junta(ant[:k]).strip(); stem=plano(ant[k:]).strip()
        q=L.novo(src,"-ING","inglês",base+"\n\n{{fonte:1}}\n\n"+stem,[src["fontes"][fi]],al,[]); q["numero"]=n; q["id"]=f"{pid}-Q{n:03d}-ING"; novos.append(q)
    for q in (q43,src): L.marca_esp(q)
    keep=[src["fontes"][f_idx]]; src["fontes"]=keep
    src["enunciado"]=re.sub(r"(\{\{fonte:\d+\}\}\n\n)+","{{fonte:1}}\n\n",src["enunciado"],count=1); assert src["enunciado"].count("{{fonte:")==1
    src["apos_alternativas"]=""
    qs+=novos; qs.sort(key=lambda x:(x["numero"],x["id"]))
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); return pid+" ok"
def q26_2015():
    d,qs,_=L.carrega("P9563","2015"); 
    if any(q["numero"]==26 for q in qs): return "Q26 já feita"
    q25=[q for q in qs if q["numero"]==25][0]; a=q25["apos_alternativas"]; a=a[a.index("**QUESTÃO 25**")+len("**QUESTÃO 25**"):]
    ant,al=alts_inline(a); q=L.novo(q25,"",None,plano(ant).strip(),[],al,None); q["numero"]=26; q["id"]="P9563-Q026"; q["idioma"]=None
    q25["apos_alternativas"]=""; qs.append(q); qs.sort(key=lambda x:(x["numero"],x["id"]))
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); return "Q26 ok"
if __name__=="__main__":
    print(par("P9563","2015",None,[("Com relação às TVs",1),("Com base no texto, analise",2)],0)); print(q26_2015())
    print(par("P9565","2016",None,[("De acordo com a sinopse",1),("Assinale a alternativa que corresponde",2)],0,corte="Para uma coisa a votação de ontem"))

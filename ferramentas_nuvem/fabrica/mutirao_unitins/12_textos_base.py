#!/usr/bin/env python3
# UNITINS P9652/P9654/P9657: refaz os textos-base (o extrator juntou/perdeu os de 2 colunas, deixou texto-base depois da alternativa E e criou "textos-base" que sao so o titulo da materia).
# Le as linhas do PDF pelas caixas das questoes (10_alternativas.le_questao), monta o texto-base e liga as questoes certas em textos_base.json / questoes.json. Idempotente. Roda DEPOIS do 10.
import sys,json,re,os,pdfplumber
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import importlib; A=importlib.import_module("10_alternativas")
R=A.R
def carrega(pid,ano):
    d=f"{R}/_banco/questoes/UNITINS/{ano}/{pid}"
    return d,json.load(open(d+"/questoes.json")),(json.load(open(d+"/textos_base.json")) if os.path.exists(d+"/textos_base.json") else []),pdfplumber.open(f"{R}/_norm/{pid}.pdf")
def linhas(qs,pdf,num):
    q=[x for x in qs if x["numero"]==num and not x["id"].endswith(("-ING","-ESP"))][0]; return A.le_questao(q,pdf)
class Cur:
    """cursor de linhas: pega trechos por prefixo do texto (cada prefixo tem que achar uma caixa, a partir da posicao atual)"""
    def __init__(s,cx,ini=0): s.cx=cx; s.p=ini
    def um(s,pref):
        for i in range(s.p,len(s.cx)):
            if s.cx[i]["t"].startswith(pref): s.p=i+1; return s.cx[i]
        raise SystemExit(f"prefixo nao achado: {pref!r}")
    def ate(s,a,b):
        for i in range(s.p,len(s.cx)):
            if s.cx[i]["t"].startswith(a):
                for j in range(i,len(s.cx)):
                    if s.cx[j]["t"].startswith(b): s.p=j+1; return s.cx[i:j+1]
        raise SystemExit(f"trecho nao achado: {a!r}..{b!r}")
NOTAS=[]
def prosa(ls,gap=14.5):
    """linhas -> paragrafos (quebra: espaco vertical maior que o normal na mesma pagina/coluna); hifen de fim de linha tirado so se a palavra junta existe no vocabulario"""
    paras=[];prev=None
    for c in ls:
        t=c["t"]
        if prev is None: paras.append(t)
        elif ((c["pg"],c["col"])==(prev["pg"],prev["col"]) and c["y"]-prev["y"]>gap) or t.startswith("– "): paras.append(t)
        else:
            a=paras[-1]
            if a.endswith("-") and t.startswith("-"): paras[-1]=a+t[1:]   # hifen de URL repetido na quebra
            else: paras[-1]=A.junta(a,t,NOTAS)
        prev=c
    return "\n\n".join(paras)
def verso(ls,gap=24):
    out=[];prev=None
    for c in ls:
        if prev is not None and (c["pg"],c["col"])==(prev["pg"],prev["col"]) and c["y"]-prev["y"]>gap: out.append("\n\n")
        elif prev is not None: out.append("  \n")
        out.append(c["t"]); prev=c
    return "".join(out).replace("  \n\n\n","\n\n")
def base(bid,pid,texto,questoes,paginas,imagens=()):
    nums=[int(re.search(r"Q(\d+)",q).group(1)) for q in questoes]
    return {"id":f"{pid}-{bid}","texto":texto,"fontes":[],"imagens":list(imagens),"alertas":["ajuste à mão: texto-base relido do PDF (10/12_textos_base)"],"paginas":paginas,"caixas":{},"faixa_questoes":[min(nums),max(nums)],"questoes":questoes,"recortes":[]}
def liga(qs,tbs,tid,ids):
    """garante que o texto-base tid esta ligado (so ele, sem outros textos-base 'T..') as questoes ids; tira de quem nao esta na lista"""
    for q in qs:
        if q["id"] in ids:
            if tid not in q["textos_base_ids"]: q["textos_base_ids"]=q["textos_base_ids"]+[tid]
            q["texto_base_id"]=q["textos_base_ids"][0]
        elif tid in q["textos_base_ids"]:
            q["textos_base_ids"]=[x for x in q["textos_base_ids"] if x!=tid]; q["texto_base_id"]=q["textos_base_ids"][0] if q["textos_base_ids"] else None
def poe(tbs,b):
    tbs[:]=[t for t in tbs if t["id"]!=b["id"]]+[b]
def tira(qs,tbs,tid):
    tbs[:]=[t for t in tbs if t["id"]!=tid]
    for q in qs:
        if tid in q["textos_base_ids"]:
            q["textos_base_ids"]=[x for x in q["textos_base_ids"] if x!=tid]; q["texto_base_id"]=q["textos_base_ids"][0] if q["textos_base_ids"] else None
def grava(d,qs,tbs):
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(tbs,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    nl=d+"/textos_nao_ligados.json"
    if os.path.exists(nl):
        usados={x for q in qs for x in q["textos_base_ids"]}
        json.dump([t for t in json.load(open(nl)) if t["id"] not in usados],open(nl,"w"),ensure_ascii=False,indent=1)
def bloco_url(ls): return prosa(ls,gap=99)
# ------------------------------------------------------------------ P9652: so titulos de materia viraram "texto-base"
def p9652():
    d,qs,tbs,pdf=carrega("P9652",2019)
    for t in ("T1","T2","T3"):
        if any(x["id"]==f"P9652-{t}" and re.fullmatch(r"\*\*[A-ZÀ-Ú ]+\*\*",x["texto"].strip()) for x in tbs): tira(qs,tbs,f"P9652-{t}")
    grava(d,qs,tbs)
# ------------------------------------------------------------------ P9654: textos-base das questoes 3-5 e 6-7 ficaram depois da alternativa; T3 inglês com título de matéria
def p9654():
    d,qs,tbs,pdf=carrega("P9654",2019)
    cx=linhas(qs,pdf,2); c=Cur(cx)
    cab=c.um("O texto a seguir foi retirado"); tit=c.um("Células-tronco regeneram"); corpo=c.ate("A insuficiência cardíaca","até diminuiu as cicatrizes"); fonte=c.um("Fonte: Leonardi")
    h=re.sub(r"questões 3 , 4 e 5","questões 3, 4 e 5",cab["t"])
    poe(tbs,base("T4","P9654",h+"\n\n**"+tit["t"]+"**\n\n"+prosa(corpo,gap=99)+"\n\n"+fonte["t"],["P9654-Q003","P9654-Q004","P9654-Q005"],[1]))
    cx=linhas(qs,pdf,5); c=Cur(cx)
    cab=c.um("Leia o excerto do conto"); corpo=c.ate("Chegando em casa","menina com um livro")
    poe(tbs,base("T5","P9654",cab["t"]+"\n\n"+prosa(corpo,gap=99),["P9654-Q006","P9654-Q007"],[2]))
    liga(qs,tbs,"P9654-T4",["P9654-Q003","P9654-Q004","P9654-Q005"]); liga(qs,tbs,"P9654-T5",["P9654-Q006","P9654-Q007"])
    for t in tbs:   # tirinha das questões 8, 9 e 10 (o extrator só ligou 8 e 9)
        if t["id"]=="P9654-T2": t["questoes"]=["P9654-Q008","P9654-Q009","P9654-Q010"]; t["faixa_questoes"]=[8,10]
        if t["id"]=="P9654-T3":   # texto em inglês das questões 16-20: tira o título "INGLÊS" (rótulo da matéria)
            t["texto"]=re.sub(r"^\*\*INGLÊS\*\*\n\n","",t["texto"]); t["questoes"]=[f"P9654-Q0{n}" for n in range(16,21)]; t["faixa_questoes"]=[16,20]
    liga(qs,tbs,"P9654-T2",["P9654-Q008","P9654-Q009","P9654-Q010"]); liga(qs,tbs,"P9654-T3",[f"P9654-Q0{n}" for n in range(16,21)])
    grava(d,qs,tbs)
# ------------------------------------------------------------------ P9657: textos-base em 2 colunas
def p9657():
    d,qs,tbs,pdf=carrega("P9657",2020)
    Q=lambda n:f"P9657-Q{n:03d}"
    # (a) Textos 1, 2 e 3 das questões 34 e 35 (veio depois da alternativa E da 33); Texto 3 = charge (imagem que o extrator pôs na 33)
    q33=[q for q in qs if q["numero"]==33 and not q["id"].endswith(("-ING","-ESP"))][0]
    img=q33["imagens"][0] if q33["imagens"] else None
    if img is None:
        old=[t for t in tbs if t["id"]=="P9657-T20"]; img=old[0]["imagens"][0] if old else None
    assert img and img["arquivo"]=="img/Q033_img1.png"
    c=Cur(linhas(qs,pdf,33)); h=c.um("Textos 1, 2 e 3 para responder"); c.um("Texto 1"); tit=c.um("Confidência do Itabirano"); aut=c.um("Autor:")
    est=c.ate("Alguns anos vivi","Mas como dói!"); fo1=c.um("ANDRADE, Carlos"); c.um("Texto 2"); p2=c.ate("O destino da","alimenta o negócio"); fo2=c.ate("Disponível em: https://www.em.com.br","shtml."); c.um("Texto 3"); fo3=c.ate("Disponível em: https://encrypted","em: 03 out")
    # estrofes: quebra de pagina no meio da estrofe nao conta como espaco
    tx=(h["t"]+"\n\nTexto 1\n\n**"+tit["t"]+"**\n\n"+aut["t"]+"\n\n"+verso(est)+"\n\n"+fo1["t"]+"\n\nTexto 2\n\n"+prosa(p2)+"\n\n"+prosa(fo2,gap=99)+"\n\nTexto 3\n\n{{img:1}}\n\n"+prosa(fo3,gap=99))
    tx=tx.replace("itabira -e-a-","itabira-e-a-").replace("juntas. shtml.","juntas.shtml.").replace("UNiEmJzw _K1r","UNiEmJzw_K1r")   # URL partida na quebra de linha
    poe(tbs,base("T20","P9657",tx,[Q(34),Q(35)],[9,10],[dict(img,id=1)]))
    # (b) Crise climática (36 e 37): veio depois da alternativa E da 35
    c=Cur(linhas(qs,pdf,35)); h=c.um("Texto para responder às questões 36 e 37"); tit=c.ate("Crise climática deve","grações"); corpo=c.ate("Ao longo da história","Ionesco, em entrevista"); resto=c.ate("“No entanto, é altamente","[...].")
    fo=c.ate("Disponível em: https://nacoesunidas","to publicado em")
    corpo_t=prosa(corpo+resto,gap=14.5)
    tx=h["t"]+"\n\n**"+prosa(tit,gap=99)+"**\n\n"+corpo_t+"\n\n"+prosa(fo,gap=99).replace("assenta mentos","assentamentos")
    poe(tbs,base("T21","P9657",tx,[Q(36),Q(37)],[11]))
    # (c) Brandão (38 e 39): depois da alternativa E da 37
    c=Cur(linhas(qs,pdf,37)); h=c.um("Texto para responder às questões 38 e 39"); r=c.um("[...]"); corpo=c.ate("Paletó?","coisas como devem ser"); fo=c.ate("Brandão, Ignácio","São Paulo: Global")
    tx=h["t"]+"\n\n"+r["t"]+"\n\n"+prosa(corpo)+"\n\n"+prosa(fo,gap=99)
    poe(tbs,base("T22","P9657",tx,[Q(38),Q(39)],[12]))
    # (d) Órfã (40): começa depois da alternativa E da 39, termina no começo da 40
    c=Cur(linhas(qs,pdf,39)); h=c.um("Texto para responder à questão 40"); tit=c.um("Órfã"); est=c.ate("Não adianta fugir","Doente")
    pg13=pdf.pages[12].crop((302,0,pdf.pages[12].width,95)).extract_text_lines()   # topo da coluna da direita da pag. 13: fim do poema e fonte (nao estao nas caixas de nenhuma questao)
    fim=[l["text"] for l in pg13]; assert fim[0]=="Órfã de pais" and fim[1]=="Órfã de país." and fim[2].startswith("POTIGUARA"),fim
    tx=h["t"]+"\n\n**"+tit["t"]+"**\n\n"+verso(est)+"  \n"+fim[0]+"  \n"+fim[1]+"\n\n"+" ".join(fim[2:])
    poe(tbs,base("T23","P9657",tx,[Q(40)],[13]))
    # (e) Textos 1 e 2 (T7) e Texto 3 (T8) das questões 44 e 45: URL e palavra partidas
    nl=json.load(open(d+"/textos_nao_ligados.json")) if os.path.exists(d+"/textos_nao_ligados.json") else []
    ja={x["id"] for x in tbs}
    ING=[f"P9657-Q0{n}-ING" for n in range(46,51)]
    for t in nl:   # textos que o extrator deixou sem ligar: tirinha da 33, Textos 1 e 2 da 44-45 e o texto em inglês das questões 46-50 (inglês)
        if t["id"] in ja: continue
        t=dict(t); t.setdefault("fontes",[]); t.setdefault("imagens",[]); t.setdefault("alertas",[]); t.setdefault("caixas",{}); t.setdefault("recortes",[])
        if t["id"]=="P9657-T7": t["questoes"]=[Q(44),Q(45)]; t["faixa_questoes"]=[44,45]; tbs.append(t)
        if t["id"]=="P9657-T5": t["questoes"]=[Q(33)]; t["faixa_questoes"]=[33,33]; t["imagens"]=[{"id":1,"arquivo":"img/T5_img1.png","pagina":9,"bbox":None}]; tbs.append(t)
        if t["id"]=="P9657-T9": t["texto"]=re.sub(r"^\*\*LÍNGUA INGLESA\*\*\n\n","",t["texto"]); t["questoes"]=ING; t["faixa_questoes"]=[46,50]; tbs.append(t)
    for t in tbs:
        if t["id"]=="P9657-T5" and not t.get("imagens"): t["imagens"]=[{"id":1,"arquivo":"img/T5_img1.png","pagina":9,"bbox":None}]
    for t in tbs:
        if t["id"]=="P9657-T9": t["texto"]=t["texto"].replace("*The Guar-* *dian*","*The Guardian*").replace("stu-bble","stubble").replace("aug/23/ amazon","aug/23/amazon")
        t["texto"]=t["texto"].replace("encanto-\n\n-magico/","encanto-magico/").replace("reuni-\n\ndas","reunidas")
        if t["id"]=="P9657-T8": t["questoes"]=[Q(45)]; t["faixa_questoes"]=[45,45]
    for t in ("T1","T2","T6"):   # títulos de matéria
        if any(x["id"]==f"P9657-{t}" and re.fullmatch(r"\*\*[A-ZÀ-Ú ]+\*\*",x["texto"].strip()) for x in tbs): tira(qs,tbs,f"P9657-{t}")
    # T14: lixo (páginas 18-19 inteiras: texto + questões do espanhol): sai de todas
    tira(qs,tbs,"P9657-T14")
    for t in ("T11","T13"): tira(qs,tbs,f"P9657-{t}")   # copias em espanhol que o extrator ligou ao inglês (o espanhol tem TESP9/TESP11)
    q33["imagens"]=[]
    PT=lambda ns:[Q(n) for n in ns]
    liga(qs,tbs,"P9657-T5",PT([33])); liga(qs,tbs,"P9657-T20",PT([34,35])); liga(qs,tbs,"P9657-T21",PT([36,37])); liga(qs,tbs,"P9657-T22",PT([38,39])); liga(qs,tbs,"P9657-T23",PT([40]))
    liga(qs,tbs,"P9657-T9",ING)
    liga(qs,tbs,"P9657-T7",PT([44,45])); liga(qs,tbs,"P9657-T8",PT([45]))
    # ordem dos textos-base de cada questão: T7 antes de T8 na 45
    for q in qs:
        if q["id"]==Q(45): q["textos_base_ids"]=["P9657-T7","P9657-T8"]; q["texto_base_id"]="P9657-T7"
    grava(d,qs,tbs)
if __name__=="__main__":
    p9652(); p9654(); p9657()
    for n in NOTAS: print(n)

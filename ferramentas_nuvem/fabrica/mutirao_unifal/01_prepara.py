#!/usr/bin/env python3
# UNIFAL-MG (CEBRASPE) PSV 2025 (P9605) e PSV 2026 (P9607): refaz o que o extrator nao acha ou erra, ANTES do roda_lote.py (sem --reextrai).
#   - idioma (as questoes 11-15 aparecem 2x: 1o bloco = inglês, 2o = espanhol; ids -ING / -ESP) e imagens do 11-15 gravadas com o mesmo nome
#   - textos-base (Kuarup, I-Juca Pirama, Text 1A15, ... ) lidos do PDF por coluna (lay.py) e ligados as questoes certas
#   - restos colados na alternativa E (cabecalho de secao, "Espaço livre", proximo texto-base), rodape <UNIFAL_MG...>, imagens que sao so cabecalho de questao
#   - formulas/alternativas desenhadas (lidas na imagem da pagina e conferidas com a resolucao da questao), tabelas e poemas (estrofes)
# Idempotente: parte sempre de questoes.orig.json (copia do extrator).
import json,os,re,shutil,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lay
R="/home/user/extracaoquestoes"; PDF={"P9605":(2025,"2026/prova objetiva"),"P9607":(2026,"2027/unifal 2027 - prova objetiva")}
norm=lambda s:re.sub(r"\W+","",re.sub(r"<[^>]+>|\{\{[^}]+\}\}|\\[()]|\*|\\frac|\\widehat","",s or "").lower())
RODAPE=re.compile(r"\s*<UNIFAL_MG\w+>\s*")
def cut_alt(ext,lay_t):
    """alternativa do extrator sem o que veio colado depois (a leitura por coluna e' a referencia do ponto final)"""
    n=norm(lay_t)
    if not n or not norm(ext).startswith(n): return ext
    for i in range(1,len(ext)+1):
        if norm(ext[:i])==n: return ext[:i].rstrip()
    return ext
def junta(ls):
    out=""
    for s in ls:
        s=s.strip()
        if not s: continue
        out=(out+s) if out.endswith("-") and out[-2:-1].isalpha() and s[:1].islower() and out.endswith("teco-") else (out+" "+s if out else s)
    return re.sub(r"\s+"," ",out)
def paras(ls):
    P=[]
    for s in ls:
        if not s.strip(): continue
        ind=len(s)-len(s.lstrip())
        if not P or ind>=6: P.append([s.strip()])
        else: P[-1].append(s.strip())
    out=[junta(p) for p in P]; r=[]
    for x in out:   # "Internet:" e o endereco ficaram em linhas de recuo grande: um paragrafo so
        if r and r[-1].endswith(":") and x.startswith("<"): r[-1]+=" "+x
        else: r.append(x)
    return r
def negrito(txt,titulos):
    for t in titulos:
        rx=r"\s+".join(re.escape(w) for w in t.split()); m=re.search(rx,txt)
        assert m,("titulo nao achado",t); txt=txt[:m.start()]+"**"+t+"**"+txt[m.end():]
    return txt
def estrofes(ls,grupos):
    ls=[s.strip() for s in ls if s.strip()]; assert sum(grupos)==len(ls),(sum(grupos),len(ls),ls[:3])
    out=[];i=0
    for g in grupos: out.append("  \n".join(ls[i:i+g])); i+=g
    return "\n\n".join(out)
def tira_img(q,ids):
    ids=set(ids); q["imagens"]=[im for im in q["imagens"] if im["id"] not in ids]
    rm=lambda t:re.sub(r"\n*\{\{img:(\d+)\}\}\n*",lambda m:"\n\n" if int(m.group(1)) in ids else m.group(0),t or "").strip()
    q["enunciado"]=rm(q["enunciado"])
    for a in q["alternativas"]: a["texto"]=rm(a["texto"])
def tb_entry(pid,key,texto,ids,pg):
    return {"id":f"{pid}-T{key}","texto":texto,"fontes":[],"imagens":[],"alertas":[],"paginas":pg,"caixas":{},"faixa_questoes":[],"questoes":ids,"recortes":[]}
def achar(ls,marca,depois=True):
    for i,s in enumerate(ls):
        if marca in s: return i+(1 if depois else 0)
    raise SystemExit("marca nao achada: "+marca)
def principal(pid):
    ano,arq=PDF[pid]; D=f"{R}/_banco/questoes/UNIFAL/{ano}/{pid}"; f=D+"/questoes.json"
    if not os.path.exists(D+"/questoes.orig.json"): shutil.copy(f,D+"/questoes.orig.json")
    qs=json.load(open(D+"/questoes.orig.json")); L=lay.parse(f"{R}/DRIVE NOVO/Públicas/UNIFAL/{arq}"); assert len(L["qs"])==len(qs)==75
    # --- idioma: 1o bloco de 11-15 = inglês, 2o = espanhol
    vistos={}
    for q in qs:
        if 11<=q["numero"]<=15:
            vistos[q["numero"]]=vistos.get(q["numero"],0)+1
            q["idioma"]={1:"inglês",2:"espanhol"}[vistos[q["numero"]]]; q["id"]=f"{pid}-Q{q['numero']:03d}-"+("ING" if vistos[q["numero"]]==1 else "ESP")
    ix={(q["numero"],q.get("idioma")):k for k,q in enumerate(qs)}
    G=lambda n,idi=None:qs[ix[(n,idi)]]; Ly=lambda n,idi=None:L["qs"][ix[(n,idi)]]
    # --- imagens do 11-15 (o extrator gravou inglês e espanhol com o mesmo nome Q0NN_img1.png) e figura do Q16 presa ao Q15 espanhol (2026)
    PDFP=f"{R}/DRIVE NOVO/Públicas/UNIFAL/{arq}"
    import pdfplumber
    _pdf=pdfplumber.open(PDFP)
    def ajusta(pg,bbox):
        """o extrator comeca varias figuras no cabecalho cinza 'Questão N': corta a figura logo abaixo da faixa"""
        for w in _pdf.pages[pg-1].extract_words():
            if w["text"].startswith("Quest") and bbox[0]-5<=w["x0"]<=bbox[2] and bbox[1]-3<=w["top"]<=bbox[1]+12: return [bbox[0],round(w["bottom"]+5,1),bbox[2],bbox[3]]
        return list(bbox)
    def corta(pg,bbox,nome):
        bbox=ajusta(pg,bbox); x0,y0,x1,y1=bbox
        subprocess.run(["pdftoppm","-r","300","-f",str(pg),"-l",str(pg),"-x",str(int(x0*300/72)),"-y",str(int(y0*300/72)),"-W",str(int((x1-x0)*300/72)),"-H",str(int((y1-y0)*300/72)),"-png","-singlefile",PDFP,f"{D}/{nome[:-4]}"],check=True)
    for q in qs:
        if q.get("idioma") and q["imagens"]:
            im=q["imagens"][0]
            if pid=="P9607" and q["idioma"]=="espanhol" and q["numero"]==15:   # a "imagem" do Q15 espanhol e' a obra Cruzes do Q16 (pag. 6, sem o cabecalho 'Artes'/'Questão 16')
                q16=[x for x in qs if x["numero"]==16][0]; corta(6,[303.1,90,568.8,423.5],"img/Q016_img1.png")
                q16["imagens"]=[{"id":1,"arquivo":"img/Q016_img1.png","pagina":6,"bbox":[303.1,90,568.8,423.5]}]; q16["enunciado"]="{{img:1}}\n\n"+q16["enunciado"]
                q["imagens"]=[]; q["enunciado"]=re.sub(r"\{\{img:1\}\}\n*","",q["enunciado"]); continue
            nome=f"img/Q{q['numero']:03d}_{'ING' if q['idioma']=='inglês' else 'ESP'}_img1.png"; im["bbox"]=ajusta(im["pagina"],im["bbox"]); corta(im["pagina"],im["bbox"],nome); im["arquivo"]=nome
    for q in qs:   # figuras do extrator que comecam no cabecalho 'Questão N' (e nao foram refeitas acima)
        for im in q["imagens"]:
            if "_ING_" in im["arquivo"] or "_ESP_" in im["arquivo"] or im["arquivo"]=="img/Q016_img1.png": continue
            nb=ajusta(im["pagina"],im["bbox"])
            if nb!=list(im["bbox"]): corta(im["pagina"],nb,im["arquivo"]); im["bbox"]=nb
    # --- limpeza geral: rodape do caderno, "Espaço livre", cabecalho de secao colado, E cortada pela leitura por coluna
    for q,a in zip(qs,L["qs"]):
        q["enunciado"]=RODAPE.sub("",q["enunciado"]).strip()
        for al in q["alternativas"]:
            al["texto"]=RODAPE.sub("",al["texto"]).strip()
            if al["letra"] in a["alts"]: al["texto"]=cut_alt(al["texto"],a["alts"][al["letra"]])
        q["apos_alternativas"]=""
        if not (pid=="P9607" and q["numero"]==57):   # linha partida no meio da frase pelo extrator ("\n\n" no lugar do espaco); o poema Q57/2026 tem estrofe de verdade
            j_=lambda t:re.sub(r"([^\n.:;!?”\"\)\]])\n\n([a-zà-ú])",r"\1 \2",t)
            q["enunciado"]=j_(q["enunciado"])
            for al in q["alternativas"]: al["texto"]=j_(al["texto"])
        q["enunciado"]=q["enunciado"].replace("obra **Cruzes**, de\n\nAuad","obra **Cruzes**, de Auad").replace("“expliquem”\n\nna terceira","“expliquem” na terceira")
        q["alertas"]=[w for w in q["alertas"] if not w.startswith(("linha da página","há texto depois","imagem 1 tem texto"))]
    BASES=[]   # (chave, texto, [(numero,idioma)], paginas)
    if pid=="P9605":
        # Kuarup (antes da Questao 1) -> 1-6
        t=paras(L["pre"][achar(L["pre"],"Kuarup",False):]); txt=negrito("\n\n".join(t),["Kuarup"]); BASES.append(("1",txt,[(n,None) for n in range(1,7)],[1]))
        # I-Juca Pirama (depois da E da Q6) -> 7-10
        r=Ly(6)["rest"]; i=achar(r,"Gonçalves Dias"); j=[k for k,s in enumerate(r) if s.strip().startswith("Internet:")][0]
        poema=estrofes(r[i:j],[6]+[4]*8); BASES.append(("2","**I-Juca Pirama**\n\nGonçalves Dias\n\n"+poema+"\n\n"+junta(r[j:]),[(n,None) for n in range(7,11)],[2]))
        # Text 1A15 -> 11-15 inglês
        r=Ly(10)["rest"]; t=paras(r[achar(r,"Text 1A15",False):]); BASES.append(("3",negrito("\n\n".join(t),["Text 1A15"]),[(n,"inglês") for n in range(11,16)],[2,3]))
        # Arranca el rodaje de Amarga Navidad -> 11-13 espanhol
        r=Ly(15,"inglês")["rest"]; t=paras(r[achar(r,"Língua estrangeira – Língua espanhola"):]); BASES.append(("4",negrito("\n\n".join(t),["Arranca el rodaje de Amarga Navidad, la nueva película de Pedro Almodóvar"]),[(n,"espanhol") for n in range(11,14)],[3,4]))
        # Las raíces del guaraní -> 15 espanhol
        r=Ly(14,"espanhol")["rest"]; t=paras(r[achar(r,"Las raíces del guaraní",False):]); BASES.append(("5",negrito("\n\n".join(t),["Las raíces del guaraní"]),[(15,"espanhol")],[4]))
    else:
        t=paras(L["pre"][achar(L["pre"],"Ciência e sociedade",False):]); BASES.append(("1",negrito("\n\n".join(t),["Ciência e sociedade"]),[(n,None) for n in range(1,8)],[1]))
        r=Ly(10)["rest"]; t=paras(r[achar(r,"Língua Estrangeira – Inglês"):]); BASES.append(("2",negrito("\n\n".join(t),["Higher education’s economic benefits to communities"]),[(11,"inglês"),(12,"inglês")],[3,4]))
        r=Ly(12,"inglês")["rest"]; t=paras(r); BASES.append(("3",negrito("\n\n".join(t),["The origins of the university"]),[(13,"inglês"),(14,"inglês")],[4]))
        r=Ly(15,"inglês")["rest"]; t=paras(r[achar(r,"Língua Estrangeira – Espanhol"):]); BASES.append(("4",negrito("\n\n".join(t),["Prepárate para vivir cien años"]),[(n,"espanhol") for n in range(11,16)],[5]))
        r=Ly(65)["rest"]; t=paras(r[achar(r,"Sociologia"):]); BASES.append(("5",negrito("\n\n".join(t),["Brasil bate recorde de desenvolvimento, mas segue prisioneiro da desigualdade racial"]),[(66,None),(67,None)],[16]))
        r=Ly(67)["rest"]; t=paras(r); BASES.append(("6",negrito("\n\n".join(t),["Trabalho intermitente e uberização do trabalho no limiar da Indústria 4.0","Trabalho por meio de plataformas digitais – 2024"]),[(n,None) for n in range(68,71)],[17]))
    tbs=[]
    for key,txt,alvo,pg in BASES:
        ids=[]
        for n,idi in alvo:
            q=G(n,idi); tid=f"{pid}-T{key}"; q["texto_base_id"]=tid; q["textos_base_ids"]=[tid]; ids.append(q["id"])
        e=tb_entry(pid,key,txt,ids,pg); e["faixa_questoes"]=[min(n for n,_ in alvo),max(n for n,_ in alvo)]; tbs.append(e)
    # --- correcoes por questao (cada uma conferida na imagem da pagina e/ou com a resolucao da questao)
    ALT=lambda q,m:[a.update(texto=m[a["letra"]]) for a in q["alternativas"] if a["letra"] in m]
    def alts_lay(q,a): q["alternativas"]=[{"letra":k,"texto":v} for k,v in a["alts"].items()]
    if pid=="P9605":
        q=G(19); q["enunciado"]="Por meio da arte, é possível conhecer as diversas manifestações culturais. Considerando a relação entre arte, identidade e diversidade cultural, assinale a opção correta."; tira_img(q,[1])
        q=G(25); alts_lay(q,Ly(25))
        q=G(26); ALT(q,{"A":"\\(\\frac{1}{9}\\).","B":"\\(\\frac{6}{25}\\).","C":"\\(\\frac{4}{15}\\).","D":"\\(\\frac{2}{9}\\).","E":"\\(\\frac{8}{15}\\)."})
        q=G(27); ALT(q,{"C":"\\(\\frac{9}{2}\\)√3 cm."})
        q=G(28); ALT(q,{"B":"\\(\\frac{4}{3}\\) cm."})
        q=G(32); q["enunciado"]=("Uma amostra de uma substância radioativa, inicialmente com 500 g de massa, tem meia vida de 8 anos. Essa substância radioativa segue a modelagem de decaimento exponencial dada por \\(m(t) = m_0 \\cdot 2^{-t/8}\\), em que \\(m_0\\) corresponde à massa inicial e \\(m(t)\\), à massa remanescente após decorridos \\(t\\) anos.\n\n"
            "Com base nessas informações, é correto afirmar que a massa remanescente da substância será igual a 1/5 da massa inicial depois de decorridos")
        ALT(q,{"A":"\\(8 \\cdot \\frac{\\log 5 + \\log 500}{\\log 2}\\) anos.","B":"\\(\\frac{1}{8} \\cdot \\frac{\\log 5}{\\log 2}\\) anos.","C":"\\(8 \\cdot \\frac{\\log 5}{\\log 2}\\) anos.","D":"\\(\\frac{\\log 5 + \\log 500}{\\log 2}\\) anos.","E":"\\(8 \\cdot \\frac{\\log 2}{\\log 5}\\) anos."})
        q=G(35); tira_img(q,[2])
        q=G(36); q["enunciado"]="De maneira geral, os materiais são encontrados na "+q["enunciado"]
        q=G(40); tira_img(q,[1])
        q["enunciado"]=("Flavorizantes são substâncias que conferem ou intensificam o sabor e o aroma de alimentos ou bebidas. Os flavorizantes artificiais são utilizados para imitar o sabor e o aroma desejados. Entre esses compostos, destacam-se os seguintes.\n\n"
            "| substância | fruta | fórmula química |\n|---|---|---|\n| acetato de etila | maçã | CH<sub>3</sub>CO<sub>2</sub>C<sub>2</sub>H<sub>5</sub> |\n| acetato de octila | laranja | CH<sub>3</sub>CO<sub>2</sub>(CH<sub>2</sub>)<sub>7</sub>CH<sub>3</sub> |\n"
            "| butanoato de etila | abacaxi | CH<sub>3</sub>(CH<sub>2</sub>)<sub>2</sub>CO<sub>2</sub>C<sub>2</sub>H<sub>5</sub> |\n| acetato de isopentila | banana | CH<sub>3</sub>CO<sub>2</sub>(CH<sub>2</sub>)<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub> |\n| butanoato de butila | morango | CH<sub>3</sub>(CH<sub>2</sub>)<sub>2</sub>CO<sub>2</sub>(CH<sub>2</sub>)<sub>3</sub>CH<sub>3</sub> |\n\n"
            "Assinale a opção em que é corretamente indicada a molécula de maior massa molar, entre as moléculas orgânicas citadas, e o respectivo grupo funcional presente.")
        q=G(56); r=Ly(56)["stem"].split("\n"); i=achar(r,"Casas entre bananeiras",False)
        q["enunciado"]="**Cidadezinha qualquer**\n\nCarlos Drummond de Andrade\n\n"+estrofes(r[i:i+7],[7])+"\n\nO poema apresentado remete geograficamente à relação conceitual"; assert r[i+6].strip().startswith("Devagar")
        q=G(58); q["enunciado"]=junta(Ly(58)["stem"].split("\n")); alts_lay(q,Ly(58)); tira_img(q,[1,2,3,4])
        q=G(67); q["enunciado"]=junta(Ly(67)["stem"].split("\n"))
        q=G(69); tira_img(q,[1])
    else:
        tira_img(G(2),[1])
        q=G(9); r=Ly(9)["stem"].split("\n"); i=achar(r,"Minha cantiga servia",False); j=[k for k,s in enumerate(r) if s.strip().startswith("Cecília Meireles.")][0]
        q["enunciado"]="**Viola**\n\n"+estrofes(r[i:j],[3,5,1,1,2,4])+"\n\n{{fonte:1}}\n\nNesse poema de Cecília Meireles, as convenções do gênero lírico"
        q=G(10); r=Ly(10)["stem"].split("\n"); i=achar(r,"A vida da cabra",False); j=[k for k,s in enumerate(r) if s.strip().startswith("João Cabral")][0]
        q["enunciado"]=estrofes(r[i:j],[4,4,4,4])+"\n\n{{fonte:1}}\n\n"+junta([s for s in r[j+1:] if s.strip()])
        q=G(15,"inglês"); q["fontes"]=["Internet: <www.cartoonstock.com>."]; q["enunciado"]=re.sub(r"^\{\{img:1\}\}\n\nInternet: <www.cartoonstock.com>.\n\n\{\{fonte:1\}\}","{{img:1}}\n\n{{fonte:1}}",q["enunciado"]); assert "cartoonstock" not in q["enunciado"]
        for n_ in (65,67): q=G(n_); q["fontes"]=[]; q["enunciado"]=re.sub(r"^\{\{fonte:1\}\}\n*","",q["enunciado"])   # a fonte pertence ao texto-base (Brasil bate recorde / Trabalho intermitente), nao a estas questoes
        q=G(26); ALT(q,{"A":"15 + 15√2 metros.","B":"30 + 30√3 metros.","C":"20√3 + 30√2 metros.","D":"15√2 + 15√3 metros.","E":"60 + 30√2 metros."})
        q=G(32); ALT(q,{"A":"4 dias.","B":"\\(\\sqrt[10]{5}\\) dias.","C":"16 dias.","D":"\\(10 \\cdot \\frac{\\log_{10} 2}{\\log_{10} 5}\\) dias.","E":"\\(10 \\cdot \\log_{2} 5\\) dias."})
        q=G(33); tira_img(q,[1]); q["enunciado"]=q["enunciado"].replace("Na tabela a seguir, é apresentado o total de receitas brutas, em milhões de reais, do referido município nos últimos 8 anos.\n\n","Na tabela a seguir, é apresentado o total de receitas brutas, em milhões de reais, do referido município nos últimos 8 anos.\n\n| ano | total de receitas brutas realizadas (em milhões de reais) |\n|---|---|\n"+"".join(f"| {a} | {v} |\n" for a,v in zip(range(2018,2026),[248,287,227,395,414,495,558,729]))+"\n",1)
        if "| ano |" not in q["enunciado"]:   # o texto antes da imagem ja vinha separado
            q["enunciado"]=re.sub(r"(nos últimos 8 anos\.)\s*",r"\1\n\n| ano | total de receitas brutas realizadas (em milhões de reais) |\n|---|---|\n"+"".join(f"| {a} | {v} |\n" for a,v in zip(range(2018,2026),[248,287,227,395,414,495,558,729]))+"\n",q["enunciado"],1)
        q=G(34); ALT(q,{"A":"\\(100\\sqrt{85+18\\sqrt{3}}\\) metros","B":"\\(400+350\\sqrt{3}\\) metros","C":"1.100 metros","D":"\\(100\\sqrt{85}\\) metros","E":"\\(100\\sqrt{103}\\) metros"})
        q=G(58); r=Ly(58)["stem"].split("\n"); i=achar(r,"A vida aqui só é ruim",False); j=[k for k,s in enumerate(r) if s.strip().startswith("No contexto da geografia")][0]
        q["enunciado"]="**Último pau-de-arara**\n\nRaimundo Fagner\n\n"+estrofes(r[i:j],[3,3,4,4,4,4])+"\n\nNo contexto da geografia populacional, a letra da canção **Último pau-de-arara** remete à ideia de"; tira_img(q,[1])
    for q in qs: q["status_revisao"]="ajustado à mão (mutirao_unifal)"; q["alertas"]=[w for w in q["alertas"] if not w.startswith(("PENDENTE","símbolos lidos","há texto depois","texto curto solto","4 alternativas","letras fora de ordem"))]
    json.dump(qs,open(f,"w"),ensure_ascii=False,indent=1); json.dump(tbs,open(D+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print(pid,"ok:",len(qs),"questoes,",len(tbs),"textos-base")
if __name__=="__main__":
    for p in (sys.argv[1:] or ["P9605","P9607"]): principal(p)

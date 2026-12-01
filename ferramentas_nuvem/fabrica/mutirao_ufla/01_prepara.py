#!/usr/bin/env python3
# UFLA/PAS — prepara as questoes extraidas ANTES do roda_lote.py --lote ufla (sem --reextrai). Idempotente (parte sempre de _orig/).
#  1. lingua estrangeira: inglês e espanhol vêm como números repetidos (1ª ocorrência = inglês, 2ª = espanhol): marca idioma e ids -ING/-ESP
#  2. o extrator deixa depois da última alternativa de uma questão: cabeçalho de área ("MATEMÁTICA (QUESTÕES 22 – 30)"), "GABARITO RASCUNHO",
#     números de página e o TEXTO-BASE das questões seguintes (com "Instruções: leia ... questões X a Y"). Este script limpa o ruído,
#     monta o texto-base de verdade (textos_base.json), liga às questões X..Y (do mesmo idioma) e tira o texto da questão de origem.
#  3. imagens soltas depois da última alternativa (peças da figura da questão) vão para o fim do enunciado se todas as alternativas têm texto
import sys,os,re,json,copy,shutil,glob,subprocess
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica","/home/user/extracaoquestoes/ferramentas_nuvem/enem",os.path.dirname(os.path.abspath(__file__))]
R="/home/user/extracaoquestoes"
LO=46
LANG={"P8799":(23,30)}  # demais: 46-50
NOISE=re.compile(r"^\W*(?:\*\*)?(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–()0-9A]+\(QUEST[ÕO]ES[^*]*|(?:LINGUAGENS|CIÊNCIAS|MATEMÁTICA E|MATEMÁTICA)[^*\n]*TECNOLOGIAS[^*\n]*|GABARITO RASCUNHO|ATENÇÃO!|ESTA PÁGINA[^*]*|NÃO CONTIVER[^*]*|COORDENADORIA[^*]*|\d+(?: \d+)*)(?:\*\*)?\W*$")
START=re.compile(r"^\*{0,2}(INSTRU|Instru|PASSAGE|TEXTO|Texto|Poema|Fragmento|Lira|LÍNGUA ESTRANGEIRA|LINGUAGENS|CIÊNCIAS|GABARITO|ATENÇÃO|[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–]+\(QUEST)")
INSTR=re.compile(r"INSTRU|Instru")
IMG=re.compile(r"^\s*(\{\{img:\d+\}\}\s*)+$")
ES=lambda a:"**INSTRUCCIONES**: Lea el texto con atención y marque la alternativa correcta para las cuestiones "+a+"\n\n"
EN=lambda a,b:"**INSTRUCTIONS:** Read Passage %d carefully, and then answer questions %s.\n\n"%(a,b)
BANNER={"P8799-T1":([1],EN(1,"23 through 25"),""),"P8803-T1":([1],"","**PASSAGE 1**\n\n**AMERICAN INDIAN CODE TALKERS**"),
 "P8805-T1":([1],"","**PASSAGE 1**\n\n**EXCHANGE PROGRAMS IN BRAZIL**"),"P8805-T3":([1],ES("46 a 48"),""),"P8805-T4":([1],ES("49 e 50"),""),
 "P8809-T1":([1],EN(1,"46 through 48")+"**PASSAGE 1**\n\n",""),"P8809-T3":([1],ES("46 a 48"),""),"P8809-T4":([1],ES("49 e 50"),""),
 "P8811-T3":([1],"","**PASSAGE 1**"),"P8811-T5":([1],"",""),"P8813-T2":([1],EN(1,"46 through 48")+"**PASSAGE 1**\n\n",""),
 "P8813-T4":([1],ES("46 e 47"),""),"P8813-T6":([1],"","")}
def pasta(pid): return glob.glob(f"{R}/_banco/questoes/UFLA/*/{pid}")[0]
def tail(q):
    last=q["alternativas"][-1]["texto"] if q["alternativas"] else ""
    last=re.sub(r"[ \t]+(?=\*\*(?:INSTRU|Instru|LÍNGUA ESTRANGEIRA|PASSAGE|TEXTO|GABARITO|[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–]+\(QUEST))",r"\n\n",last)
    ps=last.split("\n\n"); k=next((i for i in range(1,len(ps)) if START.match(ps[i]) or (q["numero"]==LO-1 and (ps[i].startswith("**") or IMG.match(ps[i])))),None)
    inalt="\n\n".join(ps if k is None else ps[:k]); tl=[] if k is None else ps[k:]
    return inalt,tl+[p for p in (q.get("apos_alternativas") or "").split("\n\n") if p.strip()]
def faixa(txt):
    m=re.search(r"(?:quest(?:ões|ão|ions?)|cuesti\w+|pregunt\w+)\s*\**(\d+)\**(?:\s*(?:a|e|à|and|through|y)\s*\**(\d+))?",txt,re.I)
    return (int(m.group(1)),int(m.group(2) or m.group(1))) if m else None
def renum(q,ids_out):   # tira imagens ids_out do q e renumera as demais (texto, fontes e alternativas)
    keep=[i for i in q["imagens"] if i["id"] not in ids_out]; mp={i["id"]:k for k,i in enumerate(keep,1)}
    sub=lambda t:re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%mp[int(m.group(1))] if int(m.group(1)) in mp else m.group(0),t or "")
    q["enunciado"]=sub(q["enunciado"])
    for a in q["alternativas"]: a["texto"]=sub(a["texto"])
    q["apos_alternativas"]=sub(q.get("apos_alternativas"))
    for i in keep: i["id"]=mp[i["id"]]
    q["imagens"]=keep
def main(pid):
    d=pasta(pid); os.makedirs(d+"/_orig",exist_ok=True)
    for f in ("questoes.json","textos_base.json"):
        if not os.path.exists(f"{d}/_orig/{f}"): shutil.copy(f"{d}/{f}",f"{d}/_orig/{f}")
    Q=json.load(open(d+"/_orig/questoes.json")); T=[t for t in json.load(open(d+"/_orig/textos_base.json")) if t.get("_manter")]
    global LO
    for q in Q: q["textos_base_ids"]=[]; q["texto_base_id"]=None   # os vínculos do extrator valiam para textos-base que foram refeitos aqui
    lo,hi=LANG.get(pid,(46,50)); rng=range(lo,hi+1); LO=lo
    # 1. idiomas
    seen={}
    for q in Q:
        n=q["numero"]
        if n in rng:
            seen[n]=seen.get(n,0)+1; q["idioma"]="inglês" if seen[n]==1 else "espanhol"
            q["id"]=f"{pid}-Q{n:03d}-{'ING' if seen[n]==1 else 'ESP'}"
    for q in Q: q["alertas"]=[a for a in q.get("alertas",[]) if not re.search(r"não entrou em nenhuma questão: “[^”]*QUEST[ÕO]ES",a)]   # cabeçalho de área
    # 00. inglês e espanhol têm números repetidos e o extrator gravou as imagens com o MESMO nome (a 2ª sobrescreve a 1ª): refaz do PDF pela página e caixa
    from catalogo import CAT
    pdf=next(p for p in (f"{R}/_ocr/{pid}.pdf",f"{R}/_norm/{pid}.pdf",R+"/"+CAT[pid]["caminho"]) if os.path.exists(p))
    for q in Q:
        if q["numero"] in rng:
            for im in q["imagens"]:
                b=im["bbox"]; nome=f"img/L_{q['id']}_{im['id']}.png"; k=150/72
                subprocess.run(["pdftoppm","-r","150","-f",str(im["pagina"]),"-l",str(im["pagina"]),"-x",str(int((b[0]-1)*k)),"-y",str(int((b[1]-1)*k)),"-W",str(int((b[2]-b[0]+2)*k)),"-H",str(int((b[3]-b[1]+2)*k)),"-singlefile","-png",pdf,f"{d}/{nome[:-4]}"],check=True)
                im["arquivo"]=nome
    # 0. a faixa vertical "Página N" da margem direita sai como imagem (altura ~711, largura < 220): tira de todas as questões
    from PIL import Image
    for q in Q:
        lado={i["id"] for i in q["imagens"] if ((i["bbox"][2]-i["bbox"][0])<=50 and (i["bbox"][3]-i["bbox"][1])>=100)}
        if lado:
            for k in ("enunciado","apos_alternativas"): q[k]=re.sub(r"\{\{img:(%s)\}\}"%"|".join(map(str,lado)),"",q.get(k) or "")
            for a in q["alternativas"]: a["texto"]=re.sub(r"\{\{img:(%s)\}\}"%"|".join(map(str,lado)),"",a["texto"]).strip()
            renum(q,lado)
    por={(q["numero"],q.get("idioma")):q for q in Q}
    # 1b. imagem solta depois do texto da última alternativa (alternativas todas em texto) = figura da PRÓXIMA questão (tirinha, charge): vai para o começo do enunciado dela
    for si,q in enumerate(Q[:-1]):
        if not q["alternativas"]: continue
        ps=q["alternativas"][-1]["texto"].split("\n\n")
        k=len(ps)
        while k>1 and IMG.match(ps[k-1]): k-=1
        if k==len(ps) or k==0 or not all(re.sub(r"\{\{img:\d+\}\}|\s","",a["texto"]) for a in q["alternativas"][:-1]) or q["numero"]==LO-1 or any(START.match(p) for p in ps[1:]) or q["id"] in ("P8805-Q025","P8799-Q002","P8799-Q007","P8813-Q010"): continue
        imgs=[int(x) for p in ps[k:] for x in re.findall(r"\{\{img:(\d+)\}\}",p)]
        if q.get("idioma")!=Q[si+1].get("idioma"): continue
        nx=Q[si+1]; mov=[copy.deepcopy(i) for i in q["imagens"] if i["id"] in imgs]; base=len(nx["imagens"])
        for j,i in enumerate(mov,1): i["id"]=base+j
        print("   IMG-PROX",q["id"],imgs,"->",nx["id"],"|",nx["enunciado"][:60].replace("\n"," "))
        q["alternativas"][-1]["texto"]="\n\n".join(ps[:k]); nx["imagens"]=nx["imagens"]+mov
        nx["enunciado"]=("\n\n".join("{{img:%d}}"%(base+j) for j in range(1,len(mov)+1))+"\n\n"+nx["enunciado"]).strip(); renum(q,set(imgs))
    # 2. caudas -> textos-base
    bases=[]; fontes_src=[]
    for si,q in enumerate(Q):
        inalt,tl=tail(q)
        if not q["alternativas"] or (not tl and inalt==q["alternativas"][-1]["texto"]): continue
        esp_marker=any(re.search(r"ESPANHOL",b) and NOISE.match(b) for b in tl)
        cut=next((i for i,b in enumerate(tl) if re.match(r"^\*\*REDAÇÃO",b)),len(tl))   # instruções/coletânea da redação: fora
        B=[b for b in tl[:cut] if not NOISE.match(b) and b.strip()]
        q["alternativas"][-1]["texto"]=inalt; q["apos_alternativas"]=""
        q["alertas"]=[a for a in q.get("alertas",[]) if "depois das alternativas" not in a]
        corpo=[b for b in B if not IMG.match(b)]
        if any(re.search(r"GABARITO RASCUNHO|ATENÇÃO!",b) for b in tl):   # página do rascunho do gabarito: imagens (logo etc.) saem
            rid={int(x) for b in B for x in re.findall(r"\{\{img:(\d+)\}\}",b)}; renum(q,rid); continue
        if not corpo:   # so imagens soltas: pecas da figura da questao (ou alternativa-imagem)
            imgs=[int(x) for b in B for x in re.findall(r"\{\{img:(\d+)\}\}",b)]
            if imgs and esp_marker: renum(q,set(imgs))          # cabeçalho desenhado da seção de espanhol: sai
            elif imgs and all(re.sub(r"\{\{img:\d+\}\}|\s","",a["texto"]) for a in q["alternativas"]):   # figura da PRÓXIMA questão (ficou depois da última alternativa): passa para o começo do enunciado dela
                nx=Q[si+1]; mov=[copy.deepcopy(i) for i in q["imagens"] if i["id"] in imgs]; base=len(nx["imagens"])
                for k,i in enumerate(mov,1): i["id"]=base+k
                nx["imagens"]=nx["imagens"]+mov; nx["enunciado"]=("\n\n".join("{{img:%d}}"%(base+k) for k in range(1,len(mov)+1))+"\n\n"+nx["enunciado"]).strip()
                renum(q,set(imgs))
            elif imgs: q["alternativas"][-1]["texto"]=(inalt.rstrip()+"\n\n"+"\n\n".join("{{img:%d}}"%i for i in imgs)).strip()
            continue
        if len(corpo)==1 and INSTR.search(corpo[0][:40]): continue   # só o cabeçalho: o texto-base foi refeito à mão (P8803)
        bases.append({"src":si,"q":q,"esp":esp_marker,"blocks":B})
    if pid=="P8803":   # espanhol 46-50 transcrito do PDF (o extrator não achou)
        import espanhol_p8803 as E
        i50=max(i for i,x in enumerate(Q) if x["numero"]==50 and x.get("idioma")=="inglês"); novas=[]
        for n,(en,al) in E.Q.items():
            r=copy.deepcopy(next(x for x in Q if x["numero"]==n and x.get("idioma")=="inglês"))
            r.update(id=f"{pid}-Q{n:03d}-ESP",idioma="espanhol",enunciado=en,alternativas=[{"letra":"ABCD"[k],"texto":t} for k,t in enumerate(al)],apos_alternativas="",imagens=[],fontes=[],alertas=[],gabarito=None,anulada=False,textos_base_ids=[],texto_base_id=None,status_revisao="revisar")
            r.pop("caixas",None); r.pop("recortes",None); novas.append(r)
        Q[i50+1:i50+1]=novas
        T.append({"id":f"{pid}-TS1","texto":E.BASE,"fontes":[],"imagens":[],"alertas":[],"paginas":[22],"faixa_questoes":[46,47],"questoes":[f"{pid}-Q046-ESP",f"{pid}-Q047-ESP"],"recortes":[]})
    if pid=="P8803":   # português 51-57: o extrator juntou tudo num texto-base só (com o espanhol); refeito a partir do PDF
        o=json.load(open(d+"/_orig/textos_base.json")); t2=o[1]["texto"]; r=t2[t2.find("**INSTRUÇÕES**: Leia o Texto 1"):]
        r=re.sub(r"\{\{img:2\}\}\s*","",r).replace("{{fonte:5}}","{{fonte:1}}").replace("{{fonte:6}}","{{fonte:2}}")
        T.append({"id":f"{pid}-TP1","texto":r.strip(),"fontes":[o[1]["fontes"][4],o[1]["fontes"][5]],"imagens":[],"alertas":[],"paginas":[27,28],"faixa_questoes":[51,54],"questoes":[f"{pid}-Q{n:03d}" for n in (51,52,53,54)],"recortes":[]})
        txt=("**INSTRUÇÕES**: Leia o Texto 2 para responder às questões 55 a 57\n\n**TEXTO 2**\n\nO Adote um Parque, instituído por decreto, é um programa criado para atrair recursos com o objetivo de custear a conservação dos parques nacionais.\n\nEmpresas nacionais ou estrangeiras, e também indivíduos, por meio dessa iniciativa, vão contribuir concretamente com a proteção ambiental do Brasil. Ao adotar uma Unidade de Conservação (UC), os interessados serão reconhecidos como parceiros do meio ambiente e celebrarão Termo de Doação com o Instituto Chico Mendes de Conservação da Biodiversidade (ICMBio).\n\nA expectativa é que a adoção seja de R$ 50 ou € 10 por hectare ao ano. A área dessas UCs varia entre 2.574 e 3.865.172 hectares, permitindo diferentes níveis de investimento. O programa tem o potencial de canalizar R$ 3,2 bilhões ao ano, diretamente às Unidades de Conservação.\n\nNo modelo do programa, os recursos são investidos pelo adotante em serviços como monitoramento, proteção, prevenção e combate a incêndios florestais, prevenção e combate ao desmatamento ilegal e recuperação de áreas degradadas.\n\nAs doações são enviadas pelo doador diretamente às Unidades de Conservação, gerando transparência total e a garantia de que os serviços e produtos doados chegarão ao território.\n\n{{fonte:1}}")
        T.append({"id":f"{pid}-TP2","texto":txt,"fontes":[o[2]["fontes"][0]],"imagens":[],"alertas":[],"paginas":[28,29],"faixa_questoes":[55,57],"questoes":[f"{pid}-Q{n:03d}" for n in (55,56,57)],"recortes":[]})
    if pid=="P8803":
        o4=o[3]["texto"]; corpo4=o4.split("\n\n",1)[1].replace("{{fonte:1}}","").strip()
        T.append({"id":f"{pid}-TP3","texto":"**INSTRUÇÕES**: Leia as liras abaixo, extraídas da primeira parte do livro Marília de Dirceu, de Tomás Antônio Gonzaga, para responder à questão 60\n\n"+corpo4+"\n\n{{fonte:1}}","fontes":[o[3]["fontes"][0]],"imagens":[],"alertas":[],"paginas":[30,31],"faixa_questoes":[60,60],"questoes":[f"{pid}-Q060"],"recortes":[]})
    # P8799 Q2: o infográfico + tabela das questões 3 e 4 ficaram colados na alternativa D (sem cabeçalho reconhecível): monta o texto-base à mão
    if pid=="P8799":
        q2=next(x for x in Q if x["numero"]==2); ps=q2["alternativas"][-1]["texto"].split("\n\n")
        q2["alternativas"][-1]["texto"]=ps[0]; fo=q2["fontes"][0]
        q2["enunciado"]=re.sub(r"\s*\{\{fonte:1\}\}","",q2["enunciado"]); q2["fontes"]=[]
        mov=[copy.deepcopy(i) for i in q2["imagens"] if i["id"] in (2,3)]
        for k,i in enumerate(mov,1): i["id"]=k
        txt="**INSTRUÇÕES: Utilize o infográfico e a tabela a seguir para responder às questões 3 e 4**\n\n{{img:1}}\n\n"+ps[1]+"\n\n"+fo+"\n\n"+ps[2]+"\n\n{{img:2}}"
        ids=[x["id"] for x in Q if x["numero"] in (3,4)]
        T.append({"id":f"{pid}-TX1","texto":txt,"fontes":[],"imagens":mov,"alertas":[],"paginas":q2["paginas"],"faixa_questoes":[3,4],"questoes":ids,"recortes":[]})
        renum(q2,{2,3})
    Qn=[]; 
    for k,b in enumerate(bases,1):
        q=b["q"]; B=b["blocks"]; n=q["numero"]; idi=q.get("idioma")
        ins=next((x for x in B if INSTR.search(x[:40])),None); fx=faixa(ins) if ins else None
        if b["esp"]: idi="espanhol"
        elif ins and re.search(r"INSTRUCCIONES",ins): idi="espanhol"
        elif ins and re.search(r"INSTRUCTIONS",ins): idi="inglês"
        elif ins: idi=None
        elif q.get("idioma")=="inglês" and n==hi: idi="espanhol"; b["esp"]=True      # fim do inglês, sem cabeçalho: texto-base do espanhol
        elif n==lo-1: idi="inglês"                                                   # depois da última questão antes da língua estrangeira
        elif n in rng: idi=q.get("idioma")
        else: idi=None
        if fx is None:
            lo_=(lo if b["esp"] else n+1)
            if idi:
                # fim da faixa: proximo texto-base do mesmo idioma (a origem dele) ou questao cujo enunciado ja traz o seu proprio TEXTO
                srcs=sorted(x["q"]["numero"] for x in bases if x["src"]>b["src"] and x["q"].get("idioma")==("espanhol" if idi=="espanhol" else "inglês") and x["q"]["numero"]>=lo_)
                emb=[x["numero"] for x in Q if x.get("idioma")==idi and x["numero"]>lo_ and re.match(r"\*\*TEXTO",x["enunciado"].lstrip())]
                fim=min([v for v in srcs+[e-1 for e in emb] if v>=lo_]+[hi])
                fx=(lo_,fim)
            else: fx=(lo_,lo_)
        ids=[x["id"] for x in Q if fx[0]<=x["numero"]<=fx[1] and x.get("idioma")==idi]
        b.update(fx=fx,idi=idi,ids=ids,tid=f"{pid}-T{k}")
    # imagens dos blocos e montagem
    for b in bases:
        q=b["q"]; txt="\n\n".join(b["blocks"]); ids=sorted({int(x) for x in re.findall(r"\{\{img:(\d+)\}\}",txt)})
        mov=[i for i in q["imagens"] if i["id"] in ids]; mp={i["id"]:k for k,i in enumerate(mov,1)}
        new=[]; 
        for i in mov: j=copy.deepcopy(i); j["id"]=mp[i["id"]]; new.append(j)
        txt=re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%mp[int(m.group(1))] if int(m.group(1)) in mp else m.group(0),txt)
        # fontes {{fonte:N}} ficam na questao
        T.append({"id":b["tid"],"texto":txt,"fontes":[],"imagens":new,"alertas":[],"paginas":q["paginas"],"faixa_questoes":list(b["fx"]),"questoes":b["ids"],"recortes":[]})
        b["mov"]=set(ids)
    for b in bases: renum(b["q"],b["mov"])
    for t in T:
        for qid in t["questoes"]:
            x=next(y for y in Q if y["id"]==qid); x["textos_base_ids"]=(x.get("textos_base_ids") or [])+[t["id"]]; x["texto_base_id"]=x["textos_base_ids"][0]
    # 4. imagens de cabeçalho dos textos-base (título/instrução desenhados): trocadas pelo texto lido no recorte da página
    for t in T:
        sp=BANNER.get(t["id"])
        if not sp: continue
        drop,pre,sub=sp; keep=[i for i in t["imagens"] if i["id"] not in drop]; mp={i["id"]:k for k,i in enumerate(keep,1)}
        txt=t["texto"]
        for n in drop: txt=re.sub(r"\{\{img:%d\}\}"%n,lambda m:sub if (sub and n==drop[0]) else "",txt)
        txt=re.sub(r"\{\{img:(\d+)\}\}",lambda m:"{{img:%d}}"%mp[int(m.group(1))],txt)
        t["texto"]=(pre+re.sub(r"\n{3,}","\n\n",txt)).strip(); 
        for i in keep: i["id"]=mp[i["id"]]
        t["imagens"]=keep
    if pid=="P8813":   # texto-base das questões 31 e 32 (El Niño): a legenda "Fonte" fica logo depois da imagem (mapa + instrução), antes do TEXTO 2
        t=next(x for x in T if x["texto"].startswith("Fonte**:**"))
        t["texto"]=t["texto"].replace("Fonte**:** https://www.todamateria.com.br/el-nino/\n\n{{img:1}}\n\n","{{img:1}}\n\n**Fonte:** https://www.todamateria.com.br/el-nino/\n\n")+"\n\n**Fonte:** https://www.todamateria.com.br/el-nino/ (Adaptado)"
        t["faixa_questoes"]=[31,32]; t["questoes"]=["P8813-Q031","P8813-Q032"]
        x=next(y for y in Q if y["id"]=="P8813-Q032"); x["textos_base_ids"]=[t["id"]]; x["texto_base_id"]=t["id"]
    if pid=="P8809":   # o verbete (imagem) vale para as questões 53 e 54
        q53=next(y for y in Q if y["numero"]==53); q54=next(y for y in Q if y["numero"]==54)
        if not q54["imagens"] and q53["imagens"]:
            im=copy.deepcopy(q53["imagens"][0]); im["id"]=1; q54["imagens"]=[im]; q54["enunciado"]="{{img:1}}\n\n"+q54["enunciado"]
    json.dump(Q,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(T,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    print("==",pid,len(Q))
    for t in T: print("  ",t["id"],t["faixa_questoes"],"idioma:",[next(y for y in Q if y["id"]==i).get("idioma") for i in t["questoes"][:1]],t["questoes"][:1],"imgs",len(t["imagens"]),repr(t["texto"][:70]))
if __name__=="__main__":
    for p in (sys.argv[1:] or ["P8800","P8803","P8805","P8809","P8811","P8813","P8799"]): main(p)

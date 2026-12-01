import json,glob,os,re
R="/home/user/extracaoquestoes"; CF=R+"/ferramentas_nuvem/fabrica/correcoes/ufjf.json"
def prova(pid):
    qf=glob.glob(R+f"/_banco/questoes/UFJF/*/{pid}/questoes.json")[0]; qs=json.load(open(qf))
    return qf,qs,{x["numero"]:x for x in qs}
def salva(qf,qs): json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1)
def motivo(pid,n,txt):
    C=json.load(open(CF)); C[f"{pid}-Q{n:03d}"]={"motivo":txt}; json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1)
def texto_base(pid,sufixo,texto,faixa,paginas=None,imagens=None):
    qf,qs,por=prova(pid); D=os.path.dirname(qf); tf=D+"/textos_base.json"
    tbs=json.load(open(tf)) if os.path.exists(tf) else []; tid=f"{pid}-{sufixo}"
    if any(t["id"]==tid for t in tbs): return
    ids=[x["id"] for x in qs if faixa[0]<=x["numero"]<=faixa[1]]
    tbs.append({"id":tid,"texto":texto,"fontes":[],"imagens":imagens or [],"alertas":[],"paginas":paginas or [],"faixa_questoes":list(faixa),"questoes":ids,"recortes":[]})
    for x in qs:
        if x["id"] in ids: x["textos_base_ids"]=(x.get("textos_base_ids") or [])+[tid]; x["texto_base_id"]=x.get("texto_base_id") or tid
    json.dump(tbs,open(tf,"w"),ensure_ascii=False,indent=1); salva(qf,qs)
import subprocess
def poema(pid,pagina,ini,fim):
    """linhas do PDF (layout) da pagina entre a linha que casa 'ini' (inclusive) e a que casa 'fim' (exclusive); estrofes por linha em branco; quebra '  \\n'."""
    t=subprocess.run(["pdftotext","-layout","-f",str(pagina),"-l",str(pagina+1),R+"/_norm/"+pid+".pdf","-"],capture_output=True,text=True).stdout.split("\n")
    i=next(k for k,l in enumerate(t) if re.search(ini,l)); j=next(k for k,l in enumerate(t) if k>i and re.search(fim,l))
    est=[[]]
    for l in t[i:j]:
        if l.strip(): est[-1].append(l.strip())
        elif est[-1]: est.append([])
    return "\n\n".join("  \n".join(e) for e in est if e)
def prosa(pid,pagina,ini,fim,incl_fim=True,lim=0.8):
    """texto corrido (linhas do PDF em layout) da pagina `pagina`(+1) entre a linha que casa ini e a que casa fim; paragrafo novo quando a linha anterior e curta."""
    t=subprocess.run(["pdftotext","-layout","-f",str(pagina),"-l",str(pagina+1),R+"/_norm/"+pid+".pdf","-"],capture_output=True,text=True).stdout.split("\n")
    t=[l.rstrip() for l in t if l.strip() and not re.match(r"\s*(PRÓ-REITORIA|COORDENAÇÃO GERAL|PISM 20|Página \d+ de|QUESTÕES OBJETIVAS)",l)]
    i=next(k for k,l in enumerate(t) if re.search(ini,l)); j=next(k for k,l in enumerate(t) if k>=i and re.search(fim,l))
    L=[l.strip() for l in t[i:j+(1 if incl_fim else 0)]]; mx=max(len(l) for l in L); out=[L[0]]
    for l in L[1:]:
        if len(out[-1].split("\n")[-1])<lim*mx or re.match(r"[-–] |\(?Fonte",l): out.append(l)
        else: out[-1]+=" "+l
    return "\n\n".join(out)
def recorte_tb(pid,pagina,ini,fim,sufixo):
    """recorta da pagina (1-based) a faixa entre o texto 'ini' (topo) e 'fim' (base, inclusive) e devolve a lista 'imagens' do texto-base."""
    import fitz,warnings; warnings.filterwarnings("ignore")
    pg=fitz.open(R+"/_norm/"+pid+".pdf")[pagina-1]; a=pg.search_for(ini)[0]; b=pg.search_for(fim)[0]
    r=fitz.Rect(20,a.y0-3,pg.rect.width-20,b.y1+4); D=os.path.dirname(prova(pid)[0]); os.makedirs(D+"/img",exist_ok=True)
    pg.get_pixmap(clip=r,dpi=150).save(D+f"/img/T{sufixo}_img1.png"); return [{"id":1,"arquivo":f"img/T{sufixo}_img1.png","pagina":pagina,"bbox":[round(x,1) for x in (r.x0,r.y0,r.x1,r.y1)]}]
def tb_recortes(pid,suf,titulo,cortes,faixa,extra=""):
    """texto-base feito de recortes de pagina. cortes = [(pagina,y0,y1),...]; usa segmenta.recorta."""
    from segmenta import recorta
    imgs=[]; corpo=[]
    for k,(pg,y0,y1) in enumerate(cortes,1):
        r=recorta(pid,{"pag":pg,"y0":y0,"y1":y1},f"T{suf}_img{k}"); r["id"]=k; imgs.append(r); corpo.append("{{img:%d}}"%k)
    texto_base(pid,suf,(f"**{titulo}**\n\n" if titulo else "")+"\n\n".join(corpo)+(("\n\n"+extra) if extra else ""),faixa,sorted({c[0] for c in cortes}),imgs)
def limpa_q(pid,nums,fontes=True):
    qf,qs,por=prova(pid)
    for n in nums:
        q=por[n]; q["apos_alternativas"]=""
        if fontes: q["fontes"]=[]; q["enunciado"]=re.sub(r"\{\{fonte:\d+\}\}\n*","",q["enunciado"])
    salva(qf,qs)

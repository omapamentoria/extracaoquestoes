# UEMA: o extrator pegou so uma versao de idioma (inglês) e misturou os textos-base. Aqui os blocos de Língua Inglesa e Língua Espanhola
# sao refeitos a partir do texto do PDF (parse_lingua.py): questoes <PID>-Q0NN-ING / -ESP, textos-base e figuras. Idempotente. Rodar ANTES do roda_lote.
import json,re,copy,os,subprocess,glob,sys
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_uema"]
from parse_lingua import parse,paragrafa,PAG
from PIL import Image
R="/home/user/extracaoquestoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
FAIXA={'P8462':(9,12),'P8464':(9,12),'P8466':(9,12),'P8468':(16,20),'P8470':(9,12),'P8472':(16,20)}
# (lang,num,onde) -> [(pagina, ordinal da imagem na pagina)]; onde = stmt | tb | alt:A..E
IMG={
 'P8462':{('espanhol',12,'stmt'):[(10,0)]},
 'P8464':{('espanhol',12,'stmt'):[(10,0)]},
 'P8466':{('inglês',9,'stmt'):[(5,0)],('inglês',10,'stmt'):[(6,0)],('inglês',11,'stmt'):[(8,0)],('inglês',12,'stmt'):[(9,0)],
          **{('inglês',10,'alt:'+L):[(7,i)] for L,i in zip('ABCDE',(0,4,1,2,3))},**{('inglês',12,'alt:'+L):[(10,i)] for L,i in zip('ABCDE',(2,1,0,3,4))}},   # ordem de desenho no PDF != ordem a-e (conferido olhando a página)
 'P8468':{('inglês',16,'tb'):[(10,0)],('inglês',17,'tb'):[(11,0)]},
 'P8470':{('inglês',9,'tb'):[(7,2),(7,3)],('espanhol',11,'tb'):[(11,1)]},
 'P8472':{},
}
TB_DO_STMT={('P8470','espanhol',9):1}   # a questao 9 em espanhol traz o texto no proprio bloco: as ultimas N paragrafos sao o enunciado
DROP=re.compile(r"^(\d+\s+)?(EAD )?UEMA$|^Texto para la cuesti\w+\.?\s*\d*\.?$")
FONTE=re.compile(r"^(https?://|www\.|Refer[êe]ncia Bibliogr|Dispon[íi]vel|Fonte:|Accessed|Acesso|Martin, Ivan|MALLOTE|OLIVEIRA|BENEDETTI|SHACKLETON|Davi G\.|Lazarillo de Tormes Edici|Outside Magazine|Cort[áa]zar, J|Mario Vargas)|https?://\S+$")
def es_fonte(p): return len(p)<420 and bool(FONTE.search(p))
def pag_imgs(pid,pagina):
    f=R+"/"+CAT[pid]["caminho"]
    out=subprocess.run(["pdfimages","-list","-f",str(pagina),"-l",str(pagina),f],capture_output=True,text=True).stdout.splitlines()[2:]
    return [(int(l.split()[1]),l.split()[2]) for l in out]
def extrai(pid,pagina,ordinal,nome,D):
    lst=pag_imgs(pid,pagina); ims=[(n,i) for i,(n,t) in enumerate(lst) if t=="image"]
    n,i=ims[ordinal]; sm=lst[i+1][0] if i+1<len(lst) and lst[i+1][1]=="smask" else None
    tmp=f"/tmp/uema_img_{pid}_{pagina}"; os.makedirs(tmp,exist_ok=True)
    subprocess.run(["pdfimages","-png","-f",str(pagina),"-l",str(pagina),R+"/"+CAT[pid]["caminho"],tmp+"/x"],check=True)
    base=sorted(glob.glob(tmp+"/x-*.png"))
    im=Image.open(f"{tmp}/x-{n:03d}.png").convert("RGB")
    if sm is not None:
        a=Image.open(f"{tmp}/x-{sm:03d}.png").convert("L"); im=im.convert("RGBA"); im.putalpha(a)
        bg=Image.new("RGB",im.size,"white"); bg.paste(im,mask=im.split()[3]); im=bg   # fundo branco (a figura original e sobre pagina branca)
    os.makedirs(D+"/img",exist_ok=True); im.save(f"{D}/img/{nome}.png"); return {"arquivo":f"img/{nome}.png","pagina":pagina,"bbox":None}
def negrito(ps):
    out=[]; titulo=False
    for p in ps:
        if re.match(r"^(TEXT|TEXTO)( [IV]+)?:?$",p.strip()): out.append("**"+p+"**"); titulo=True; continue
        if titulo and len(p)<90 and not p.endswith((".",":",",")) : out.append("**"+p+"**"); titulo=False; continue
        titulo=False; out.append(p)
    return out
def monta_texto(ps,imgs_n,pid_img_pos):
    """ps: paragrafos; separa fontes (viram {{fonte:k}} no lugar) e poe {{img:k}} antes da 1a fonte (ou no fim)"""
    fontes=[]; out=[]; 
    for p in ps:
        if es_fonte(p): fontes.append(p); out.append("{{fonte:%d}}"%len(fontes))
        else: out.append(p)
    if imgs_n:
        marc="\n\n".join("{{img:%d}}"%k for k in range(1,imgs_n+1))
        j=next((k for k,p in enumerate(out) if p.startswith("{{fonte:")),None)
        if j is None: j=pid_img_pos if pid_img_pos is not None else len(out)
        out.insert(j,marc)
    return "\n\n".join(out),fontes
def run(pid):
    c=CAT[pid]; D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"
    qs=json.load(open(D+"/questoes.json")); tbs=json.load(open(D+"/textos_base.json")) if os.path.exists(D+"/textos_base.json") else []
    if any(q["id"].endswith(("-ING","-ESP")) for q in qs): return pid+" já feito"
    a,b=FAIXA[pid]
    velhas=[q for q in qs if a<=q["numero"]<=b and not q.get("idioma")]; assert velhas,pid
    ids_velhas={q["id"] for q in velhas}
    rem={t["id"] for t in tbs if set(t.get("questoes") or [])&ids_velhas}
    tbs=[t for t in tbs if t["id"] not in rem]
    for q in qs:
        q["textos_base_ids"]=[x for x in (q.get("textos_base_ids") or []) if x not in rem]; q["texto_base_id"]=q["textos_base_ids"][0] if q["textos_base_ids"] else None
    qs=[q for q in qs if q["id"] not in ids_velhas]
    modelo={q["numero"]:q for q in velhas}; mod0=velhas[0]
    P=parse(pid); pa,pb=PAG[pid]; prox=max([int(t["id"].split("-T")[1]) for t in tbs]+[0])+1; prox=max(prox,50)
    novas=[]; tb_atual={}   # lang -> id do ultimo tb (para cobrir as seguintes)
    for item in P:
        lang,num=item["lang"],item["num"]; suf={"inglês":"-ING","espanhol":"-ESP"}[lang]
        pre=[p for p in paragrafa(item["pre"]) if not DROP.match(p)]; stm=[p for p in paragrafa(item["stmt"]) if not DROP.match(p)]
        cfg=IMG.get(pid,{}); n_tb=TB_DO_STMT.get((pid,lang,num))
        if n_tb: pre=pre+stm[:-n_tb]; stm=stm[-n_tb:]
        tbimgs=cfg.get((lang,num,"tb"),[]); stimgs=cfg.get((lang,num,"stmt"),[])
        so_fonte=bool(pre) and all(es_fonte(p) for p in pre)
        eh_tb=bool(pre) and (sum(len(p) for p in pre)>=100 or (tbimgs and so_fonte) or bool(tbimgs))
        tid=None
        if eh_tb:
            ims=[extrai(pid,pg,k,f"L{num:02d}{suf}_tb{i+1}",D) for i,(pg,k) in enumerate(tbimgs)]
            for i,m in enumerate(ims,1): m["id"]=i
            texto,fontes=monta_texto(negrito(pre),len(ims),None)
            tid=f"{pid}-T{prox}"; prox+=1
            tbs.append({"id":tid,"texto":texto,"fontes":fontes,"imagens":ims,"alertas":[],"paginas":[pa,pb],"caixas":{},"faixa_questoes":[num,num],"questoes":[],"recortes":[],"_lang":lang})
            tb_atual[lang]=tid
        else: stm=pre+stm
        # enunciado
        ims=[extrai(pid,pg,k,f"Q{num:03d}{suf}_img{i+1}",D) for i,(pg,k) in enumerate(stimgs)]
        for i,m in enumerate(ims,1): m["id"]=i
        n0=len(ims); alts={}
        for L in "ABCDE":
            al=cfg.get((lang,num,"alt:"+L))
            if al:
                m=extrai(pid,al[0][0],al[0][1],f"Q{num:03d}{suf}_alt{L}",D); ims.append(m); m["id"]=len(ims); alts[L]="{{img:%d}}"%m["id"]
        enun,fontes=monta_texto(stm,n0,1)
        q=copy.deepcopy(modelo.get(num,mod0)); 
        q.update(id=f"{pid}-Q{num:03d}{suf}",idioma=lang,numero=num,enunciado=enun,fontes=fontes,imagens=ims,apos_alternativas="",gabarito=None,anulada=False,
                 alertas=[],status_revisao="idioma refeito do texto do PDF",paginas=[pa,pb],caixas={},recortes=[],textos_base_ids=[],texto_base_id=None)
        q["alternativas"]=[{"letra":L,"texto":alts.get(L) or item["alts"][L].strip()} for L in "ABCDE"]
        novas.append(q)
    # liga textos-base: cada tb cobre os numeros do cabecalho ("questoes 09, 10 y 11"); sem numeros, ate antes do proximo tb da mesma lingua
    for lang in ("inglês","espanhol"):
        seq=[q for q in novas if q["idioma"]==lang]; nums=[q["numero"] for q in seq]
        meus=[t for t in tbs if t.get("_lang")==lang]
        for k,t in enumerate(meus):
            lo=t["faixa_questoes"][0]; prox_lo=meus[k+1]["faixa_questoes"][0] if k+1<len(meus) else max(nums)+1
            cab=[int(x) for x in re.findall(r"\d+",re.search(r"(?i)(quest\w+|cuesti\w+)([^.\n]{0,40})",t["texto"].split("\n\n")[0]).group(0))] if re.search(r"(?i)(quest\w+|cuesti\w+)\s+[\d,]",t["texto"].split("\n\n")[0]) else []
            hi=max(cab) if cab and max(cab)>=lo else prox_lo-1
            for q in seq:
                if lo<=q["numero"]<=hi: q["textos_base_ids"]=[t["id"]]; q["texto_base_id"]=t["id"]; t["questoes"].append(q["id"])
            t["faixa_questoes"]=[lo,hi]
    for t in tbs: t.pop("_lang",None)
    qs+=novas; qs.sort(key=lambda x:(x["numero"],x.get("idioma") or ""))
    json.dump(qs,open(D+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(tbs,open(D+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    return f"{pid} ok: {len(novas)} questões de idioma, {len([1 for t in tbs if int(t['id'].split('-T')[1])>=50])} textos-base novos"
if __name__=="__main__":
    for p in (sys.argv[1:] or FAIXA): print(run(p))

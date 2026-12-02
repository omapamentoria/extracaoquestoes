# UFT manhã: reconstrói as questões de ESPANHOL (17-24) pelo fluxo das colunas do PDF (o extrator pôs o texto-base em inglês nelas
# e deixou o texto espanhol em alternativas/apos de outras questões) e audita as de INGLÊS. Grava parciais/D.json.
import json,re,sys,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lang
R=lang.R; INT=R+"/_fabrica_tmp/uft"
CFG={"P9316":(7,10),"P9310":(6,11),"P9313":(7,11)}
def norm(s): return re.sub(r"[\s*_]|\\\(|\\\)","",s or "").lower()
def pasta(p): return glob.glob(f"{R}/_banco/questoes/UFT/*/{p}")[0]
out={}; audit=[]
for pid,(a,b) in CFG.items():
    secs=lang.fluxo_secoes(pid,a,b)
    I=json.load(open(f"{INT}/int_{pid}.json")); regs={r["origem_texto"]:r for r in I["novas"]}
    for idi,S in secs.items():
        qs=lang.parse(pid,idi,S)
        # grupos: pre-material vale para o intervalo citado
        grupo={}
        for n,q in sorted(qs.items()):
            if q["pre"]:
                txt=" ".join(q["pre"][:1]); m=re.search(r"(?:de|from)\s+(\d+)\s*(?:a|to|-)\s*(\d+)",txt) or re.search(r"(?:QUESTIONS?|QUESTÕES|PREGUNTAS?)\**\s+(\d+)\s*(?:a|to|e|and)\s*(\d+)",txt,re.I)
                rng=range(int(m.group(1)),int(m.group(2))+1) if m else [n]
                for k in rng: grupo[k]=n
        for n,q in sorted(qs.items()):
            suf="-ESP" if idi=="espanhol" else "-ING"; o=f"{pid}-Q{n:03d}{suf}"
            r=regs.get(o)
            if r is None: audit.append((o,"sem registro no int")); continue
            alts=[a_["texto"] for a_ in r["alternativas"]] if isinstance(r["alternativas"],list) else None
            if idi=="inglês":
                for L,t in q["alts"].items():
                    ex=next((a_["texto"] for a_ in r["alternativas"] if a_["letra"]==L),"")
                    if norm(ex)!=norm(t): audit.append((o,f"ALT {L}: extrator={ex[:60]!r} flux={t[:60]!r}"))
                if len(q["alts"])!=4: audit.append((o,"flux sem 4 alts"))
                continue
            base=qs[grupo[n]]["pre"] if n in grupo else []
            enun=q["enun"]
            out[o]={"_dados":{"base":base,"enun":enun,"alts":q["alts"],"n":n,"idioma":idi}}
json.dump(out,open("/tmp/uft/esp_dados.json","w"),ensure_ascii=False,indent=1)
print(len(out),"ESP;","auditoria ING:")
for x in audit: print(" ",x)

# ---------------------------------------------------------------- compõe as correções do espanhol
IMG={("P9316",20):"Q020-ESP_img1.png",("P9316",24):"Q024-ESP_img1.png",("P9310",20):"Q019-ESP_img1.png",("P9310",24):"Q023-ESP_img1.png",
     ("P9313",20):"Q019-ESP_img1.png",("P9313",24):"Q023-ESP_img1.png"}
def pos(ps):
    out=[]
    for p in ps:
        p=re.sub(r"\*\*(PREGUNTA \d+)\.? Fuente:\*\*",r"**\1**.\n\n**Fuente:**",p); p=re.sub(r"\*\* ([.:,])",r"**\1",p)
        p=re.sub(r"\s*(\*\*Fuente:?\*\*:?)\s*",r"\n\n\1 ",p) if not p.startswith("**Fuente") else p
        for q in p.split("\n\n"):
            q=q.strip()
            if q: out.append(q)
    m=[]
    for p in out:
        if m and (m[-1] in ("**Fuente:**","**Fuente**:") or (not re.search(r"[.:;!?”)*\]…]$",m[-1]) and p[:1].islower() and not m[-1].startswith("**"))): m[-1]=lang.junta([m[-1],p])
        else: m.append(p)
    return m
corr={}
for o,v in out.items():
    d=v["_dados"]; pid,n=o.split("-Q")[0],d["n"]; r=regs_all=None
    I=json.load(open(f"{INT}/int_{pid}.json")); r=next(x for x in I["novas"] if x["origem_texto"]==o)
    base=pos(d["base"]); en=pos(d["enun"])
    en=[re.sub(r"^\*{0,2}(PREGUNTA|QUESTÃO|QUESTAO)\s+\d+\*{0,2}\.?\s*","",e) for e in en]
    imgs=[]; paras=list(base)
    if (pid,n) in IMG:
        pasta_=pasta(pid)+"/img/"+IMG[(pid,n)]; assert os.path.exists(pasta_),pasta_
        imgs=[pasta_]; paras=paras[:1]+["{{imgx:1}}"]+paras[1:]
    st="\n\n".join(paras+en)
    alts={}
    for L,t in d["alts"].items():
        ex=next((a_["texto"] for a_ in r["alternativas"] if a_["letra"]==L),"")
        alts[L]=ex if norm(ex)==norm(t) else t
    corr[o]={"motivo":"questão de espanhol refeita pelo fluxo das colunas do PDF: o extrator pôs o texto-base em inglês e deixou o texto espanhol em outras questões; texto-base, enunciado e alternativas conferidos com a página","statement_sub":[["(?s)\\A.*\\Z",st]],
      "alternativas":alts,"remove_imagens":list(range(1,len(r["imagens_src"])+1)),"fontes":[],**({"imagens_extra":imgs} if imgs else {})}
json.dump(corr,open(os.path.dirname(os.path.abspath(__file__))+"/parciais/D.json","w"),ensure_ascii=False,indent=1)
print("D.json:",len(corr))

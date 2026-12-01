#!/usr/bin/env python3
# FAMINAS 2018 (P6147) e 2019 (P6149): o extrator (a) não achou as questões de ESPANHOL (16–20), (b) deixou o inglês sem `idioma`,
# (c) em 2019 não achou a Q9 (texto-base + enunciado depois do "09") e a pôs dentro da Q8. Aqui: idioma do inglês, espanhol e Q9
# transcritos do texto do PDF (pdftotext por coluna, lib_cols/parse). Idempotente. Rodar depois do extrator e antes do roda_lote.py.
import json,re,sys,copy,os,glob
sys.path.insert(0,os.path.dirname(__file__))
from lib_cols import fluxo
import parse
R="/home/user/extracaoquestoes"
PDF={"P6147":(None,"18","2018"),"P6149":(None,"19","2019")}
def paras(lines):
    """linhas do pdftotext -layout -> parágrafos (recuo >=3 = parágrafo novo; linha em branco no meio da frase (quebra de coluna) não separa)"""
    out=[];cur=[];pend=False
    def fecha():
        if cur: out.append(" ".join(x.strip() for x in cur)); cur.clear()
    for l in lines:
        if not l.strip():
            if cur and re.search(r"[.:;!?”\")]$",cur[-1].strip()): fecha()
            else: pend=True
            continue
        ind=len(l)-len(l.lstrip())
        if ind>=3: fecha()
        elif cur and not pend and re.search(r"[.:;!?”\")]$",cur[-1].strip()) and False: fecha()
        pend=False
        cur.append(l)
    fecha(); return out
def junta(ps):
    r=[]
    for p in ps:
        if re.fullmatch(r"\(.*\)",p) and len(p)>20: r.append("*"+p+"*")
        else: r.append(p)
    return "\n\n".join(r)
def alts(L):
    ia=[i for i,l in enumerate(L) if re.match(r"\s*\(A\)",l)][0]; a={};cur=None;fim=len(L)
    for k in range(ia,len(L)):
        l=L[k]; m=re.match(r"\s*\(([A-E])\)\s*(.*)",l)
        if m: cur=m.group(1); a[cur]=m.group(2).strip(); continue
        if not l.strip(): fim=k; break
        a[cur]+=" "+l.strip()
    return ia,a,fim
def main(pid):
    pdf,nome,ano=PDF[pid]; d=f"{R}/_banco/questoes/FAMINAS/{ano}/{pid}"; qs=json.load(open(d+"/questoes.json"))
    S=parse.segmentos(parse.carrega(nome))
    # --- inglês: idioma + sufixo no id
    for q in qs:
        if 16<=q["numero"]<=20 and not q.get("idioma"):
            q["idioma"]="inglês"; q["id"]=f"{pid}-Q{q['numero']:03d}-ING"
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1)
    ja={(q["numero"],q.get("idioma")) for q in qs}
    # --- espanhol: segmentos 16..20 depois do primeiro 20
    i20=[i for i,s in enumerate(S) if s["n"]==20][0]
    novos=[]; base_prev=None
    for k,s in enumerate(S):
        if k<=i20 or not (16<=s["n"]<=20): continue
        if s["n"]==20 and k>i20+5: break
        n=s["n"]; L=s["linhas"]; ia,a,fim=alts(L)
        # base: trailing da questão anterior (depois das alternativas) a partir do cabeçalho
        prev=S[k-1]; Lp=prev["linhas"]
        base=[]
        if prev["n"]!=n:
            try: _,_,fp=alts(Lp)
            except Exception: fp=len(Lp)
            tr=Lp[fp:]
            base=tr
        else: base=[]
        pre=L[:ia]
        enun=paras(pre)
        txtbase=[]
        # remove cabeçalhos de seção
        tb=[l for l in base if not parse.HEAD.match(l)]
        ps=paras(tb)
        if ps:
            ps[0]="**"+ps[0]+"**" if re.match(r"(?i)(lea|lee) el texto",ps[0]) else ps[0]
            # título centrado (recuo grande, curto, sem ponto final) em negrito
            txtbase=ps
        novos.append((n,s["p"],txtbase,enun,a,fim))
    # o texto-base do 1º espanhol está no fim do inglês Q20 (depois de "ESPANHOL"): refaz a partir do segmento i20
    L20=S[i20]["linhas"]; _,_,f20=alts(L20); tr=L20[f20:]
    ix=[i for i,l in enumerate(tr) if re.search(r"ESPANHOL",l)]
    base_es1=tr[ix[0]+1:] if ix else []
    # o texto-base do 1º espanhol pode ter ficado depois do marcador 20 -> está em S[i20]; senão, no fluxo antes do 1º marcador espanhol
    res=[]
    for j,(n,p,tbp,enun,a,fim) in enumerate(novos):
        if j==0: tbp=paras([l for l in base_es1 if not parse.HEAD.match(l)])
        if (n,"espanhol") in ja and not os.environ.get("REFAZ"): continue
        res.append((n,p,tbp,enun,a))
    # ---- ajustes de títulos/fontes das bases (a leitura por coluna junta o título à linha anterior)
    def fix(n,tb):
        if not tb: return tb
        t=tb[:]
        if pid=="P6147" and n==16:
            m=re.match(r"(Lee el texto y contesta de las cuestiones 16 hasta 19\.) (Tomar poca agua afecta la concentración y el estado de) (ánimo) (Provoca fatiga.*verano\.)$"," ".join(t[:3]))
            if not m:
                m=re.match(r"(Lee el texto y contesta de las cuestiones 16 hasta 19\.) (Tomar poca agua afecta la concentración y el estado de ánimo) (Provoca fatiga.*verano\.)$",re.sub(r"(estado de) (ánimo) ",r"\1 \2 "," ".join(t[:3])))
            assert m,t[:3]
            g=m.groups(); tit=" ".join(g[1:-1]); t=["**"+g[0]+"**","**"+tit+"**",g[-1]]+t[3:]
            t[-2:]=["*"+t[-2]+t[-1]+"*"]
        elif pid=="P6147" and n==20:
            t=[t[0],t[1]+" "+t[2]]; t[1]=t[1].replace(t[1][t[1].index("(JACOBI"):],"*"+t[1][t[1].index("(JACOBI"):]+"*") if "(JACOBI" in t[1] else t[1]
        elif pid=="P6149" and n==16:
            t=["**"+t[0]+"**","**"+t[1]+"**",t[2],"*"+t[3]+"*"]
        elif pid=="P6149" and n==18:
            t=[t[0],"**"+t[1]+"**",t[2]+" "+t[3],t[4],t[5],t[6],"*"+t[7]+" "+t[8]+"*"] if len(t)==9 else t
            t[2:4]=[t[2]]if False else t[2:4]
        return t
    res2=[]
    for n,p,tbp,enun,a in res:
        res2.append((n,p,fix(n,tbp),enun,a))
    res=res2
    json.dump([{"n":n,"p":p,"base":tbp,"enun":enun,"alts":a} for n,p,tbp,enun,a in res],open(f"/tmp/f/es_{pid}.json","w"),ensure_ascii=False,indent=1)
    return res

# ---------------------------------------------------------------- aplica nas questoes.json
ENUN={("P6147",16):"**Clasifica las declaraciones como V (verdaderas) o F (falsas) de acuerdo con el texto y marca la alternativa que contiene la secuencia correcta.**\n\n( ) Tanto las mujeres como los hombres deben beber 2 litros de agua por el día.  \n( ) El mate es muy bueno para deshidratación.  \n( ) Las voluntarias quedaran soñolientas y fatigadas cerca del mediodía.",
 ("P6147",18):"**En el párrafo que sigue (del texto) les falta el acento a seis palabras. ¿Cuáles son estas palabras?**\n\n*“(…) Ademas, manifestaron estar mas sensibles e – tranquilas.”* (cuarto párrafo) Alrededor de las seis de la tarde se les permitio beber agua, lo que revirtio casi todos los efectos negativos, salvo porque no recuperaron la calma y seguian sintiendose cansadas.\n\n**Señale la opción correcta:**"}
GRUPOS={"P6147":{16:16,17:16,18:16,19:16,20:20},"P6149":{16:16,17:16,18:18,19:18,20:18}}
def aplica(pid,res):
    pdf,nome,ano=PDF[pid]; d=f"{R}/_banco/questoes/FAMINAS/{ano}/{pid}"; qs=json.load(open(d+"/questoes.json"))
    bases={n:tbp for n,p,tbp,enun,a in res if tbp}
    for n,p,tbp,enun,a in res:
        if any(q["numero"]==n and q.get("idioma")=="espanhol" for q in qs): continue
        t=copy.deepcopy([q for q in qs if q["numero"]==n and q.get("idioma")=="inglês"][0])
        base=bases.get(GRUPOS[pid][n],[])
        corpo=ENUN.get((pid,n)) or "**"+" ".join(enun)+"**"
        t.update(id=f"{pid}-Q{n:03d}-ESP",idioma="espanhol",enunciado=("\n\n".join(base)+"\n\n" if base else "")+corpo,
                 alternativas=[{"letra":k,"texto":v} for k,v in sorted(a.items())],apos_alternativas="",fontes=[],imagens=[],paginas=[p],
                 texto_base_id=None,textos_base_ids=[],gabarito=None,anulada=False,alertas=["ajuste à mão: questão de espanhol transcrita do texto do PDF (o extrator não a achou)"],status_revisao="transcrita à mão",recortes=[],itens=[])
        t.pop("caixas",None); qs.append(t)
    if pid=="P6149" and not any(q["numero"]==9 for q in qs):
        S=parse.segmentos(parse.carrega(nome)); s=[x for x in S if x["n"]==9][0]; L=s["linhas"]; ia,a,fim=alts(L)
        k=[i for i,l in enumerate(L) if l.startswith("Dentre os principais")][0]
        ps=paras(L[:k]); fonte=" ".join(ps[-2:]); ps=ps[:-2]+["*"+fonte+"*"]
        stat=" ".join(paras(L[k:ia]))
        t=copy.deepcopy([q for q in qs if q["numero"]==10][0])
        t.update(id=f"{pid}-Q009",numero=9,enunciado="\n\n".join(ps)+"\n\n**"+stat+"**",alternativas=[{"letra":k_,"texto":v} for k_,v in sorted(a.items())],apos_alternativas="",
                 fontes=[],imagens=[],paginas=[4,5],texto_base_id=None,textos_base_ids=[],gabarito=None,anulada=False,alertas=["ajuste à mão: Q9 (texto-base + enunciado depois do '09') transcrita do texto do PDF; o extrator a pôs dentro da Q8"],status_revisao="transcrita à mão",recortes=[],itens=[])
        t.pop("caixas",None); qs.append(t)
        for q in qs:
            if q["numero"]==8: q["apos_alternativas"]=""
    qs.sort(key=lambda x:(x["numero"],x.get("idioma") or "")); json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1)
    return len(qs)
if __name__=="__main__":
    for p in sys.argv[1:]:
        r=main(p); print(p,len(r),"espanhol novas;",aplica(p,r),"questões no total")

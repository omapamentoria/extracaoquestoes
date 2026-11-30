# Ajuda do mutirão: grava correções em correcoes/<lote>.json sem escrever regex à mão.
#   subs(lote, origem, [(antigo, novo), ...], motivo)  troca texto literal no enunciado / alternativa / apos_alternativas
#   (cada "antigo" tem que aparecer UMA vez só em todo o texto da questão; se aparecer mais, dar mais contexto)
#   marca(lote, origem, motivo)                         só confirma (conferido no recorte, nada a mudar)
#   fora(lote, origem, motivo)                          fica de fora (incerto)
import json,re,os,glob
R="/home/user/extracaoquestoes"
def _arq(lote): return os.environ.get("CORR_FILE") or f"{R}/ferramentas_nuvem/fabrica/correcoes/{lote}.json"   # CORR_FILE: arquivo proprio de um lote do mutirao (varias sessoes ao mesmo tempo)
def _carrega(lote): return json.load(open(_arq(lote)))
def _grava(lote,c): json.dump(c,open(_arq(lote),"w"),ensure_ascii=False,indent=1)
def _pend(lote,o): return json.load(open(f"{R}/_banco/pendentes/{lote}/{o}.json"))
def subs(lote,o,pares,motivo):
    d=_pend(lote,o); c=_carrega(lote); e=c.get(o,{}); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo
    for a,b in pares:
        campos=[("st",d["statement"])]+[("alt_"+x["letra"],x["texto"]) for x in d["alternativas"]]+[("apos",d.get("apos_alternativas",""))]
        ach=[(k,t.count(a)) for k,t in campos if a in t]
        tot=sum(n for _,n in ach)
        if tot!=1: raise SystemExit(f"{o}: {a!r} aparece {tot} vez(es) (precisa 1): {ach}")
        k=ach[0][0]
        if k=="st": e.setdefault("statement_sub",[]).append([re.escape(a),b])
        elif k=="apos":
            e["apos_alternativas"]=d["apos_alternativas"].replace(a,b)
        else: e.setdefault("alt_sub",{})[k[4:]]=[re.escape(a),b]
    c[o]=e; _grava(lote,c)
def marca(lote,o,motivo):
    c=_carrega(lote); e=c.get(o,{}); e["motivo"]=motivo; c[o]=e; _grava(lote,c)
def fora(lote,o,motivo):
    c=_carrega(lote); c.setdefault("_fora",{})[o]=motivo; _grava(lote,c)

# ---- texto-base que o extrator deixou depois das alternativas (e o cabeçalho "Leia o texto ... questões N a M" grudado na alternativa E)
RE_FAIXA=re.compile(r"(?i)quest\w+\W+(?:de\s+|[ao]s\s+)?\**(\d{1,3})\**\s*(a|e|à)\s*\**(\d{1,3})\**|cuesti\w+\W+(?:de\s+)?\**(\d{1,3})\**\s*(a|e|y)\s*\**(\d{1,3})\**")
RE_INI=re.compile(r"(?:Leia|Considere|Para responder|Lee |Analise|Observe|Examine)")
def faixa(t):
    m=RE_FAIXA.search(t)
    if not m: return None
    g=[x for x in m.groups() if x]; a,op,b=int(g[0]),g[1],int(g[2])
    return list(range(a,b+1)) if op in("a","à") else [a,b]
def _estado(lote,o):
    d=_pend(lote,o); c=_carrega(lote); e=c.get(o,{})
    return d,c,e
CL={"se","me","te","lhe","lhes","nos","vos","o","a","os","as","lo","la","los","las","no","na","nas"}
def limpa_base(t):
    """hífen suave (U+00AD) do PDF: COM espaço depois é quebra de linha ('osmó\xad tica' -> 'osmótica'; ênclise mantém o hífen: 'pode\xad se' -> 'pode-se');
    SEM espaço é hífen de verdade da palavra ('potenciais\xadpadrão' -> 'potenciais-padrão'). Hífen+quebra de parágrafo: 'pou-\n\ncos' -> 'poucos'"""
    def j(m):
        a,b=m.group(1),m.group(2); return a+"-"+b if b.lower() in CL else a+b
    t=re.sub(r"([A-Za-zÀ-ÿ]+)\xad\s+([A-Za-zÀ-ÿ]+)",j,t)
    t=re.sub(r"([A-Za-zÀ-ÿ]+)\xad([A-Za-zÀ-ÿ]+)",lambda m:m.group(1)+"-"+m.group(2),t)
    t=re.sub(r"([a-zà-ÿ]{2,})-\n+([a-zà-ÿ]+)",j,t)
    return t.replace("\xad","")
def move_base(lote,o,alvos=None,cab=None,manual_E=None):
    """tira de `o` o texto-base solto (apos_alternativas) e o cabeçalho grudado na alternativa E e o põe no começo das questões `alvos`"""
    d,c,e=_estado(lote,o); pid,n=o.split("-Q"); n=int(n)
    apos=limpa_base(e.get("apos_alternativas",d["apos_alternativas"])).strip("\n ")
    E0=d["alternativas"][-1]["texto"]; E=limpa_base(E0)
    if manual_E is not None: novoE,cab=manual_E,cab
    elif cab is None:
        m=RE_FAIXA.search(E)
        if m:
            ini=[x.start() for x in RE_INI.finditer(E[:m.start()+1])]
            if not ini: raise SystemExit(f"{o}: sem inicio de cabeçalho na alt E: {E[-150:]!r}")
            novoE=E[:ini[-1]].rstrip(); cab=E[ini[-1]:].strip()
        else: novoE=E; cab=None
    else: novoE=E
    if cab is None:   # cabeçalho no começo do texto-base
        m=RE_FAIXA.search(apos[:400]); cab=""
        if not m: raise SystemExit(f"{o}: sem faixa de questões: {apos[:200]!r}")
        bloco=apos
        fx=faixa(apos[:400])
    else:
        bloco=cab+"\n\n"+apos; fx=faixa(cab)
    alvos=alvos or [f"{pid}-Q{k:03d}" for k in fx]
    e["apos_alternativas"]=""
    if novoE!=E0: e["alternativas"]={**e.get("alternativas",{}),"E":novoE}; e.get("alt_sub",{}).pop("E",None)
    e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+"texto-base que veio depois da alternativa E (e o cabeçalho 'Leia o texto… questões %s' grudado nela) levado para as questões %s"%(fx and f"{fx[0]}–{fx[-1]}","/".join(a.split('-Q')[1] for a in alvos))
    c[o]=e
    for a in alvos:
        ea=c.get(a,{}); ea.setdefault("statement_sub",[]).insert(0,[r"\A",bloco.replace("\\","\\\\")+"\n\n"]) ; ea["motivo"]=(ea.get("motivo","")+"; " if ea.get("motivo") else "")+f"texto-base (vindo de {o}) posto no começo da questão"
        c[a]=ea
    _grava(lote,c); return fx,alvos,cab
def descarta_apos(lote,o,motivo):
    d,c,e=_estado(lote,o); e["apos_alternativas"]=""; e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo; c[o]=e; _grava(lote,c)

def full(lote,o,statement,alts=None,remove=None,motivo="",extra=None,keep_alts=False):
    """refaz a questão lida no recorte: enunciado inteiro (KaTeX entre \\( \\)), alternativas e imagens a tirar (lista de N de {{img:N}})"""
    c=_carrega(lote); e=c.get(o,{})
    e["statement_sub"]=[[r"(?s)\A.*\Z",statement]]
    if alts: e["alternativas"]=dict(zip("ABCDE",alts))
    if remove: e["remove_imagens"]=remove
    if extra: e["imagens_extra"]=extra
    e["motivo"]=motivo or "fórmulas/símbolos lidos no recorte da página e transcritos em KaTeX"
    c[o]=e; _grava(lote,c)

def ed(lote,o,pares=(),remove=None,alts=None,motivo="",extra=None):
    """trocas de texto literais (cada 'antigo' uma vez só) + alternativas novas (lista de 5, None = não mexe) + imagens a tirar"""
    c=_carrega(lote); e=c.get(o,{}); _grava(lote,c)
    if pares: subs(lote,o,list(pares),motivo or "fórmula/símbolo lido no recorte"); c=_carrega(lote); e=c.get(o,{})
    if alts: e["alternativas"]={**e.get("alternativas",{}),**{L:t for L,t in zip("ABCDE",alts) if t is not None}}
    if remove: e["remove_imagens"]=remove
    if extra: e["imagens_extra"]=extra
    e["motivo"]=(e.get("motivo","") if pares else "")+("" if pares and e.get("motivo") else motivo or "fórmulas lidas no recorte da página e transcritas em KaTeX")
    c[o]=e; _grava(lote,c)

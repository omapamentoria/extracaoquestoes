# UNIMONTES: texto-base montado direto do layout do PDF (pdftotext -layout), quando o extrator perdeu o texto (antes da Q1 ou colado depois da alternativa D).
# Margem esquerda com numero de linha (1, 5, 10, 15...) vira <sup>N</sup> no inicio da linha, para a referencia "linha 13-14" da questao continuar util.
import re,subprocess,os,json,gzip,collections
_VOC=None
def _voc():
    global _VOC
    if _VOC is None:
        p="/root/mnt/BM/_banco/vocab.json.gz"
        _VOC=collections.Counter(json.load(gzip.open(p,"rt",encoding="utf-8"))) if os.path.exists(p) else collections.Counter()
    return _VOC
def junta_linha(a,b):
    """a termina com '-' (fim de linha) e b comeca a linha seguinte: devolve o texto juntado"""
    m=re.search(r"([A-Za-zÀ-ÿ]+)-$",a); n=re.match(r"[A-Za-zÀ-ÿ]+",b)
    if not m or not n: return a+" "+b
    j,h=_voc().get((m.group(1)+n.group(0)).lower(),0),_voc().get((m.group(1)+"-"+n.group(0)).lower(),0)
    if j>h: return a[:-1]+b
    return a+b      # com hifen (ou sem informacao): mantem o hifen, sem espaco
R="/home/user/extracaoquestoes"
RODAPE=re.compile(r"^\s*(_{10,}|Processo Seletivo.*Unimontes\s*\d*|VESTIBULAR PR[ÓO]PRIO.*|\d{1,2})\s*$")
def paginas(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return [p.split("\n") for p in t.split("\f")]
def linhas(pdf,de=None,ate=None):
    """todas as linhas (de todas as paginas), sem rodape; cada item = (pagina, texto)"""
    out=[]
    for pi,pg in enumerate(paginas(pdf),1):
        for l in pg:
            if RODAPE.match(l): continue
            out.append((pi,l.rstrip()))
    return out
def acha(L,pat,ini=0,pag=None):
    rx=re.compile(pat)
    for i in range(ini,len(L)):
        if pag and L[i][0]!=pag: continue
        if rx.search(L[i][1]): return i
    return None
ROTULO=re.compile(r"^(INSTRUÇÃO\b|Texto\s*\d+\b|TEXTO\s*\d+\b)")
def md(bloco):
    """linhas -> markdown: paragrafo novo = recuo >=5 ou rotulo (INSTRUCAO / Texto N); titulo centrado (recuo >=14, curto) vira **negrito**;
    numero de linha da margem (1,5,10,15... em sequencia) vira <sup>N</sup>; 'Fonte/Disponivel' ate a linha em branco = um paragrafo so;
    versos (paragrafo de 3+ linhas todas curtas) mantem a quebra de linha."""
    ps=[]; cur=[]; esperado=[1,5]; fonte=False
    def fecha():
        nonlocal cur,fonte
        if cur:
            larg=max(len(x) for x in cur)
            if len(cur)>=3 and larg<=78 and not any(x.startswith("<sup>") for x in cur): ps.append("  \n".join(cur))
            else: ps.append(" ".join(cur))
            cur=[]
        fonte=False
    prox=lambda n:5 if n==1 else n+5
    for raw in bloco:
        l=raw.replace("\t"," ")
        if not l.strip(): fecha(); continue
        m=re.match(r"^\s{0,3}(\d{1,3})\s+(\S.*)$",l); num=None
        if m and int(m.group(1)) in esperado:
            num=int(m.group(1)); resto=m.group(2); ind=len(l)-len(resto); esperado=[prox(num)]
        else: resto=l.strip(); ind=len(l)-len(l.lstrip())
        resto=re.sub(r"\s{2,}"," ",resto)
        rot=bool(ROTULO.match(resto))
        if rot: fecha()
        if re.match(r"(Fonte|Disponível|DISPONÍVEL|FONTE)\b",resto) and not fonte: fecha(); fonte=True
        if fonte:
            if cur and cur[-1].endswith("-") and resto and (resto[0].isalnum() or resto[0] in "/_"): cur[-1]=cur[-1]+resto   # URL/palavra partida no hifen
            else: cur.append(resto)
            continue
        titulo=(ind>=14 and len(resto)<=95 and num is None and not re.search(r"[.:;]$",resto))
        if titulo: fecha(); ps.append("**"+resto+"**"); continue
        if (ind>=5 and num is None) or (num is not None and ind>=7): fecha()
        if num is not None: resto=f"<sup>{num}</sup> "+resto
        if cur and cur[-1].endswith("-") and resto and resto[0].isalpha(): cur[-1]=junta_linha(cur[-1],resto)
        else: cur.append(resto)
        if re.match(r"^Texto\s*\d+\b.{0,25}$",resto) and len(cur)==1: fecha()
    fecha()
    return "\n\n".join(ps)
def bloco(pdf,ini_pat,fim_pat,pag=None,inclui_ini=True,ini_apos=0):
    L=linhas(pdf); i=acha(L,ini_pat,ini_apos,pag)
    if i is None: raise SystemExit(f"inicio nao achado: {ini_pat}")
    j=acha(L,fim_pat,i+1)
    if j is None: raise SystemExit(f"fim nao achado: {fim_pat}")
    return [l for _,l in L[i+(0 if inclui_ini else 1):j]]

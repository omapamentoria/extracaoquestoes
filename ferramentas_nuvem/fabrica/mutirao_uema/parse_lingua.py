# UEMA: lê o bloco de Língua Inglesa + Língua Espanhola direto do texto do PDF (pdftotext -layout) e devolve as peças:
# [{lang, num, pre:[linhas], stmt:[linhas], alts:{A:..}}]; paragrafa(linhas) junta as linhas em parágrafos.
import re,subprocess,sys
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/enem"]
from catalogo import CAT
R="/home/user/extracaoquestoes"
PAG={'P8462':(6,11),'P8464':(6,11),'P8466':(5,13),'P8468':(10,16),'P8470':(7,12),'P8472':(9,15)}
RUIDO=re.compile(r"(PROCESSO SELETIVO|EDUCAÇÃO SUPERIOR|^\d{1,2}$|^PAES$|^20\d\d$|^SUPERINTEND|^DIVIS[ÃA]O|^UEMANET$|^EAD$|^60\+$)")
def linhas(pid):
    a,b=PAG[pid]; f=R+"/"+CAT[pid]["caminho"]
    t=subprocess.run(["pdftotext","-layout","-f",str(a),"-l",str(b),f,"-"],capture_output=True,text=True).stdout
    out=[]
    for l in t.replace("\f","\n").splitlines():
        l=l.rstrip()
        if RUIDO.search(l.strip()): continue
        out.append(l)
    return out
def parse(pid):
    L=linhas(pid); lang=None; res=[]; pre=[]; cur=None
    for l in L:
        s=l.strip()
        if re.match(r"L[ÍI]NGUA INGLESA",s): lang="inglês"; pre=[]; continue
        if re.match(r"L[ÍI]NGUA ESPANHOLA",s): lang="espanhol"; pre=[]; cur=None; continue
        if re.match(r"CI[ÊE]NCIAS HUMANAS",s): break
        if lang is None: continue
        m=re.match(r"Quest[ãa]o\s+(\d+)(?:\s*-\s*(.*)|\s{3,}(.*))?$",s)
        if m:
            cur={"lang":lang,"num":int(m.group(1)),"pre":pre,"stmt":[],"alts":{},"_last":None}; pre=[]; res.append(cur)
            if m.group(2) or m.group(3): cur["stmt"].append(m.group(2) or m.group(3))
            continue
        if cur is None: pre.append(l); continue
        ma=re.match(r"^([a-e])\)\s*(.*)$",s)
        if ma:
            cur["alts"][ma.group(1).upper()]=ma.group(2); cur["_last"]=ma.group(1).upper(); continue
        if cur["_last"] is None: cur["stmt"].append(l); continue
        if s=="": continue
        if cur["_last"]=="E" and (re.search(r"[.!?”\")]$",cur["alts"]["E"].rstrip()) or not re.match(r"[a-zà-ú(]",s)):
            pre=[l]; cur=None; continue   # E ja fechou: o que vem agora é texto da próxima questão
        cur["alts"][cur["_last"]]+=" "+s
    return res
def paragrafa(L):
    """linhas (layout) -> lista de parágrafos (strings). Quebra: linha em branco, recuo maior que o da coluna, linha anterior curta."""
    L=[l for l in L]
    while L and not L[0].strip(): L.pop(0)
    while L and not L[-1].strip(): L.pop()
    ind=[len(l)-len(l.lstrip()) for l in L if l.strip()]
    if not ind: return []
    ln=[len(l.strip()) for l in L if l.strip()]; mx=max(ln) if ln else 0
    # recuo "da coluna" = o mais frequente entre as linhas longas
    longas=[len(l)-len(l.lstrip()) for l in L if len(l.strip())>=0.8*mx]
    base=min(longas) if longas else min(ind)
    ps=[]; cur=[]; prev=None
    for l in L:
        s=l.strip()
        if not s:
            if cur: ps.append(" ".join(cur)); cur=[]
            prev=None; continue
        i=len(l)-len(l.lstrip())
        quebra=False
        if cur:
            if i>=base+3: quebra=True
            elif prev is not None and len(prev)<0.62*mx and not prev.endswith("-"): quebra=True
            elif i>base+8: quebra=True
        if quebra and prev is not None and not re.search(r'[.?!:;"”)\]]$',prev) and re.match(r'[a-zà-ú]',s): quebra=False
        if quebra: ps.append(" ".join(cur)); cur=[]
        cur.append(s); prev=s
    if cur: ps.append(" ".join(cur))
    return [re.sub(r"\s+"," ",p).strip() for p in ps if p.strip()]
if __name__=="__main__":
    pid=sys.argv[1]
    for q in parse(pid):
        print("==",q["lang"],q["num"],"alts",list(q["alts"]))
        print("  PRE:",paragrafa(q["pre"]))
        print("  STM:",paragrafa(q["stmt"]))
        for k,v in q["alts"].items(): print("   ",k,v[:90])

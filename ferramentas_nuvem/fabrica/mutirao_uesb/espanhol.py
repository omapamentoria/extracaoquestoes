#!/usr/bin/env python3
# Le a Lingua Estrangeira - Espanhol (questoes 16-25) de uma prova da UESB direto do PDF (o extrator so guarda uma das 3 linguas).
# Texto por coluna (pdfplumber), sublinhado -> <u>..</u>. Uso (modulo): espanhol.le(pdf, pagina_inicial) -> {"textos":[{"texto":..,"faixa":(a,b)}], "questoes":{16:{"enunciado":..,"alternativas":{"A":..}}}}
import re,pdfplumber
RUIDO=re.compile(r"^(VESTIBULAR 20\d\d\s*[–-]\s*UESB|Prova \d\d\s*[–-]\s*Página \d+|Universidade Estadual do Sudoeste da Bahia\s*[–-]\s*UESB)\s*$")
def _linhas(pg,a,b):
    c=pg.crop((a,40,b,pg.height-28)); W=c.extract_words(keep_blank_chars=False,use_text_flow=False,extra_attrs=["size"])
    # sublinhados: retangulos finos (altura<2.5, largura>6)
    U=[(r["x0"],r["x1"],r["top"]) for r in pg.rects+pg.lines if (r["bottom"]-r["top"])<2.5 and (r["x1"]-r["x0"])>6 and r["top"]>45 and r["top"]<pg.height-30]
    def sub(w): return any(x0-2<=w["x0"]+1 and w["x1"]-1<=x1+2 and -2.6<=t-w["bottom"]<=3.5 for x0,x1,t in U)
    L=[]
    for w in sorted(W,key=lambda w:(round(w["top"]),w["x0"])):
        if L and abs(L[-1][0]-w["top"])<3: L[-1][1].append(w)
        else: L.append([w["top"],[w]])
    out=[]
    for _,ws in L:
        ws.sort(key=lambda w:w["x0"]); s=""; abre=False
        for w in ws:
            u=sub(w)
            if u and not abre: s+=(" " if s else "")+"<u>"+w["text"]; abre=True
            elif u: s+=" "+w["text"]
            elif abre: s+="</u> "+w["text"]; abre=False
            else: s+=(" " if s else "")+w["text"]
        if abre: s+="</u>"
        s=re.sub(r"</u> <u>"," ",s)
        if s.strip() and not RUIDO.match(re.sub(r"</?u>","",s).strip()): out.append(s.strip())
    return out
def fluxo(pdf,ini,fim=None):
    L=[]
    with pdfplumber.open(pdf) as p:
        fim=fim or len(p.pages)
        for i in range(ini,fim+1):
            pg=p.pages[i-1]; W=pg.width; cols=[(W/2,W)] if i==ini else [(0,W/2),(W/2,W)]
            for a,b in cols:
                l=_linhas(pg,a,b)
                L+=l
                if any(re.match(r"(?i)^(26\.|matem[áa]tica)\s*$",re.sub(r"</?u>","",x).strip()) for x in l): return L,i
    return L,fim
def le(pdf,ini,fim=None):
    L,_=fluxo(pdf,ini,fim); exp=16; mode="tb"; cur=None; tb=[]; Q={}; T=[]; buf=[]
    def fecha_tb():
        nonlocal buf
        if buf: T.append({"texto":"\n\n".join(buf),"antes_de":exp}); buf=[]
    para=[]   # linhas do paragrafo corrente
    def junta(ls):
        s=""
        for x in ls:
            s=(s[:-1]+x) if s.endswith("-") and False else (s+" "+x if s else x)
        return s.strip()
    for raw in L:
        t=re.sub(r"</?u>","",raw).strip()
        if re.match(r"^Língua Estrangeira\s*[–-]\s*Espanhol",t): continue
        if re.match(r"(?i)^(matem[áa]tica|26\.)\s*$",t) and exp>25: break
        m=re.match(r"^(\d{2})\.\s*(.*)$",raw)
        if m and int(m.group(1))==exp and int(m.group(1))<=25:
            if mode=="tb": buf.append(junta(para)) if para else None; para=[]; fecha_tb()
            elif cur is not None: cur["_fim"]=True
            cur={"num":exp,"enun":[m.group(2)] if m.group(2) else [],"alts":{},"letra":None}; Q[exp]=cur; exp+=1; mode="q"; continue
        if mode=="q":
            if re.match(r"(?i)^TEXTO\s*\d",t) or re.match(r"(?i)^CUESTIONES\s",t):   # novo texto-base depois da questao
                mode="tb"; para=[]; buf=[]
                if re.match(r"(?i)^TEXTO",t): para=[raw]
                continue
            ma=re.match(r"^\(([A-E])\)\s*(.*)$",raw)
            if ma: cur["letra"]=ma.group(1); cur["alts"][ma.group(1)]=[ma.group(2)]
            elif cur["letra"]: cur["alts"][cur["letra"]].append(raw)
            else: cur["enun"].append(raw)
        else:
            para.append(raw)
    if mode=="tb" and para: buf.append(junta(para)); fecha_tb()
    out={}
    for n,c in Q.items(): out[n]={"enunciado":junta(c["enun"]),"alternativas":{k:junta(v) for k,v in c["alts"].items()}}
    return {"textos":T,"questoes":out,"bruto":L}
if __name__=="__main__":
    import sys,json; r=le(sys.argv[1],int(sys.argv[2]))
    for t in r["textos"]: print("TEXTO antes da",t["antes_de"],":",t["texto"][:300].replace("\n"," // "),"...",len(t["texto"]))
    for n,q in r["questoes"].items(): print(n,q["enunciado"][:200],"|",{k:v[:50] for k,v in q["alternativas"].items()})

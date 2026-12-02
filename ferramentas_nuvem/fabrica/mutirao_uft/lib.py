import re,os,subprocess,pdfplumber
R="/home/user/extracaoquestoes"; D="/tmp/uft"
def pdf(pid): return f"{R}/_norm/{pid}.pdf" if os.path.exists(f"{R}/_norm/{pid}.pdf") else f"{D}/{pid}.pdf"
_cache={}
def doc(pid):
    if pid not in _cache: _cache[pid]=pdfplumber.open(pdf(pid))
    return _cache[pid]
def marca(ws):
    """palavras de uma linha -> texto com **negrito** e *itálico*"""
    out=[];cur=None;buf=[]
    def fecha():
        nonlocal buf,cur
        if buf:
            t=" ".join(buf); out.append("**"+t+"**" if cur=="b" else "*"+t+"*" if cur=="i" else t)
        buf=[]
    for w in ws:
        f=w["fontname"]; k="b" if "Bold" in f else "i" if "Italic" in f else None
        if k!=cur: fecha(); cur=k
        buf.append(w["text"])
    fecha(); return " ".join(out)
def linhas_pag(pid,p):
    """[(page,texto_marcado,indent,top)] coluna esquerda e depois direita, sem cabeçalho/rodapé"""
    pg=doc(pid).pages[p-1]; w=pg.width; r=[]
    for lado in (0,1):
        box=pg.crop((0 if lado==0 else w/2,0,w/2 if lado==0 else w,pg.height))
        ws=[x for x in box.extract_words(x_tolerance=4.5,extra_attrs=["fontname","size"]) if 52<x["top"]<pg.height-48]
        ls=[]
        for x in sorted(ws,key=lambda x:(round(x["top"]),x["x0"])):
            if ls and abs(ls[-1][0]-x["top"])<3: ls[-1][1].append(x)
            else: ls.append([x["top"],[x]])
        if not ls: continue
        import collections; x0=collections.Counter(round(min(v['x0'] for v in l[1])) for l in ls).most_common(1)[0][0]
        for top,l in ls: r.append((p,marca(l),round(min(v['x0'] for v in l)-x0),top))
    return r
def fluxo(pid):
    n=len(doc(pid).pages); out=[]
    for p in range(1,n+1): out+=linhas_pag(pid,p)
    return out

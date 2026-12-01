# Lê um recorte (bbox em pontos) de uma página de PDF de duas colunas e devolve o texto em markdown simples:
# parágrafos por recuo de primeira linha / linha curta; verso (modo="verso") com quebra de linha; itálico por fonte.
import pdfplumber
def extrai(pdf,pagina,bbox,modo="prosa",col_x0=None,pitch=None):
    p=pdfplumber.open(pdf).pages[pagina-1].crop(bbox)
    L=p.extract_text_lines(return_chars=True,layout=False)
    col_x0=col_x0 or bbox[0]; x1max=max(l['x1'] for l in L)
    res=[]; prev=None; par=[]
    def fecha():
        nonlocal par
        if par: res.append(par); par=[]
    for l in L:
        txt=l['text'].strip()
        if not txt: continue
        it=sum(1 for c in l['chars'] if 'Ital' in c['fontname'] or 'Obl' in c['fontname'])/max(1,len(l['chars']))>0.6
        gap=(l['top']-prev['top']) if prev else 0
        novo=False
        if prev is None: novo=True
        elif modo=="verso": novo=gap>(pitch*1.35 if pitch else (prev['bottom']-prev['top'])*1.55)
        else:
            novo=(l['x0']-col_x0>6) or (prev['x1']<x1max-25) or gap>(prev['bottom']-prev['top'])*1.8
            if l['x0']-col_x0>30 or prev['x0']-col_x0>30: novo=True
        if prev is not None and txt.startswith('(') and txt.endswith(')'): novo=True   # linha de fonte
        if novo: fecha()
        par.append((txt,it,l['x0']))
        prev=l
    fecha()
    out=[]
    for par in res:
        if modo=="verso": txt="  \n".join(t for t,_,_ in par)
        else:
            txt=""
            for t,_,_ in par:
                if txt.endswith("-") and t[:1].islower(): txt=txt[:-1]+t
                else: txt=(txt+" "+t).strip()
        if all(i for _,i,_ in par): txt="*"+txt.replace("  \n","*  \n*")+"*" if modo=="verso" else "*"+txt+"*"
        out.append(txt)
    return "\n\n".join(out)

# UNIOESTE: gabaritos definitivos (editais) em linhas "NN = L" (L = letra ou * = anulada; "**B" = alterada, vale a letra).
# Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber). Devolve {(numero, idioma|None): letra|"anulada"}.
#  - gabarito por dia/etapa (2014-2018): secoes por materia; "Língua Estrangeira: Espanhol/Inglês" repete os numeros (idioma pela secao)
#  - gabarito por grupo (2009-2013, segunda etapa): so a secao "GRUPO <g>" (g=2: Biologia e Química), nas versões em linha (2009-2012)
#    e a de 2013 (tabela "N=L" com "(ANULADA)" escrito ABAIXO da coluna da questao: posicao horizontal)
import re,subprocess
PAR=re.compile(r"(?<![\d])(\d{1,2})\s*=\s*(?:\*+\s*)?([A-E]|\*)")
def _val(x): return "anulada" if x=="*" else x
def _heads(linha):
    s=linha.strip().lower()
    if "espanhol" in s: return "espanhol"
    if "inglês" in s or "ingles" in s: return "inglês"
    return None
def _por_secao(texto,grupo=None):
    if grupo:
        m=re.search(r"GRUPO\s*%d\s*[:–-]?\s*\w+\s+e\s+\w+"%grupo,texto)   # "GRUPO 2: Biologia e Química" / "2. GRUPO 2 – Biologia e Química"
        n=re.search(r"\d*\.?\s*GRUPO\s*%d\s*[:–-]"%(grupo+1),texto[m.end():]) if m else None
        texto=texto[m.end():m.end()+n.start()] if (m and n) else (texto[m.end():] if m else "")
    g={}; idi=None
    for L in texto.split("\n"):
        pares=PAR.findall(L)
        if not pares:
            if L.strip() and not grupo: idi=_heads(L)
            continue
        for n,v in pares:
            g.setdefault((int(n),idi),_val(v))
    return g
def _txt_a(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def _txt_b(pdf):
    import pdfplumber
    return "\n".join((p.extract_text() or "") for p in pdfplumber.open(pdf).pages)
def _anulada_abaixo_a(texto_grupo,g):   # 2013: "(ANULADA)" abaixo da coluna: usa a posicao do caractere no texto -layout
    L=texto_grupo.split("\n")
    for i,l in enumerate(L):
        for m in re.finditer(r"\((ANULADA|ALTERADA)\)",l):
            c=(m.start()+m.end())/2; j=i-1
            while j>=0 and not PAR.search(L[j]): j-=1
            if j<0: continue
            best=min(PAR.finditer(L[j]),key=lambda p:abs((p.start()+p.end())/2-c))
            if m.group(1)=="ANULADA": g[(int(best.group(1)),None)]="anulada"
    return g
def _grupo_txt(texto,grupo):
    m=re.search(r"GRUPO\s*%d\s*[:–-]?\s*\w+\s+e\s+\w+"%grupo,texto)
    n=re.search(r"\d*\.?\s*GRUPO\s*%d\s*[:–-]"%(grupo+1),texto[m.end():]) if m else None
    return texto[m.end():m.end()+n.start()] if (m and n) else ""
def le(pdf,grupo=None):
    t=_txt_a(pdf); g=_por_secao(t,grupo)
    if grupo and "(ANULADA)" in _grupo_txt(t,grupo): g=_anulada_abaixo_a(_grupo_txt(t,grupo),g)
    return g
def le_b(pdf,grupo=None):
    import pdfplumber
    t=_txt_b(pdf); g=_por_secao(t,grupo)
    if grupo:
        pgs=pdfplumber.open(pdf).pages
        for p in pgs:
            ws=p.extract_words()
            if not any("ANULADA" in w["text"] for w in ws): continue
            tx=" ".join(w["text"] for w in ws)
            m=re.search(r"GRUPO\s*%d\s*[–-]\s*\w+\s+e\s+\w+"%grupo,tx)
            if not m: continue
            tops=[w["top"] for w in ws if re.fullmatch(r"GRUPO",w["text"])]
            ini=next((w["top"] for w in ws if w["text"]=="GRUPO" and ws[ws.index(w)+1]["text"]==str(grupo)),None)
            fim=next((w["top"] for w in ws if w["text"]=="GRUPO" and ws[ws.index(w)+1]["text"]==str(grupo+1)),1e9)
            if ini is None: continue
            toks=[w for w in ws if ini<=w["top"]<fim and re.fullmatch(r"\d{1,2}=[A-E*]+",w["text"])]
            for w in ws:
                if ini<=w["top"]<fim and w["text"]=="(ANULADA)":
                    c=(w["x0"]+w["x1"])/2; acima=[t_ for t_ in toks if t_["top"]<w["top"]]
                    if acima:
                        yy=max(t_["top"] for t_ in acima); lin=[t_ for t_ in acima if abs(t_["top"]-yy)<3]
                        best=min(lin,key=lambda t_:abs((t_["x0"]+t_["x1"])/2-c)); g[(int(re.match(r"\d+",best["text"]).group()),None)]="anulada"
    return g
if __name__=="__main__":
    import sys
    pdf=sys.argv[1]; gr=int(sys.argv[2]) if len(sys.argv)>2 else None
    a=le(pdf,gr); b=le_b(pdf,gr)
    print(len(a),a==b,sorted(a.items(),key=lambda kv:(kv[0][0],str(kv[0][1]))))
    if a!=b: print("DIF",[(k,a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)])

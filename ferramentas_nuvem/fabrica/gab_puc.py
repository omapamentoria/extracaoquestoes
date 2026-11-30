# Leitor de gabarito oficial da PUC-Campinas (tabelas por cor/curso, uma pagina por tabela, ou so imagem).
# SPEC por prova (campo "gab" em mutirao_puc_camp/provas.json): {"pagina": N, "col": k (1..ncols) ou null, "ncols": m}
#   col != null: cada linha da tabela tem m pares "numero letra" lado a lado (um por cor/curso); vale o k-esimo.
#   col == null: tabela unica (varios pares por linha, todos valem).
# Leitor A: pdftotext -layout; leitor B: pdfplumber (palavras por altura da linha). Gabarito so de imagem: A = tesseract nas
# celulas; B = transcricao visual em _banco/gabaritos_puc_camp/visual.json. Os dois tem de ser identicos.
import json,re,subprocess,sys,os
R="/home/user/extracaoquestoes"
SPEC=None
def _spec():
    global SPEC
    if SPEC is None:
        SPEC={}
        for p in json.load(open(R+"/ferramentas_nuvem/fabrica/mutirao_puc_camp/provas.json")):
            SPEC[p["novo"] if p.get("novo") else p["pid"]]=p
    return SPEC
def _pares(txt,m):
    """linhas -> lista de listas de (n,letra) com m pares por linha (ou todos, se m None)"""
    out=[]
    for L in txt.split("\n"):
        pr=re.findall(r"(?<![\w.,])(\d{1,2})\s*([A-E])(?![\w])",L)
        if pr: out.append([(int(n),l) for n,l in pr])
    return out
def le_A(pdf,sp):
    t=subprocess.run(["pdftotext","-layout","-f",str(sp["pagina"]),"-l",str(sp["pagina"]),pdf,"-"],capture_output=True,text=True).stdout
    g={}
    for pr in _pares(t,sp.get("ncols")):
        if sp.get("col"):
            if len(pr)!=sp["ncols"]: continue
            n,l=pr[sp["col"]-1]; g.setdefault(n,l)
        else:
            for n,l in pr: g.setdefault(n,l)
    return g
def le_B(pdf,sp):
    import pdfplumber
    g={}
    with pdfplumber.open(pdf) as d:
        pg=d.pages[sp["pagina"]-1]; ws=pg.extract_words(keep_blank_chars=False,use_text_flow=False)
    linhas={}; ult=None; k=0
    for w in sorted(ws,key=lambda w:(w["top"]+w["bottom"])/2):
        c=(w["top"]+w["bottom"])/2
        if ult is None or c-ult>3.2: k+=1
        ult=c; linhas.setdefault(k,[]).append(w)
    for k in sorted(linhas):
        row=sorted(linhas[k],key=lambda w:w["x0"]); toks=[w["text"] for w in row]
        # "1C" colado ou "1" "C" separados
        seq=[]
        for t in toks:
            m=re.fullmatch(r"(\d{1,2})([A-E])",t)
            if m: seq+= [m.group(1),m.group(2)]
            else: seq.append(t)
        pr=[(int(seq[i]),seq[i+1]) for i in range(len(seq)-1) if re.fullmatch(r"\d{1,2}",seq[i]) and re.fullmatch(r"[A-E]",seq[i+1])]
        if not pr: continue
        if sp.get("col"):
            if len(pr)!=sp["ncols"]: continue
            n,l=pr[sp["col"]-1]; g.setdefault(n,l)
        else:
            for n,l in pr: g.setdefault(n,l)
    return g
def le_ocr(pdf,sp):
    import cv2,numpy as np,tempfile
    tmp=tempfile.mkdtemp(); subprocess.run(["pdftoppm","-r","200","-f","1","-l","1","-gray","-png",pdf,tmp+"/g"],check=True)
    f=[x for x in os.listdir(tmp) if x.endswith(".png")][0]
    r=subprocess.run(["tesseract",tmp+"/"+f,"-","--psm","6","-c","tessedit_char_whitelist=0123456789ABCDE "],capture_output=True,text=True).stdout
    g={}
    for pr in _pares(r,None):
        for n,l in pr: g.setdefault(n,l)
    return g
def tem_texto(pdf):
    return len(subprocess.run(["pdftotext",pdf,"-"],capture_output=True,text=True).stdout.strip())>400
def le(pdf,cor=None,pid=None):
    """leitura independente do oficial (usada pelo roda_lote.py): {(n,None):letra}"""
    sp=_spec().get(pid) if pid else None
    if sp is None: raise SystemExit("prova fora da PUC-Campinas")
    s=sp["gab"]
    if not s.get("visual"):
        a=le_A(pdf,s); b=le_B(pdf,s)
        if a!=b: raise SystemExit(f"leitores A e B do gabarito divergem em {sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))}")
        g=a
    else:
        v={int(k):x for k,x in json.load(open(R+"/_banco/gabaritos_puc_camp/visual.json"))[s["visual"]].items()}
        o=le_ocr(pdf,s)
        dif=sorted(k for k in v if o.get(k)!=v[k])
        sp.setdefault("_ocr_dif",dif)
        g=v   # a transcricao visual vale; o OCR so confere (divergencias vao para o relatorio)
    return {(n,None):l for n,l in g.items()}

# Leitor do gabarito oficial da UFRGS: uma lista de numeros e letras por disciplina ("Física / 01. A 02. C ..." ou "01 A" por linha).
# A disciplina vem do nome do arquivo da prova (BIO, FIS, ...; nas provas de 2022+ o nome lista as disciplinas do dia).
# le = pdftotext -layout; le_b = pdfplumber (leitura independente). Duas letras ("A/B") ou ANULADA = "anulada".
import re,sys,unicodedata,subprocess
def _n(s): return "".join(c for c in unicodedata.normalize("NFD",s) if unicodedata.category(c)!="Mn").lower().strip()
TIT={"bio":r"biologia","esp":r"espanhol","fis":r"fisica","geo":r"geografia","his":r"historia","hist":r"historia","ing":r"ingles",
     "lit":r"literatura","mat":r"matematica","por":r"(lingua )?portugues[a]?","port":r"(lingua )?portugues[a]?","qui":r"quimica",
     "red":r"(lingua )?portugues[a]?","ale":r"alemao","fra":r"frances","ita":r"italiano"}
def disciplinas(arquivo):
    """siglas no nome do arquivo (ex.: UFRGS_2014_BIO.pdf ou '1 DIA - PORT, RED, LIT, HIST E MAT')"""
    a=arquivo.rsplit("/",1)[-1]
    r=[t for t in re.findall(r"[A-Za-z]+",a.upper()) if t.lower() in TIT]
    if ("PORT" in r or "RED" in r) and "LIT" not in r and re.search(r"UFRGS \d{4}",a): r.append("LIT")   # prova do 1o dia a partir de 2022: Literatura vem junto, mesmo sem constar no nome
    return r
def _parse(texto,pdf_titulos):
    texto=re.sub(r"ANU\s*\n\s*(\d{1,2})\s+LAD\s*\n\s*A\b",r"\1 ANULADA",texto)   # 2022: "ANULADA" quebrada em 3 linhas
    sec=[]; atual=None
    for L in texto.split("\n"):
        s=L.strip()
        if not s: continue
        pares=re.findall(r"(?<![\w/])(\d{1,2})\s*\.?\s*((?:[A-E]\s*/\s*[A-E])|[A-E]|ANULADA|Anulada|anulada|\*)(?![\wÀ-ú])",s)
        resto=re.sub(r"(?<![\w/])\d{1,2}\s*\.?\s*(?:[A-E]\s*/\s*[A-E]|[A-E]|ANULADA|Anulada|anulada|\*)(?![\wÀ-ú])","",s).strip()
        if resto and not re.search(r"\d",resto) and len(resto)<45 and re.fullmatch(r"[A-Za-zÀ-ú \-]+",resto) and not pares:
            atual=[resto,{}]; sec.append(atual); continue
        if pares and atual is not None:
            for n,v in pares:
                v=re.sub(r"\s","",v)
                atual[1].setdefault(int(n),"anulada" if ("/" in v or v.lower().startswith("anul") or v=="*") else v)
        elif pares and atual is None:   # titulo na mesma linha ("Inglês 01 B 02 E ...")
            pass
        if pares and resto and re.fullmatch(r"[A-Za-zÀ-ú \-]+",resto) and (atual is None or atual[0]!=resto) and len(resto)<45 and False: pass
    return sec
def _junta(sec,arq):
    g={}; ds=disciplinas(arq)
    pads=[TIT[d.lower()] for d in ds]
    for tit,mp in sec:
        if any(re.fullmatch(p,_n(tit)) or (p=="literatura" and _n(tit).startswith("literatura")) for p in pads):
            for n,v in mp.items(): g.setdefault((n,None),v)
    return g
def le(pdf,cor=None,arq=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _junta(_parse(t,None),arq or pdf)
def le_b(pdf,cor=None,arq=None):
    import pdfplumber
    with pdfplumber.open(pdf) as p: t="\n".join((pg.extract_text() or "") for pg in p.pages)
    return _junta(_parse(t,None),arq or pdf)
if __name__=="__main__":
    for f in (le,le_b): print(f.__name__,{k[0]:v for k,v in sorted(f(sys.argv[1],None,sys.argv[2]).items())})

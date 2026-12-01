# UFMS: gabarito em tabelas horizontais "QUESTAO 01 02 ... / GABARITO C C B ..." (anexo do edital). Inglês/Espanhol: a 1ª linha tem 10 colunas
# (01-05 espanhol, 01-05 inglês; a ordem vem da linha DISCIPLINA, que pode ser Inglês antes de Espanhol). "*" = anulada.
# Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber, palavras por linha). Devolve {(numero, idioma|None): letra|"anulada"}.
import re,subprocess
def _v(x): return "anulada" if x in ("*","X") or x.upper().startswith("ANUL") else x
def _linhas(L):
    """L: lista de (texto_linha). Percorre pares QUESTÃO/GABARITO, guardando a última linha DISCIPLINA vista."""
    g={}; disc=""; i=0; quest=None
    for ln in L:
        s=ln.strip()
        if re.match(r"(?i)^DISCIPLINA",s): disc=s
        m=re.match(r"(?i)^QUEST[ÃA]O\s+((?:\d{2}\s*)+)$",s)
        if m: quest=[int(x) for x in m.group(1).split()]; continue
        m=re.match(r"(?i)^GABARITO\s+((?:[A-E*X]\s*)+)$",s)
        if m and quest:
            letras=m.group(1).split()
            if len(letras)!=len(quest): raise SystemExit(f"UFMS: colunas {len(quest)} != letras {len(letras)} em {s}")
            if len(quest)==10 and quest[:5]==quest[5:]:      # língua estrangeira
                ordem=("inglês","espanhol") if re.search(r"(?i)ingl[eê]s.*espanhol",disc) else ("espanhol","inglês")
                for k,(n,l) in enumerate(zip(quest,letras)): g[(n,ordem[k//5])]=_v(l)
            else:
                for n,l in zip(quest,letras): g[(n,None)]=_v(l)
            quest=None
    return g
def le(pdf,cor=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _linhas([re.sub(r"\s+"," ",x) for x in t.split("\n")])
def le_b(pdf,cor=None):
    import pdfplumber
    out=[]
    for pg in pdfplumber.open(pdf).pages:
        rows={}
        for w in pg.extract_words(): rows.setdefault(round(w["top"]/4),[]).append(w)
        for k in sorted(rows): out.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return _linhas(out)
if __name__=="__main__":
    import sys; a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),a==b,[ (k,v) for k,v in sorted(a.items(),key=lambda x:(x[0][0],str(x[0][1])))][:12])

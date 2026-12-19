# Gabarito dos simulados Somos (resolucao oficial da casa: "Questão NN   Resposta X" + blocos "A) INCORRETA / B) CORRETA").
# Reaproveita o leitor de 2 leituras (pdftotext x pdfplumber) + conferencia pelo bloco "X) CORRETA" do gab_sas.py, so trocando os padroes.
import re,gab_sas as g
g.RX=re.compile(r"(?<![\d.])Quest[ãa]o\s+0?(\d{1,3})\s+Resposta\s*:?\s*([A-E]|ANULADA|NULA)\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)|(?i:quest[õo]es\s+de\s+0?6\s+a)",re.I)
g.RB=re.compile(r"(?<![\d.])Quest[ãa]o\s+0?(\d{1,3})\s+Resposta\s*:?\s*([A-E]|ANULADA|NULA)\b|op[çc][ãa]o\s*:?\s*(ingl[êe]s|espanhol)",re.I)
g.estilo=lambda pdf:"novo"
_vo=g._varre
def _varre(t):
    r=_vo(t)
    for k,v in list(r.items()): r[k]=["anulada" if x in("ANULADA","NULA") else x for x in v]
    return r
g._varre=_varre
# corretas(): conferencia pelo bloco da propria resolucao ("X) CORRETA/CORRETO"; se as outras 4 sao INCORRETA/O, a que sobra e a correta)
import subprocess,collections
def _corretas(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    ms=list(g.RB.finditer(t)); out={}; idi=None
    for i,m in enumerate(ms):
        if m.group(3): idi="inglês" if m.group(3).lower().startswith("ing") else "espanhol"; continue
        n=int(m.group(1)); k=(n,idi if n<=5 else None); fim=ms[i+1].start() if i+1<len(ms) else len(t); b=t[m.end():fim]
        c={x for x in re.findall(r"(?m)^\s*([A-E])\)\s*CORRET[AO]\b",b)}; inc={x for x in re.findall(r"(?m)^\s*([A-E])\)\s*INCORRET[AO]\b",b)}
        if not c and len(inc)==4: c=set("ABCDE")-inc
        out.setdefault(k,[]).append(c)
    return out
g.corretas=_corretas
# corretas(): o grupo(2) vira a letra do gabarito; o bloco da questao vai ate a proxima "Questão" (mesmo regex RB)
for _n in ("le","le_b","le_uniao","le_tres","le_melhor","conflitos","cadernos","corretas","cor_prova","_texto_a","_texto_b","_texto_c"): globals()[_n]=getattr(g,_n)
if __name__=="__main__":
    import sys
    for p in sys.argv[1:]:
        a,e=le_melhor(p); print(p,len(a or {}),e,sorted(set((a or {}).values())),conflitos(p))

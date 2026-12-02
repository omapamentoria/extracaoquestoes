#!/usr/bin/env python3
# Leitor do gabarito oficial PUC-RS 2011-2015 (2 colunas: 1o dia a esquerda, 2o dia a direita; no 2o dia, secoes de espanhol e ingles).
# Leitura A: pdftotext -layout (posicao em colunas de texto). Leitura B: pdfplumber (posicao x das palavras). Tem de dar IGUAL.
# Saida: {(dia,idioma|None,num): letra|"anulada"}. A coluna do par e decidida por um limite entre as duas colunas, tirado das
# linhas que tem dois pares (um de cada dia).
import re,subprocess,sys
PAR=re.compile(r"(?<![\d])(\d{1,2})\s*[-–]\s*([A-E]|[Aa][Nn][Uu][Ll][Aa][Dd][Aa])\b")
def _sec(low,sec):
    if "literatura" in low or "matemática" in low or "portuguesa" in low: return sec
    if "inglesa" in low and "espanhola" not in low: return "inglês"
    if "espanhola" in low or re.search(r"prova de língua\s*$",low): return "espanhol"
    return sec
def _monta(itens):
    """itens: lista de (linha_i, texto_linha, [(n,letra,pos)]); devolve g"""
    primeiros=[];segundos=[]
    for _,_,ps in itens:
        if len(ps)==2: primeiros.append(ps[0][2]); segundos.append(ps[1][2])
    lim=(max(primeiros)+min(segundos))/2
    g={}; sec=None
    for _,txt,ps in itens:
        sec=_sec(txt.lower(),sec)
        for n,v,pos in ps:
            dia=2 if pos>=lim else 1; idi=sec if (dia==2 and n>=51) else None
            g[(dia,idi,n)]="anulada" if v.upper()=="ANULADA" else v.upper()
    return g
def le_A(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n")
    return _monta([(i,L,[(int(m.group(1)),m.group(2),m.start()) for m in PAR.finditer(L)]) for i,L in enumerate(t)])
def le_B(pdf):
    import pdfplumber
    itens=[]
    with pdfplumber.open(pdf) as P:
        for pg in P.pages:
            W=pg.extract_words(); lines={}
            for w in W: lines.setdefault(round(w["top"]/3),[]).append(w)
            for k in sorted(lines):
                ws=sorted(lines[k],key=lambda w:w["x0"]); s="";offs=[]
                for w in ws: offs.append((len(s),w)); s+=w["text"]+" "
                ps=[]
                for m in PAR.finditer(s):
                    w=[w for o,w in offs if o<=m.start()][-1]; ps.append((int(m.group(1)),m.group(2),w["x0"]))
                itens.append((k,s,ps))
    return _monta(itens)
if __name__=="__main__":
    a=le_A(sys.argv[1]); b=le_B(sys.argv[1]); print(len(a),len(b),"IGUAL" if a==b else "DIFERENTE")
    if a!=b:
        for k in sorted(set(a)|set(b),key=lambda k:(k[0],k[1] or "",k[2])):
            if a.get(k)!=b.get(k): print(k,a.get(k),b.get(k))

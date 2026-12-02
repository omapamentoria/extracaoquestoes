#!/usr/bin/env python3
# UERR: leitor do gabarito oficial. Devolve {(numero, idioma|None): letra|"anulada"}.
#  Formato A (2021): "1 - B  2 - B ..." (72 questoes, sem idioma).
#  Formato B (2022, 2023-1, 2024-1): grade de 20 colunas "Questao/Gabarito" (81 valores = 72 questoes + 9 do 2o idioma):
#     valores[0:9]=Q1-9 | [9:18]=Q10-18 ingles (verde) | [18:27]=Q10-18 espanhol (laranja) | [27:]=Q19..72.   N = nula -> "anulada".
#  Formato C (2023 EAD, 32 questoes): grade "Questao/Gabarito" simples, 1..32 (rotulos lidos).
#  Leitura A = pdftotext -layout; leitura B (le_b) = pdfplumber por posicao. Tem que dar igual.
import re,subprocess
def _txt(pdf): return subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
def _v(x): return "anulada" if x in ("N","*") else x
def _grade_para_dict(vals):
    g={}
    for i,v in enumerate(vals[:9]): g[(i+1,None)]=_v(v)
    for i,v in enumerate(vals[9:18]): g[(i+10,"inglês")]=_v(v)
    for i,v in enumerate(vals[18:27]): g[(i+10,"espanhol")]=_v(v)
    for i,v in enumerate(vals[27:]): g[(i+19,None)]=_v(v)
    return g
def _fmt(vals_rows,labels_rows):
    # decide pelo numero de valores
    flat=[v for r in vals_rows for v in r]
    if len(flat)==81: return _grade_para_dict(flat)
    # grade simples com rotulos (EAD): rotulo -> valor
    g={}
    for lab,vals in zip(labels_rows,vals_rows):
        for n,v in zip(lab,vals): g[(n,None)]=_v(v)
    return g
def _linhas_a(t):
    lab=[];val=[]
    L=[re.sub(r"\s+"," ",l).strip() for l in t.split("\n")]
    for i,l in enumerate(L):
        par=None
        if l.startswith("Questão ") and i+1<len(L) and L[i+1].startswith("Gabarito "): par=(l.split()[1:],L[i+1].split()[1:])
        elif re.fullmatch(r"\d+( \d+)*",l) and i+1<len(L) and re.fullmatch(r"[A-EN0*]( [A-EN0*])*",L[i+1]) and len(L[i+1].split())==len(l.split()): par=(l.split(),L[i+1].split())   # ultima linha sem rotulo (2022)
        if par:
            nums=[int(x) for x in par[0] if x.isdigit()]; ls=par[1]
            ls=[x for x in ls]
            if not ls or all(x=="0" for x in ls): continue
            # corta os zeros de preenchimento (celulas vazias da planilha)
            k=len(ls)
            while k>0 and ls[k-1]=="0": k-=1
            lab.append(nums[:k]); val.append(ls[:k])
    return lab,val
def le(pdf,cor=None):
    t=_txt(pdf)
    m=re.findall(r"(\d{1,2})\s*-\s*([A-E])\b",t)
    if len(m)>=60 and "Gabarito" not in t.split("\n",8)[-1][:0]:
        return {(int(n),None):l for n,l in m}
    lab,val=_linhas_a(t)
    return _fmt(val,lab)
def le_b(pdf,cor=None):
    import pdfplumber
    with pdfplumber.open(pdf) as P:
        pg=P.pages[0]; W=pg.extract_words(keep_blank_chars=False)
        txt=pg.extract_text() or ""
    m=re.findall(r"(\d{1,2})\s*-\s*([A-E])\b",txt)
    if len(m)>=60: return {(int(n),None):l for n,l in m}
    # (1) grade de 81 valores: linhas so de letras (agrupadas por proximidade vertical, tolerancia 5 pt), sem depender dos rotulos
    cl=[]
    for w in sorted(W,key=lambda w:w["top"]):
        if cl and w["top"]-cl[-1][-1]["top"]<=5: cl[-1].append(w)
        else: cl.append([w])
    flat=[]
    for c in cl:
        c=sorted(c,key=lambda w:w["x0"]); tx=[w["text"] for w in c]
        if tx and all(re.fullmatch(r"[A-EN]",x) for x in tx) and len(tx)>=1 and tx!=["N"]: flat+=tx
    if len(flat)==81: return _grade_para_dict(flat)
    # (2) grade simples com rotulos; acha as linhas que comecam por "Gabarito"
    linhas={}
    for w in W: linhas.setdefault(round(w["top"]/3),[]).append(w)
    ks=sorted(linhas); lab=[];val=[]
    for i,k in enumerate(ks):
        ws=sorted(linhas[k],key=lambda w:w["x0"])
        rot=bool(ws) and ws[0]["text"]=="Gabarito"
        ult=False
        if not rot and ws and i>0 and all(re.fullmatch(r"[A-EN0*]",w["text"]) for w in ws):   # linha de valores sem rotulo (2022)
            pw=sorted(linhas[ks[i-1]],key=lambda w:w["x0"]); ult=all(w["text"].isdigit() for w in pw) and len(pw)==len(ws)
        if rot or ult:
            vs=[w["text"] for w in (ws[1:] if rot else ws)]
            while vs and vs[-1]=="0": vs.pop()
            if not vs: continue
            # linha de rotulos: a anterior que comeca por "Questão"
            prev=None
            for kk in ks[:i][::-1]:
                ww=sorted(linhas[kk],key=lambda w:w["x0"])
                if ww and ww[0]["text"].startswith("Quest"): prev=[int(w["text"]) for w in ww[1:] if w["text"].isdigit()]; break
                if ult and ww and all(w["text"].isdigit() for w in ww): prev=[int(w["text"]) for w in ww]; break
            lab.append(prev or []); val.append(vs)
    return _fmt(val,lab)
if __name__=="__main__":
    import sys,json
    for p in sys.argv[1:]:
        a,b=le(p),le_b(p); print(p,len(a),len(b),"IGUAIS" if a==b else "DIFERENTES")
        if a!=b: print({k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})

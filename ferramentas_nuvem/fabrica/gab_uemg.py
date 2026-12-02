#!/usr/bin/env python3
# UEMG: leitor do gabarito oficial (formatos 2005-2026). Devolve {(numero, idioma|None): letra|"anulada"}.
# Formatos: (1) colunas "N L" por disciplina (2005-2017; 2011 "Questão N L"; 2012 "N. L"; 2017 "NN - L");
#           (2) linha de numeros + linha de letras (2018, 2022); (3) "COMPONENTE N L 2 Pontos" (2023-2026).
# Lingua estrangeira: 49-54 (2005-2019) ou 7-12 (2022+) repetidas por idioma; frances = idioma "francês" (fica fora da publicacao).
# Duas leituras independentes: le (pdftotext -layout) e le_b (pdfplumber, palavras por linha). Provas de 2005-2007: so o 1o dia (1-48).
import re,subprocess,sys
IDI={"INGL":"inglês","ESPAN":"espanhol","FRANC":"francês"}
def _idi(s):
    s=s.upper().replace("Ê","E").replace("Ã","A")
    return [IDI[k] for _,k in sorted((s.find(k),k) for k in IDI if k in s)]
def _v(x): return "anulada" if x.upper().startswith("ANUL") else x
P26=re.compile(r"(?<![\d/.,])(\d{1,2})\)\s*(X|[A-E])(?![\wÀ-ÿ])")
PAR=re.compile(r"(?<![\d/.,])(\d{1,2})\s*[.\-]?\s*(ANULADA|anulada|Anulada|[A-E])(?![\wÀ-ÿ])")
def _linhas(L,dia1=False):
    g={}; ordem=[]; atual=[]; prev_head=False; i=0
    def poe(k,v):
        if k in g and g[k]!=v: raise SystemExit(f"UEMG: gabarito conflitante para {k}: {g[k]} x {v}")
        g[k]=v
    while i<len(L):
        s=re.sub(r"\s+"," ",L[i]).strip(); i+=1
        if not s: continue
        # (3) COMPONENTE N L 2 Pontos
        m=re.match(r"^(.*?)\s+(\d{1,2})\s+(ANULADA|anulada|Anulada|[A-E])\s+\d+\s*Pontos",s)
        if m:
            comp=m.group(1); n=int(m.group(2)); v=_v(m.group(3))
            idi=_idi(comp) if re.search(r"ESTRANGEIRA",comp.upper()) else []
            poe((n,idi[0] if idi else None),v); continue
        if re.search(r"(?i)CONHECIMENTOS GERAIS",s) and _idi(s): atual=_idi(s); continue
        # (2) linha so de numeros seguida de linha so de letras
        if re.fullmatch(r"(\d{1,2} ?){3,}",s) and i<len(L):
            t=re.sub(r"\s+"," ",L[i]).strip()
            if re.fullmatch(r"((ANULADA|anulada|Anulada|[A-E]) ?)+",t):
                ns=[int(x) for x in s.split()]; ls=t.split()
                if len(ns)==len(ls):
                    i+=1
                    if len(ns)>=12 and len(set(ns))<len(ns):   # 2018: 49-54 inglês | 49-54 espanhol
                        od=ordem or ["inglês","espanhol"]; k=len(ns)//len(od)
                        for j,(n,l) in enumerate(zip(ns,ls)): poe((n,od[j//k]),_v(l))
                    elif ns[0]>=7 and ns[-1]<=12 and atual:     # 2022: secao propria de idioma
                        for n,l in zip(ns,ls): poe((n,atual[0]),_v(l))
                    else:
                        for n,l in zip(ns,ls): poe((n,None),_v(l))
                    continue
        # (4) 2026: "01) B 02) B ..." uma tabela por idioma; X = anulada; 7-12 sao a lingua estrangeira
        p26=[(int(a),"anulada" if b=="X" else b) for a,b in P26.findall(s)]
        if p26:
            for n,v in p26: poe((n,atual[0] if 7<=n<=12 and atual else None),v)
            continue
        # (1) pares N L
        pares=[(int(a),_v(b),m_.start()) for m_ in PAR.finditer(s) for a,b in [m_.groups()]]
        idis=_idi(s)
        if dia1 and re.search(r"MATEM[ÁA]TICA",s.upper()) and len(g)>=48: break
        if not pares:
            if idis:
                if prev_head: ordem=ordem+idis
                else: ordem=idis
                atual=idis; prev_head=True
            elif re.search(r"(?i)^L[ÍI]NGUA ESTRANGEIRA|^L[ÍI]NGUA$|^ESPANHOLA?$",s) and False: pass
            else: prev_head=False if not re.fullmatch(r"(?i)l[íi]ngua|espanhola|espanhol",s) else prev_head
            continue
        pares=[p for p in pares if 1<=p[0]<=60]
        if not pares: continue
        lang=[p for p in pares if p[0]>=49]; comum=[p for p in pares if p[0]<49]
        # colunas repetidas com o mesmo numero (2011 "Questão 1 A | Questão 1 A | ...")
        from collections import Counter
        c=Counter(p[0] for p in pares)
        rep=[n for n,k in c.items() if k>1]
        for n in sorted(set(p[0] for p in pares)):
            ps=[p for p in pares if p[0]==n]
            if len(ps)==1:
                if n>=49 and ordem:
                    if len(ordem)!=1: raise SystemExit(f"UEMG: questão {n} sem idioma definido ({ordem})")
                    poe((n,ordem[0]),ps[0][1])
                else: poe((n,None),ps[0][1])
            else:
                vs={p[1] for p in ps}
                if n<49 and len(vs)==1 and len(ps)==len(ordem): poe((n,None),ps[0][1])
                else:
                    if len(ps)!=len(ordem): raise SystemExit(f"UEMG: {len(ps)} colunas para a questão {n}, idiomas {ordem}")
                    for p,id_ in zip(sorted(ps,key=lambda p:p[2]),ordem): poe((n,id_),p[1])
        if idis:   # linha com dado e nome de idioma ("... ESPANHOL"): vale para as linhas seguintes
            ordem=idis; atual=idis; prev_head=False
        else: prev_head=False
    return g
def le(pdf,cor=None,dia1=None):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    return _linhas(t.split("\n"),dia1 if dia1 is not None else bool(re.search(r"UEMG_200[567]",pdf)))
def le_b(pdf,cor=None,dia1=None):
    import pdfplumber
    out=[]
    for pg in pdfplumber.open(pdf).pages:
        ws=sorted(pg.extract_words(),key=lambda w:(w["top"],w["x0"])); rows=[]
        for w in ws:
            if rows and abs(w["top"]-rows[-1][0])<=2.5: rows[-1][1].append(w)
            else: rows.append([w["top"],[w]])
        for _,r in rows: out.append(" ".join(w["text"] for w in sorted(r,key=lambda w:w["x0"])))
    return _linhas(out,dia1 if dia1 is not None else bool(re.search(r"UEMG_200[567]",pdf)))
if __name__=="__main__":
    a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),a==b)
    if a!=b: print({k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)})
    print(sorted(a.items(),key=lambda x:(x[0][0],str(x[0][1])))[:3],sorted({k[1] for k in a},key=str))

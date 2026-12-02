# UNIMONTES: textos-base a partir do layout (lay.parse): pre-Q1, "depois da alternativa D" e cabecalhos. Liga cada texto as questoes que o usam.
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lay,lib
HDR=re.compile(r"^\s*(PROVA DE\s+.+|Questões numeradas de \d+ a \d+|REDAÇÃO)\s*$")
def ctx_de(l,ctx):
    m=re.match(r"^\s*PROVA DE\s+(.+?)\s*$",l)
    if not m: return ctx
    nome=m.group(1).upper()
    idi="espanhol" if "ESPANHOL" in nome else "inglês" if "INGL" in nome else None
    return {"secao":nome,"idioma":idi}
def blocos_gap(gap,ctx,srcq):
    """gap (linhas depois da alternativa D) -> (novo ctx, [bloco])"""
    out=[]; cur=None; redacao=False; hdr=False
    for l in gap:
        if re.match(r"^\s*REDAÇÃO\s*$",l): redacao=True
        if redacao: continue
        if re.match(r"^\s*PROVA DE\s",l): ctx=ctx_de(l,ctx); cur=None; hdr=True; continue
        if NUMD(l): continue
        # novo texto-base: "INSTRUCAO...", "Texto N", "Abreviaturas/Dados" ou o que vem logo depois do cabecalho da secao.
        # Linhas soltas depois da alternativa D (ex.: "Fonte: O autor, 2023." da figura da propria questao) NAO sao texto-base.
        if re.match(r"^\s*INSTRUÇÃO\b",l) or (cur is None and l.strip() and (hdr or re.match(r"^\s*(Texto\s*\d|Abreviaturas|Dados)",l))):
            cur={"lines":[],"ctx":dict(ctx),"src":srcq}; out.append(cur); hdr=False
        if cur is not None: cur["lines"].append(l)
    for b in out:
        while b["lines"] and not b["lines"][-1].strip(): b["lines"].pop()
        b["instr"]=" ".join(x.strip() for x in b["lines"][:3] if x.strip())[:300]
        m=next((re.match(r"^\s*Texto\s*(\d+)",x) for x in b["lines"] if re.match(r"^\s*Texto\s*\d+",x)),None)
        b["label"]=m.group(1) if m else None
    return ctx,out
def NUMD(l): return bool(re.match(r"^\s*Questões numeradas de \d+ a \d+\s*$",l))
def escopo(instr):
    """numeros de questao citados na instrucao ('questoes 09 e 10', 'questao 22', '5 a 8'), ou 'singular'/'plural'"""
    m=re.search(r"quest(?:ões|ão)\s*\**(\d{1,2})\**(?:\s*(?:e|a|,|à)\s*\**(\d{1,2})\**)?",instr,re.I)
    sing=bool(re.search(r"(à|a)\s+questão\s+que\s+a|a\s+esta\s+questão|à\s+questão\b|esta\s+questão|à\s+questão\s+que\s+a\s+eles|para\s+responder\s+à\s+questão",instr,re.I)) and not re.search(r"questões",instr,re.I)
    if m:
        a=int(m.group(1)); b=int(m.group(2) or a); 
        if b<a: b=a
        return ("nums",list(range(a,b+1)))
    return ("sing",None) if sing else ("plur",None)

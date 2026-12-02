# UNIMONTES: caracteres da fonte Symbol (U+F0xx) que o extrator descarta (μ, τ, ε, Ω, •...). O layout do pdftotext os mantem;
# daqui sai o texto certo: cada simbolo e inserido na posicao do texto extraido, achada pelo contexto (letras antes e depois).
import re
SYM={0x20:" ",0x21:"!",0x22:"∀",0x23:"#",0x24:"∃",0x25:"%",0x26:"&",0x27:"∋",0x28:"(",0x29:")",0x2a:"∗",0x2b:"+",0x2c:",",0x2d:"−",0x2e:".",0x2f:"/",
 0x3a:":",0x3b:";",0x3c:"<",0x3d:"=",0x3e:">",0x3f:"?",0x40:"≅",
 0x41:"Α",0x42:"Β",0x43:"Χ",0x44:"Δ",0x45:"Ε",0x46:"Φ",0x47:"Γ",0x48:"Η",0x49:"Ι",0x4a:"ϑ",0x4b:"Κ",0x4c:"Λ",0x4d:"Μ",0x4e:"Ν",0x4f:"Ο",0x50:"Π",0x51:"Θ",0x52:"Ρ",0x53:"Σ",0x54:"Τ",0x55:"Υ",0x56:"ς",0x57:"Ω",0x58:"Ξ",0x59:"Ψ",0x5a:"Ζ",
 0x5b:"[",0x5c:"∴",0x5d:"]",0x5e:"⊥",0x5f:"_",0x60:"‾",
 0x61:"α",0x62:"β",0x63:"χ",0x64:"δ",0x65:"ε",0x66:"φ",0x67:"γ",0x68:"η",0x69:"ι",0x6a:"ϕ",0x6b:"κ",0x6c:"λ",0x6d:"μ",0x6e:"ν",0x6f:"ο",0x70:"π",0x71:"θ",0x72:"ρ",0x73:"σ",0x74:"τ",0x75:"υ",0x76:"ϖ",0x77:"ω",0x78:"ξ",0x79:"ψ",0x7a:"ζ",
 0x7b:"{",0x7c:"|",0x7d:"}",0x7e:"∼",
 0xa3:"≤",0xa5:"∞",0xab:"↔",0xac:"←",0xad:"↑",0xae:"→",0xaf:"↓",0xb0:"°",0xb1:"±",0xb3:"≥",0xb4:"×",0xb5:"∝",0xb6:"∂",0xb7:"•",0xb8:"÷",0xb9:"≠",0xba:"≡",0xbb:"≈",0xbc:"…",
 0xc5:"⊕",0xc6:"∅",0xc7:"∩",0xc8:"∪",0xc9:"⊃",0xca:"⊇",0xcb:"⊄",0xcc:"⊂",0xcd:"⊆",0xce:"∈",0xcf:"∉",0xd0:"∠",0xd1:"∇",0xd6:"√",0xd7:"⋅",0xd8:"¬",0xd9:"∧",0xda:"∨",0xdb:"⇔",0xdc:"⇐",0xdd:"⇑",0xde:"⇒",0xdf:"⇓",
 0xe5:"∑",0xf2:"∫"}
def mapa(t): return "".join(SYM.get(ord(c)-0xf000,c) if 0xf020<=ord(c)<=0xf0ff else c for c in t)
def tem_pua(t): return any(0xf020<=ord(c)<=0xf0ff for c in t)
def desconhecidos(t): return sorted({hex(ord(c)) for c in t if 0xf020<=ord(c)<=0xf0ff and (ord(c)-0xf000) not in SYM})
def _strip(raw):
    """(texto sem marcacao e sem espacos, mapa indice->posicao no raw)"""
    out=[];idx=[];i=0
    while i<len(raw):
        m=re.match(r"<[^>]+>|\{\{[^}]+\}\}|[*\s]+",raw[i:])
        if m: i+=len(m.group(0)); continue
        out.append(raw[i].lower()); idx.append(i); i+=1
    return "".join(out),idx
def _norm(t): return re.sub(r"\s+","",re.sub(r"[*]","",t)).lower()
def insere(raw,lay,ctx=7):
    """raw = texto extraido (sem os simbolos); lay = texto do layout (com U+F0xx). Devolve (novo raw, n inseridos, n sem lugar)"""
    S,idx=_strip(raw); ins=[]; falhas=0
    # corridas de simbolos no layout
    for m in re.finditer(r"[-]+",lay):
        simb="".join(SYM.get(ord(c)-0xf000,"?") for c in m.group(0))
        L=_norm(mapa(re.sub(r"[-]","",lay[:m.start()])))[-ctx:]; Rr=_norm(re.sub(r"[-]","",lay[m.end():]))[:ctx]
        cands=[p for p in range(len(S)+1) if S[max(0,p-len(L)):p]==L and S[p:p+len(Rr)]==Rr] if L or Rr else []
        if len(cands)>1:   # desambigua pela ordem de aparicao no layout
            k=len(re.findall(re.escape(_norm(mapa(re.sub(r"[-]","",lay[:m.start()])))[-ctx:]+""),_norm(mapa(re.sub(r"[-]","",lay[:m.start()])))))-1
            cands=[cands[min(max(k,0),len(cands)-1)]] if False else cands[:1]
        if not cands: falhas+=1; continue
        p=cands[0]; pos=idx[p] if p<len(idx) else len(raw)
        ins.append((pos,simb))
    for pos,simb in sorted(ins,key=lambda x:-x[0]): raw=raw[:pos]+simb+raw[pos:]
    return raw,len(ins),falhas

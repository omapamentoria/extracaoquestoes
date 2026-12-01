#!/usr/bin/env python3
# Leitor de gabarito oficial da UERJ (3 layouts): pares "n  L" em colunas (2016-2022, com cabecalho ESPANHOL/FRANCES/INGLES na coluna)
# e linhas "numeros" + "letras" logo abaixo (2023+). Devolve {(numero, idioma): letra|"anulada"}; idioma = espanhol/francês/inglês ou None.
# Uso: gab_uerj.py <gabarito.pdf>
import re,sys,unicodedata
import pdfplumber
LANG={"ESPANHOL":"espanhol","FRANCÊS":"francês","FRANCES":"francês","INGLÊS":"inglês","INGLES":"inglês"}
def _anula(t): return t.upper() in ("LADA","ANU","ANULADA","ANULADO","NULA") or t.lower().startswith("anulad")
def le(pdf,cor=None):
    p=pdfplumber.open(pdf).pages[0]; ws=p.extract_words(keep_blank_chars=False)
    for w in ws: w["cx"]=(w["x0"]+w["x1"])/2
    ints=[w for w in ws if re.fullmatch(r"\d{1,2}",w["text"]) and 1<=int(w["text"])<=60]
    letras=[w for w in ws if re.fullmatch(r"[A-E]",w["text"]) or _anula(w["text"])]
    heads=[w for w in ws if re.fullmatch(r"[A-ZÀ-Ú]{5,}",w["text"]) and w["text"] not in ("GABARITO","UNIVERSIDADE","ESTADUAL","VESTIBULAR","UERJ")]
    g={}
    for t in ints:
        par=None
        mesmos=[l for l in letras if abs(l["top"]-t["top"])<3 and 0<=l["x0"]-t["x1"]<40 and not any(abs(i["top"]-t["top"])<3 and t["x1"]<i["x0"]<l["x0"] for i in ints)]
        if mesmos: par=min(mesmos,key=lambda l:l["x0"]-t["x1"]); formato="par"
        else:
            abaixo=[l for l in letras if 4<l["top"]-t["top"]<26 and abs(l["cx"]-t["cx"])<9]
            if not abaixo: continue
            par=min(abaixo,key=lambda l:(l["top"]-t["top"])+abs(l["cx"]-t["cx"])); formato="linha"
        v="anulada" if _anula(par["text"]) else par["text"]
        if formato=="par": hs=[h for h in heads if h["top"]<t["top"]-2 and abs(h["cx"]-t["cx"] if "cx" in h else (h["x0"]+h["x1"])/2-t["cx"])<45]
        else: hs=[h for h in heads if h["top"]<t["top"]-2 and h["x0"]<=t["x0"]+8]
        idi=None
        if hs:
            h=max(hs,key=lambda h:(round(h["top"]),h["x0"]))
            idi=LANG.get(h["text"])
        g[(int(t["text"]),idi)]=v
    return g
if __name__=="__main__":
    g=le(sys.argv[1]); print(len(g)); print(sorted(g.items(),key=lambda kv:(str(kv[0][1]),kv[0][0])))

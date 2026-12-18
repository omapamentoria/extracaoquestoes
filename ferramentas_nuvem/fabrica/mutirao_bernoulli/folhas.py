#!/usr/bin/env python3
# Folhas de gabarito por (ano, volume) do simulado, lidas do proprio PDF (cabecalho "VOLUME n" quando existe, senao a
# pasta); nao pelo vinculo do catalogo, que troca dias/volumes em alguns casos (ex.: gab. do vol. 6/2023 dia 2 esta na pasta 05).
import sys,json,os,re
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import gab_bernoulli as g, pymupdf
def vol_pasta(conj):
    nome=conj.split("/")[-1]
    if "EXTRA" in nome.upper(): return "extra"
    m=re.search(r"(?<![\dA-Za-z])(\d{1,2})(?![\dA-Za-z])",nome)
    return str(int(m.group(1))) if m else None
def ano_pasta(conj):
    m=re.search(r"B3rn0 (20\d\d)",conj); return m.group(1) if m else None
def chave(pid): c=CAT[pid]; return (ano_pasta(c["conjunto"]),vol_pasta(c["conjunto"]))
CACHE=R+"/_fabrica_tmp/bern_folhas.json"
_c=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def le_pid(p):
    if p in _c:
        r=_c[p]; r["folhas"]={k:{int(n):l for n,l in v.items()} for k,v in r.get("folhas",{}).items()}; return r
    f=R+"/"+CAT[p]["caminho"]
    if not os.path.exists(f): r={"pid":p,"erro":"sem arquivo"}
    else:
        try:
            t=pymupdf.open(f)[0].get_text().replace("\n"," ")
            res,info=g.le(f)
            m=re.search(r"VOLUME\s+(\w+)",t); a=re.search(r"SIMULADO ENEM\s*-?\s*(20\d\d)",t)
            vh=None
            if m: vh="extra" if m.group(1).upper()=="EXTRA" else str(int(m.group(1))) if m.group(1).isdigit() else None
            r={"pid":p,"tipo":CAT[p]["papel"],"arquivo":CAT[p]["arquivo"],"vol_cab":vh,"ano_cab":a.group(1) if a else None,
               "folhas":{f"{k[0]}|{k[1]}":v for k,v in res.items()}}
        except Exception as e: r={"pid":p,"erro":str(e)}
    _c[p]=r; json.dump(_c,open(CACHE,"w"),ensure_ascii=False); return le_pid(p)
INDICE={}
def _monta():
    for p,c in CAT.items():
        if c.get("instituicao")=="Bernoulli" and c.get("papel") in ("gabarito","resolucao"):
            r=le_pid(p)
            if "erro" in r: continue
            ano,vol=chave(p)
            ano=r.get("ano_cab") or ano; vol=r.get("vol_cab") or vol
            INDICE.setdefault((ano,vol),[]).append(r)
_monta()
import resolucao as _RS
_rc=R+"/_fabrica_tmp/bern_resol.json"
_rcache=json.load(open(_rc)) if os.path.exists(_rc) else {}
def resol(pid_gab):
    """{(num, idioma): letra} lido do TEXTO da resolucao oficial (mesmo PDF da folha ou PDF de resolucao)"""
    if pid_gab not in _rcache:
        _rcache[pid_gab]={f"{n}|{i}":l for (n,i),l in _RS.le(R+"/"+CAT[pid_gab]["caminho"]).items()}
        json.dump(_rcache,open(_rc,"w"))
    return {(int(k.split("|")[0]),None if k.split("|")[1]=="None" else k.split("|")[1]):v for k,v in _rcache[pid_gab].items()}
def acha_res(pid_prova,numero,idioma=None):
    out=[]
    for r in folhas_de(pid_prova):
        rs=resol(r["pid"])
        for (n,i),l in rs.items():
            if n==numero and (i is None or idioma is None or i==idioma): out.append((r["pid"],l))
    return out
def folhas_de(pid_prova): return INDICE.get(chave(pid_prova),[])
def acha(pid_prova,numero,idioma=None):
    """[(pid_gab, tipo, letra)] para o numero; folhas de idioma so valem para 1-5 e para o idioma da questao; '?' = sem marca"""
    out=[]
    for r in folhas_de(pid_prova):
        for k,v in r["folhas"].items():
            idi=k.split("|")[1]; idi=None if idi=="None" else idi
            l=v.get(numero)
            if not l or "?" in l: continue
            if idi and numero<=5 and idioma and idi!=idioma: continue
            if idi is None and numero<=5 and idioma=="espanhol" and any(kk.endswith("|espanhol") for kk in r["folhas"]): continue   # folha 1 sem rotulo = versao em ingles quando existe a folha de espanhol
            out.append((r["pid"],r["tipo"],l))
    return out

def sem_marca(pid_prova,numero,idioma=None):
    """True se a folha tem a linha do numero SEM bolinha marcada (candidata a anulada)"""
    for r in folhas_de(pid_prova):
        for k,v in r["folhas"].items():
            idi=k.split("|")[1]; idi=None if idi=="None" else idi
            if idi and numero<=5 and idioma and idi!=idioma: continue
            if v.get(numero)=="?": return True
    return False
def texto_res(pid_prova,numero,idioma=None):
    out=""
    for r in folhas_de(pid_prova):
        b=_RS.blocos(R+"/"+CAT[r["pid"]]["caminho"]).get((numero,idioma if numero<=5 else None))
        if b: out+=b["texto"]
    return out

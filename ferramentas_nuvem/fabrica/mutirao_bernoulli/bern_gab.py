#!/usr/bin/env python3
# Gabarito dos simulados Bernoulli para o roda_lote.py: folha oficial da casa (mesmo ano e volume), leitura A (vetores) e B (pixels)
# tem que dar igual; letra de questao com idioma so entra para o idioma certo. Devolve (info, erros).
import sys,re,os
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import folhas as F, gab_bernoulli as g
def dia_da_prova(qs):
    ns=[x["numero"] for x in qs]
    return 1 if ns and max(ns)<=90 else 2 if ns and min(ns)>=91 else None
def confere_b(pid_gab):
    """leitura B (pixels) igual a leitura A (vetores) para a folha (linha sem marca: A le "?", B pode nem achar a linha)"""
    f=R+"/"+CAT[pid_gab]["caminho"]; a,_=g.le(f); b=g.le_b(f)
    if set(a)!=set(b): return False
    for k in a:
        for n,l in a[k].items():
            if l=="?": continue
            if b[k].get(n)!=l: return False
        if any(n not in a[k] and b[k][n]!="?" for n in b[k]): return False
    return True
def aplica(qs,pid,fix=None):
    fix=fix or {}
    erros=[]; info={}
    dia=dia_da_prova(qs)
    if not dia: return info,[f"numeracao estranha ({min(x['numero'] for x in qs)}-{max(x['numero'] for x in qs)})"]
    folhas=F.folhas_de(pid)
    if not folhas: return info,["sem folha de gabarito para (ano, volume) da pasta"]
    for r in folhas:
        if r["folhas"] and not confere_b(r["pid"]): erros.append(f"folha {r['pid']}: leitura A (vetores) e B (pixels) diferem")
    n_ok=0; conf=[]; usados=set(); anuladas=[]; duvida=[]; conf2=[]; so_folha=[]
    for x in qs:
        ach=F.acha(pid,x["numero"],x.get("idioma"))
        letras={a[2] for a in ach}
        if not letras and F.sem_marca(pid,x["numero"],x.get("idioma")) and re.search(r"(?i)anulad|n[ãa]o possui gabarito",F.texto_res(pid,x["numero"],x.get("idioma"))):
            x["gabarito"]=None; x["anulada"]=True; usados.add("anulada"); n_ok+=1; anuladas.append(x["numero"]); continue   # linha sem bolinha + resolucao oficial diz "Questao anulada"
        if not letras: x["gabarito"]=None; continue
        if len(letras)>1: conf.append((x["numero"],sorted(letras),[a[0] for a in ach])); continue
        L=letras.pop(); rs={a[1] for a in F.acha_res(pid,x["numero"],x.get("idioma"))}
        if rs and L!="anulada" and L not in rs:   # folha x texto da resolucao oficial discordam: so vale decisao a mao (correcoes "_bern_gab": {origem: letra|"anulada"})
            if x["id"] in fix: L=fix[x["id"]]
            else: duvida.append((x["id"],L,sorted(rs))); x["gabarito"]=None; continue
        elif x["id"] in fix: L=fix[x["id"]]
        (conf2 if rs else so_folha).append(x["id"])
        x["gabarito"]=None if L=="anulada" else L; x["anulada"]=(L=="anulada"); usados.update(a[0] for a in ach); n_ok+=1
        x["alertas"]=[w for w in x.get("alertas",[]) if w!="sem gabarito"]
    if n_ok<40: erros.append(f"folha de gabarito sem marcas legiveis ({n_ok} questoes) — folha escaneada/sem camada vetorial: fora (OCR depois)")
    if conf: erros.append(f"folhas discordam entre si em {len(conf)} questoes: {conf[:5]}")
    faixa=range(1,91) if dia==1 else range(91,181)
    achadas={x["numero"] for x in qs}
    info={"dia":dia,"folhas":sorted(usados),"conferidas":n_ok,"nao_extraidas":[n for n in faixa if n not in achadas],"sem_letra":[x["numero"] for x in qs if x.get("gabarito") is None and not x.get("anulada")],"duvida":duvida,"anuladas":anuladas,"conf_resolucao":len(conf2),"so_folha":len(so_folha)}
    return info,erros

# Rotulos do simulado Bernoulli por PDF de prova (ano, volume, dia) e nome unico da prova completa.
import sys,os,json,re
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem",R+"/ferramentas_nuvem/fabrica/mutirao_bernoulli"]
from catalogo import CAT
import folhas as F
def meta(pid):
    c=CAT[pid]; ano,vol=F.chave(pid)
    f=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}/questoes.json"
    ns=[x["numero"] for x in json.load(open(f))]
    dia="1" if max(ns)<=90 else "2"
    return {"ano":ano,"simulado_n":vol,"dia":dia,"edicao":f"Simulado Bernoulli {vol}","nome":f"Bernoulli {ano} simulado {vol} - dia {dia}"}

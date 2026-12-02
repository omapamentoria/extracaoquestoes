#!/usr/bin/env python3
# Questoes extraidas cujo enunciado cita um texto/figura que nao esta nelas (candidatas a texto-base faltando)
import sys,re,json
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
pid=sys.argv[1]; c=CAT[pid]
qs=json.load(open(f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}/questoes.json"))
RX=re.compile(r"(?i)\b(texto|trecho|fragmento|poema|can[çc][ãa]o|charge|tirinha|cartum|imagem|figura|gr[áa]fico|quadro|tabela|mapa|versos?|excerto|par[áa]grafo|cr[ôo]nica|conto|obra|autor|narrador|eu lírico|eu-lírico|ilustra|an[úu]ncio|fotografia|esquema)\b")
for q in qs:
    e=q["enunciado"]; sem=re.sub(r"\{\{[^}]+\}\}","",e)
    if RX.search(sem[-260:] if len(sem)>260 else sem) and len(sem)<330 and not q["imagens"] and q["numero"]<=48:
        print(q["numero"],len(sem),repr(sem[:140]))

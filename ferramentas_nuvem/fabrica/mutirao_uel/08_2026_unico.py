#!/usr/bin/env python3
# UEL 2026: uma prova só ("UEL 2026 regular - dia 1"). Numeração do caderno de espanhol; as 5 questões de língua (espanhol 31,32,33,37,38)
# ganham idioma; as 5 de inglês (P8241 Q26,33,34,47,49) entram nos mesmos números com idioma "inglês"; as 55 comuns entram uma vez.
import json,re,os,glob
B='/home/user/banco-de-questoes'; P=B+'/final/partes/banco_parte_79.json'; raw=open(P).read(); compact=raw.count("\n")<=1; Q=json.load(open(P))
ESP=[31,32,33,37,38]; ING_ORIG=[26,33,34,47,49]; NOME='UEL 2026 regular - dia 1'
out=[]
for q in Q:
    o=q['origem_texto']
    if o.startswith('P8240-'):
        n=int(o.split('-Q')[1])
        if n in ESP: q['idioma']='espanhol'
        q['prova_completa']=NOME; q['prova_completa_ordem']=str(n); out.append(q)
    elif o.startswith('P8241-'):
        n=int(o.split('-Q')[1])
        if n in ING_ORIG:
            m=ESP[ING_ORIG.index(n)]; q['idioma']='inglês'; q['prova_completa']=NOME; q['prova_completa_ordem']=str(m); q['number']=str(m); out.append(q)
    else: out.append(q)
json.dump(out,open(P,'w'),ensure_ascii=False,**({'separators':(', ',': ')} if compact else {'indent':1}))
print(len(Q),'->',len(out))

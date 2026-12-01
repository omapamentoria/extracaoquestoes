#!/usr/bin/env python3
# Ajustes finais na parte 79 (depois do 06_final.sh): P8108-Q029 recebe o texto-base da Q28; P8104 (2011) fica FORA (numeração/textos-base trocados);
# placeholders de fonte sem texto saem; prova de 2026 ganha o sufixo do idioma; notas de gabarito.
import json,re,os,collections
B='/home/user/banco-de-questoes'; P=B+'/final/partes/banco_parte_79.json'; raw=open(P).read(); compact=raw.count("\n")<=1; Q=json.load(open(P))
by={q['origem_texto']:q for q in Q}
q,f=by['P8108-Q028'],by['P8108-Q029']
if 'Analise a figura 15' not in f['statement']:
    f['statement']=q['statement'].split('Com base no texto, na figura 15')[0].strip()+'\n\n'+f['statement']; f['imagens']=list(q['imagens']); f['tem_imagem']='sim'
Q=[x for x in Q if not x['origem_texto'].startswith('P8104-')]
for x in Q:
    o=x['origem_texto']
    if o.startswith('P8240-') and x.get('prova_completa'): x['prova_completa']='UEL 2026 regular - dia 1 - espanhol'
    if o.startswith('P8241-') and x.get('prova_completa'): x['prova_completa']='UEL 2026 regular - dia 1 - inglês'
    n=len(x.get('fontes') or [])
    for k in ('statement','apos_alternativas'):
        t=x.get(k) or ''; t2=re.sub(r'\n{3,}','\n\n',re.sub(r'\{\{fonte:(\d+)\}\}',lambda m:'' if int(m.group(1))>n else m.group(0),t)).strip()
        if t2!=t: x[k]=t2
json.dump(Q,open(P,'w'),ensure_ascii=False,**({'separators':(', ',': ')} if compact else {'indent':1}))
idof={x['origem_texto']:x['id'] for x in Q}; N={}
for o,t in (('P8122-Q009','Gabarito oficial definitivo da UEL 2015 marca "∗" (pontos atribuídos a todos os candidatos): publicada como anulada.'),
            ('P8128-Q012','Gabarito oficial definitivo da UEL 2017 marca "∗" (pontos atribuídos a todos os candidatos): publicada como anulada.'),
            ('P8108-Q043','Gabarito oficial mantido; a conferência por cálculo da pirâmide hexagonal não bateu com as alternativas — revisar se desejado.'),
            ('P8241-Q042','Gabarito oficial mantido; a conferência por cálculo da pirâmide hexagonal não bateu com as alternativas — revisar se desejado.')):
    if o in idof: N[str(idof[o])]=t
for x in Q:
    if x['origem_texto'].startswith(('P8240','P8241','P8253')): N.setdefault(str(x['id']),'Gabarito oficial divulgado pela UEL (tratado como oficial por decisão do Matheus; pode ser o provisório).')
json.dump(N,open(B+'/final/notas_gabarito_uel.json','w'),ensure_ascii=False,indent=1)
by=collections.defaultdict(list)
for x in Q:
    if x.get('prova_completa'): by[x['prova_completa']].append(x)
for k,v in sorted(by.items()): print(k,len(v),sorted(int(a['prova_completa_ordem']) for a in v)==list(range(1,len(v)+1)))
print('total',len(Q))

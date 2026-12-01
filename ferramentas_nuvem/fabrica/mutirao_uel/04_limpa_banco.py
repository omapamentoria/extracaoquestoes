#!/usr/bin/env python3
# Limpa o lixo de página que a divisão em colunas deixou no texto publicado: marca d'água "RASCUNHO", rodapé "N /" e o número
# total de páginas solto numa linha. Roda DEPOIS do roda_lote.py, direto na parte 79 do banco. Idempotente.
import json,re,sys,collections
P=(sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes')+'/final/partes/banco_parte_79.json'
raw=open(P).read(); compact=raw.count("\n")<=1; Q=json.load(open(P))
WM=re.compile(r'R\s+A\s+S\s+C\s+U\s+N\s+H\s+O[ \t]*\n*')
def solo_por_prova():
    c=collections.defaultdict(collections.Counter)
    for q in Q:
        for t in [q['statement'],q.get('apos_alternativas') or '']+[a['texto'] for a in q['alternativas']]:
            for m in re.finditer(r'(?m)^[ \t]*(\d{1,2})[ \t]*$',t): c[q['origem_texto'].split('-')[0]][m.group(1)]+=1
    return {p:{n for n,k in cc.items() if k>=8} for p,cc in c.items()}
SOLO=solo_por_prova(); n=0
def limpa(t,solo,num=0):
    o=t
    t=WM.sub('',t)
    t=re.sub(r'(?m)^[ \t]*\d{1,2} /[ \t]*(?:\n|$)','',t)           # rodapé "12 /" sozinho
    t=re.sub(r'(?m)^[ \t]*\d{1,2} / ?(?=\S)','',t)                  # rodapé colado no início da linha
    t=re.sub(r'(?<=\S) \d{1,2} / (?=[a-zà-ú])',' ',t)               # rodapé no meio da frase
    for s in solo: t=re.sub(r'(?m)^[ \t]*%s[ \t]*(?:\n|$)'%s,'',t)
    if num: t=re.sub(r'(?m)^[ \t]*%d (?=[A-ZÀ-Úa-zà-ú“"(])'%num,'',t)      # número da própria questão colado no início do enunciado
    t=re.sub(r'\n{3,}','\n\n',t); t=re.sub(r'(?m)[ \t]+$','',t) if False else t
    return t.strip() if t!=o else o
for q in Q:
    solo=SOLO.get(q['origem_texto'].split('-')[0],set())
    for k in ('statement','apos_alternativas'):
        if q.get(k): 
            v=limpa(q[k],solo,int(q['origem_texto'].split('-Q')[1]))
            if v!=q[k]: q[k]=v; n+=1
    for a in q['alternativas']:
        v=limpa(a['texto'],solo,0)
        if v!=a['texto']: a['texto']=v; n+=1
json.dump(Q,open(P,'w'),ensure_ascii=False,**({'separators':(', ',': ')} if compact else {'indent':1}))
print('campos limpos',n,'números soltos por prova',SOLO)

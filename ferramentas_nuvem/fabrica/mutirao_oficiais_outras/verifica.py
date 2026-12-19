import json,re,os
C=json.load(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_a.json'))
for o,e in C.items():
    if o=='_fora': continue
    f=f'/home/user/extracaoquestoes/_banco/pendentes/oficiais_outras/{o}.json'
    if not os.path.exists(f): continue
    d=json.load(open(f)); st=d['statement']
    for a,b in e.get('statement_sub',[]):
        ms=[m for m in re.finditer(a,st) if m.group(0)]
        if not ms and (a in (r"\A",r"\Z")): ms=[re.search(a,st)]
        if len(ms)!=1: print('PROBLEMA stmt',o,a[:60],len(ms)); continue
        m=ms[0]; st=st[:m.start()]+b+st[m.end():]
    al={x['letra']:x['texto'] for x in d['alternativas']}
    for L,ps in e.get('alt_sub',{}).items():
        for a,b in (ps if ps and isinstance(ps[0],list) else [ps]):
            if len(re.findall(a,al.get(L,'')))!=1: print('PROBLEMA alt',o,L)
print('verificado',len(C))

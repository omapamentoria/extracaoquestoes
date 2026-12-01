import json,re,sys
yr={"P7441":2020,"P7443":2023,"P7449":2023,"P7452":2024,"P7459":2024,"P7461":2025,"P7467":2026,"P7470":2026,"P7475":2027}
for p in (sys.argv[1:] or yr):
    d=f'/home/user/extracaoquestoes/_banco/questoes/Unisa (Santo Amaro)/{yr[p]}/{p}/'
    tb=json.load(open(d+'textos_base.json')); q=json.load(open(d+'questoes.json')); nl=json.load(open(d+'textos_nao_ligados.json'))
    lig={}
    for x in q:
        for t in x['textos_base_ids']: lig.setdefault(t,[]).append(x['numero'])
    print(p,'NL',[(n.get('id'),str(n)[:100]) for n in nl])
    for t in tb: print('  ',t['id'],lig.get(t['id']),len(t['texto']),'img',len(t.get('imagens',[])),'|',re.sub(r'\s+',' ',t['texto'])[:90])
    print('   sem tb:',[x['numero'] for x in q if not x['textos_base_ids'] and x['numero']<11 or (not x['textos_base_ids'] and x['numero']>30)])

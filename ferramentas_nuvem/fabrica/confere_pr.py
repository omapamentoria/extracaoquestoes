#!/usr/bin/env python3
"""Confere um PR de banca no clone do Banco-de-questoes (rodar na raiz do clone, no ramo do PR).
Uso: python3 confere_pr.py ID_MIN ID_MAX     (faixa de ids da banca, ex.: 1950000 1969999)
Confere: ids únicos no banco inteiro, gabarito A-E/anulada, classificação até subassunto,
ordem 1..N inteira por prova (repetição só inglês+espanhol), nota_revisao não-texto."""
import json, glob, sys, collections
lo, hi = int(sys.argv[1]), int(sys.argv[2])
allq = [x for f in glob.glob('final/partes/*.json') for x in json.load(open(f))]
dups = sum(1 for v in collections.Counter(x['id'] for x in allq).values() if v > 1)
q = [x for x in allq if lo <= int(x['id']) <= hi]
print(f"banco: {len(allq)} questões | ids repetidos no banco: {dups}")
print(f"faixa {lo}-{hi}: {len(q)} questões | gabaritos: {dict(collections.Counter(x.get('gabarito') for x in q))}")
print("sem subassunto_codigo:", sum(1 for x in q if not x.get('subassunto_codigo')))
print("nota_revisao em texto:", sum(1 for x in q if isinstance(x.get('nota_revisao'), str)))
g = collections.defaultdict(list)
for x in q:
    g[x.get('prova_completa')].append((x.get('prova_completa_ordem'), x.get('idioma')))
for k, v in g.items():
    if k is None:
        print(f"  (soltas, sem prova_completa): {len(v)}"); continue
    o = collections.Counter(a for a, b in v)
    rep = [a for a, n in o.items() if n > 1]
    ok_rep = all(sorted(str(b) for a, b in v if a == r) == ['espanhol', 'inglês'] for r in rep)
    ok = sorted(set(o)) == list(range(1, len(o) + 1)) and ok_rep and all(isinstance(a, int) for a, b in v)
    print(f"  {'OK ' if ok else 'PROBLEMA'} {k}: {len(v)}")

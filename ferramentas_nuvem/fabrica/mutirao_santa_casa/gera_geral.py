# Varre o banco_parte_44.json já publicado e anota (geral_subs.json) as trocas de texto para defeitos de quebra de linha:
#   "pala-\n\nvra" (palavra partida em dois parágrafos) e "de-* *senvolvimento" (itálico partido). Só acrescenta (união).
import json,re,os,sys
B='/home/user/banco-de-questoes/final/partes/banco_parte_44.json'; F=os.path.dirname(os.path.abspath(__file__))+'/geral_subs.json'
d=json.load(open(B)); d=d if isinstance(d,list) else d.get('questoes',d)
S=json.load(open(F)) if os.path.exists(F) else {}
def textos(q): return [q['statement'],q.get('apos_alternativas') or '']+[a['texto'] for a in q['alternativas']]
for q in d:
    o=q['origem_texto']; ach=set()
    for t in textos(q):
        for m in re.finditer(r'[a-zà-ú]+-\n\n[a-zà-ú]+(?:-[a-zà-ú]+)?',t): ach.add((m.group(0),re.sub(r'-\n\n','',m.group(0),count=1)))
        for m in re.finditer(r'[a-zà-ú]+-\n\n-[a-zà-ú]+',t): ach.add((m.group(0),m.group(0).replace('-\n\n-','-')))
        for m in re.finditer(r'[a-zà-ú]+-\* \*[a-zà-ú]+',t): ach.add((m.group(0),re.sub(r'-\* \*','',m.group(0))))
    for a,b in ach:
        if b.count('-')==0 or True: S.setdefault(o,[]); 
        if [re.escape(a),b] not in S[o]: S[o].append([re.escape(a),b])
json.dump(S,open(F,'w'),ensure_ascii=False,indent=1); print(sum(len(v) for v in S.values()),'trocas em',len(S),'questões')

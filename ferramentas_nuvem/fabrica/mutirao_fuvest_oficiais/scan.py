#!/usr/bin/env python3
# scan.py <parte.json> [...]: varredura de defeitos nas questoes publicadas (lixo, alternativas, notas coladas, imagens soltas)
import json,re,collections,sys
c=collections.Counter()
for fn in sys.argv[1:]:
    d=json.load(open(fn)); d=d if isinstance(d,list) else d.get('questoes',d)
    for q in d:
        if not str(q.get('origem_texto','')).startswith(('P77','P10','P11')) and 'FUVEST' not in str(q.get('vestibular','')): continue
        st=q['statement']; o=q['origem_texto']; ap=q.get('apos_alternativas') or ''; al=q['alternativas']
        def f(k,m=''): print(k,o,m); c[k]+=1
        if not st.strip(): f('ENUNC-VAZIO')
        if re.match(r'[a-zà-ú]',st.strip()): f('INICIA-MINUSC',st[:50])
        if len(al)!=5: f('ALT!=5',len(al))
        for a in al:
            if not a['texto'].strip(): f('ALT-VAZIA',a['letra'])
            if re.search(r'Note e adote|\(cid:',a['texto']): f('ALT-NOTE',a['letra'])
        if re.search(r'\(cid:|[\uf000-\uf8ff]|\*\*#',st+ap): f('LIXO')
        if re.search(r'<sup>[−-]</sup><sup>',st+ap+' '.join(a['texto'] for a in al)): f('SUP-MENOS')
        if re.search(r'\{\{img:\d+\}\}\s*$',ap): f('IMG-NO-APOS')
        if q.get('prova_completa') is None: f('SEM-PROVA-COMPLETA')
        if re.search(r'(?i)figura|gr[aá]fico|mapa|imagem|charge|tirinha|esquema|foto|quadro|tabela',st) and not re.search(r'\{\{img:\d+\}\}|\|---',st+ap+' '.join(a['texto'] for a in al)) and not q.get('imagens') : f('CITA-FIGURA-SEM-IMG')
print(c)

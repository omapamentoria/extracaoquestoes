#!/usr/bin/env python3
# Confere se o texto publicado de cada questão é o que vem logo depois do rótulo do número no PDF (pega ids deslocados). Uso: 04_confere_numeros.py <Banco> PID...
import json,glob,re,subprocess,sys,unicodedata
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
B=sys.argv[1]
norm=lambda s:re.findall(r'[a-z0-9]{3,}',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
Q={}
for f in glob.glob(B+'/final/partes/*.json'):
    for q in json.load(open(f)):
        if (q.get('origem_texto') or '').startswith('P9'): Q[q['origem_texto']]=q
for p in sys.argv[2:]:
    t=subprocess.run(['pdftotext','-raw',R+'/'+CAT[p]['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','')
    t=re.sub(r'-\n(?=[a-zà-ú])','',t); L=t.split('\n'); bad=[]
    for o,q in sorted(Q.items()):
        if not o or not o.startswith(p+'-'): continue
        n=int(re.match(r'.*-Q(\d+)',o).group(1)); full=set(norm(q['statement']+' '+' '.join(a['texto'] for a in q['alternativas'])+' '+(q.get('apos_alternativas') or '')))
        best=0
        for i,l in enumerate(L):
            if l.strip().lstrip('0')==str(n) and re.fullmatch(r'0?\d{1,2}',l.strip()):
                w=norm(' '.join(L[i+1:i+8]))[:25]
                if w: best=max(best,sum(x in full for x in w)/len(w))
        if best<0.6: bad.append((o,round(best,2)))
    print(p,'suspeitas:',bad)

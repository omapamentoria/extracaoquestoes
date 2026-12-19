# Hífen de quebra de linha (simulados Hexag): para cada palavra "a-b" das pendentes "hífen", confere no texto do PDF:
# se "a-b" aparece com hífen no PDF, fica; se só "ab" aparece, o hífen era da quebra e sai. Uso: hifens.py <lote>  (grava correcoes/<lote>.json)
import json,glob,re,subprocess,sys,ast,os
R='/home/user/extracaoquestoes'; LOTE=sys.argv[1]; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/{LOTE}.json'
sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
C=json.load(open(CF)) if os.path.exists(CF) else {}
TX={}
def txt(pid):
    if pid not in TX:
        c=CAT[pid]; TX[pid]=re.sub(r'\s+',' ',subprocess.run(['pdftotext',R+'/'+c['caminho'],'-'],capture_output=True,text=True).stdout).lower()
    return TX[pid]
n_ok=n_sub=n_q=0
for f in sorted(glob.glob(f'{R}/_banco/pendentes/{LOTE}/P*.json')):
    d=json.load(open(f)); ms=ast.literal_eval(d['motivos']) if isinstance(d['motivos'],str) else d['motivos']
    if not any(m['tipo']=='hífen' for m in ms): continue
    alts=d['alternativas'] if not isinstance(d['alternativas'],str) else ast.literal_eval(d['alternativas'])
    t=d['statement']+' '+' '.join(a['texto'] for a in alts)+' '+d.get('apos_alternativas','')
    pares=[]; T=txt(d['prova'])
    for tok in sorted(set(re.findall(r'[A-Za-zÀ-ÿ]+-[a-zà-ÿ]+',t))):
        a=tok.lower(); j=a.replace('-','')
        if a in T: continue
        if j in T: pares.append((tok,tok.replace('-','')))
        else: print('?',d['origem'],tok)
    e=C.setdefault(d['origem'],{})
    if pares:
        e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'hífen de quebra de linha desfeito (conferido no texto do PDF): '+', '.join(a+' → '+b for a,b in pares)
        e.setdefault('texto_sub',[]); [e['texto_sub'].append([a,b]) for a,b in pares if [a,b] not in e['texto_sub']]; n_sub+=1
    else:
        e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'hífens conferidos no texto do PDF: todos são da palavra, nenhum de quebra'; n_ok+=1
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
print('hífen: questões com troca',n_sub,'| só conferidas',n_ok)

# Hífen de quebra de linha: para cada palavra "a-b" das pendentes "hífen", confere no texto do PDF (pdftotext junta
# as palavras quebradas): se "a-b" aparece com hífen, fica; se só "ab" aparece, o hífen era da quebra e sai.
import json,glob,re,subprocess,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/mutirao_urca') if False else None
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca')
from fc import addsub,R
import hif
sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
TX={}
def txt(pid):
    if pid not in TX:
        c=CAT[pid]; TX[pid]=re.sub(r'\s+',' ',subprocess.run(['pdftotext',R+'/'+c['caminho'],'-'],capture_output=True,text=True).stdout).lower()
    return TX[pid]
for f in sorted(glob.glob(R+'/_banco/pendentes/urca/*.json')):
    if re.search(r'P97(32|36)-',f): continue   # 2023 dia 2: acentos soltos, tratados em 02_acentos.py
    d=json.load(open(f))
    if not any(m['tipo']=='hífen' for m in d['motivos']): continue
    t=d['statement']+' '+' '.join(a['texto'] for a in d['alternativas'])+' '+d.get('apos_alternativas','')
    pares=[]
    for tok in sorted(set(re.findall(r'[A-Za-zÀ-ÿ]+-[a-zà-ÿ]+',t))):
        T=txt(d['prova']); a=tok.lower(); j=a.replace('-','')
        if a in T: continue
        if j in T:
            if hif.junta(tok): pares.append((tok,tok.replace('-','')))
        else: print('?',d['origem'],tok)
    if pares: addsub(d['origem'],'hífen de quebra de linha desfeito (conferido no texto do PDF): '+', '.join(a+' → '+b for a,b in pares),*pares)
    else: addsub(d['origem'],'hífens conferidos no texto do PDF: todos são da palavra, nenhum de quebra')

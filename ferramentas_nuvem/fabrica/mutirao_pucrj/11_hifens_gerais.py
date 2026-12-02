# Hífen de quebra de linha que ficou no texto ("Qua-\n\ndruplicando", "ciclo- -hexeno") e que o extrator não marcou como pendente.
# Confere no texto do PDF: se a palavra existe emendada, emenda; se existe com hífen, mantém o hífen.
import sys,json,re,subprocess
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj','/home/user/extracaoquestoes/ferramentas_nuvem/enem']
from catalogo import CAT
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/pucrj.json'
Q=json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_111.json')); C=json.load(open(CF))
TX={}
def txt(pid):
    if pid not in TX:
        caminhos=[CAT[pid]['caminho']]
        if pid=='P6789' or True: pass
        TX[pid]=' '.join(re.sub(r'\s+',' ',subprocess.run(['pdftotext',R+'/'+c,'-'],capture_output=True,text=True).stdout).lower() for c in caminhos)
        TX[pid]=re.sub(r'(\w)- (\w)',lambda m:m.group(0),TX[pid])
    return TX[pid]
P1=re.compile(r"([A-Za-zÀ-ÿ]{1,})-\n\n([a-zà-ÿ]{1,})"); P2=re.compile(r"([A-Za-zÀ-ÿ]{2,})- -([a-zà-ÿ]{1,})")
n=0
for x in Q:
    o=x['origem_texto']; pid=o.split('-')[0]
    al=eval(x['alternativas']) if isinstance(x['alternativas'],str) else x['alternativas']
    campos=[x['statement'],x.get('apos_alternativas','')]+[a['texto'] for a in al]
    T=txt(pid); subs=[]
    for t in campos:
        for m in P1.finditer(t or ''):
            a,b=m.group(1),m.group(2); j=(a+b).lower(); h=(a+'-'+b).lower()
            # hífen de quebra: o PDF tem "a-" ao fim de linha e "b" no começo da seguinte; pdftotext emenda como "a- b"; palavra emendada existe?
            novo=a+b if (re.search(r'\b'+re.escape(j)+r'\b',T) and not re.search(r'\b'+re.escape(h)+r'\b',T)) else (a+'-'+b if re.search(r'\b'+re.escape(h)+r'\b',T) else None)
            if novo is None: print('?',o,m.group(0).replace('\n','|')); continue
            subs.append([re.escape(m.group(0)),novo])
        for m in P2.finditer(t or ''):
            subs.append([re.escape(m.group(0)),m.group(1)+'-'+m.group(2)])
    if subs:
        e=C.setdefault(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'hífen de quebra de linha desfeito (conferido no texto do PDF): '+', '.join(s[1] for s in subs)
        e.setdefault('texto_sub',[]); e['texto_sub']+=[s for s in subs if s not in e['texto_sub']]; n+=1
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print('questões com hífen corrigido:',n)

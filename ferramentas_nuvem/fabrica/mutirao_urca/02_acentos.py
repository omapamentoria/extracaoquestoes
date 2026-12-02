# 2023.1 e 2023.2 (dia 2): acentos soltos do LaTeX (acentos.py). Para TODAS as questoes das duas provas grava o texto_sub que cola os acentos;
# nas pendentes de hifen, depois confere o hifen no texto do PDF ja com acentos certos. Roda depois do 01_hifens.py (que pula essas duas provas).
import json,glob,re,subprocess,sys,collections
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_urca'); sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem']
from fc import add,addsub,_l,R
from catalogo import CAT
import acentos,hif
def texto(x): return (x['enunciado'] or '')+' || '+' | '.join(a.get('texto','') if isinstance(a,dict) else str(a) for a in (x['alternativas'] if isinstance(x['alternativas'],list) else x['alternativas'].values()))+' || '+(x.get('apos_alternativas') or '')
for pid in ['P9732','P9736']:
    D,_=acentos.dicionario(R+'/'+CAT[pid]['caminho'])
    T=re.sub(r'\s+',' ',subprocess.run(['pdftotext',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout)
    Tsk=acentos.skel(T)   # so as letras (sem acento): o hifen da quebra de linha se decide pelo texto do PDF; os acentos ja vem certos do texto da questao
    q=json.load(open(glob.glob(f'{R}/_banco/questoes/URCA/*/{pid}/questoes.json')[0]))
    pend={json.load(open(f))['origem'] for f in glob.glob(f'{R}/_banco/pendentes/urca/{pid}-*.json') if any(m['tipo']=='hífen' for m in json.load(open(f))['motivos'])}
    for x in q:
        o=f"{pid}-Q{x['numero']:03d}"; t=texto(x); t2,falhas,ops=acentos.aplica(t,D)
        if falhas: print('FALHA',o,falhas); continue
        e=_l().setdefault(o,{}) if False else None
        if ops: addsub(o,'acentos soltos do PDF (LaTeX) colados na letra pelo desenho da página (mesma posição horizontal), palavra certa única no próprio PDF',*[(a,b) for a,b in ops])
        if o in pend:
            pares=[]
            for tok in sorted(set(re.findall(r'[A-Za-zÀ-ÿ]+-[a-zà-ÿ]+',t2))):
                a=acentos.skel(tok); j=a.replace('-','')
                if a in Tsk: continue
                if j in Tsk:
                    if hif.junta(tok): pares.append((tok,tok.replace('-','')))
                else: print('?',o,tok)
            if pares: addsub(o,'hífen de quebra de linha desfeito (conferido no texto do PDF): '+', '.join(a+' → '+b for a,b in pares),*pares)
            else: addsub(o,'hífens conferidos no texto do PDF: todos são da palavra, nenhum de quebra')

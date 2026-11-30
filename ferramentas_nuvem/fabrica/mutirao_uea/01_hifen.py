# Mutirão UEA, passo 1: hífens de quebra de linha (confere cada palavra no texto cru do PDF: hífen no meio da linha = da palavra)
import json,glob,re,subprocess,sys
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
from catalogo import CAT
import mutirao_util as U
raw={}
def txt(pid):
    if pid not in raw: raw[pid]=subprocess.run(['pdftotext','-raw','/home/user/extracaoquestoes/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout
    return raw[pid]
ESP={'enro-lava-me':'enrolava-me','des-ligá-la':'desligá-la','exce-tuando':'excetuando'}
for f in sorted(glob.glob('/home/user/extracaoquestoes/_banco/pendentes/uea/*.json')):
    d=json.load(open(f))
    if 'hífen' not in [m['tipo'] for m in d['motivos']]: continue
    t=txt(d['prova']); o=d['origem']
    s=d['statement']+' '+d.get('apos_alternativas','')+' '+' '.join(a['texto'] for a in d['alternativas'])
    pares=[]
    for w in sorted(set(re.findall(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)+",s))):
        a,b=w.split('-',1)
        mid=re.search(re.escape(w),t) is not None; brk=re.search(re.escape(a)+r"-\n"+re.escape(b),t) is not None
        if w in ESP: pares.append((w,ESP[w]))
        elif brk and not mid: pares.append((w,w.replace('-','')))
        elif w=='exce-tuando-se': pares.append(('exce-tuando','excetuando'))
    if pares: U.subs('uea',o,pares,'hífen de quebra de linha conferido no texto do PDF (palavra sem hífen: '+', '.join(b for a,b in pares)+'); hífens de ênclise/composto mantidos')
    else: U.marca('uea',o,'hífens conferidos no texto do PDF: todos são da palavra (ênclise/composto)')

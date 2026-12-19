import os,sys,json,re,subprocess
os.environ['CORR_FILE']='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_uss.json'
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
sys.path.insert(0,'/tmp/claude-0/s/304092147065/scratchpad')
from mutirao_util import *
from pdfs import pdf
L='oficiais_outras_uss'
R='/home/user/extracaoquestoes'
IMG=R+'/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_uss_img'
os.makedirs(IMG,exist_ok=True)
CF=os.environ['CORR_FILE']
def crop(o,page,box,nome,dpi=200):
    pid=o.split('-')[0]; k=dpi/130; x0,y0,x1,y1=[int(v*k) for v in box]
    p=f'{IMG}/{o}_{nome}'
    subprocess.run(['pdftoppm','-r',str(dpi),'-png','-f',str(page),'-l',str(page),'-x',str(x0),'-y',str(y0),'-W',str(x1-x0),'-H',str(y1-y0),'-singlefile',pdf(pid),p],check=True)
    return p+'.png'
def pend(o): return json.load(open(f'{R}/_banco/pendentes/{L}/{o}.json'))
def upd(o,**kw):
    c=json.load(open(CF)); e=c.get(o,{})
    mot=kw.pop('motivo',None)
    if mot: e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+mot
    for k,v in kw.items(): e[k]=v
    c[o]=e; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def prefixo(o,texto,motivo,extra=None):
    """texto-base no começo do enunciado de outra questão (extra = recortes {{imgx:N}} usados no texto)"""
    c=json.load(open(CF)); e=c.get(o,{})
    e.setdefault('statement_sub',[]).insert(0,[r'\A',texto.replace('\\','\\\\')+'\n\n'])
    e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    if extra: e.setdefault('imagens_extra',[]).extend(extra)
    c[o]=e; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def st_sub(o,rx,rep,motivo=''):
    c=json.load(open(CF)); e=c.get(o,{}); e.setdefault('statement_sub',[]).append([rx,rep])
    if motivo: e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    c[o]=e; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def base_de(o,corta=None,fim=None,ini=None,fix=()):
    """pega o apos_alternativas de `o`, limpa; corta = regex do início que se descarta (tudo antes), fim = regex a partir de onde se descarta"""
    t=limpa_base(pend(o)['apos_alternativas']).strip()
    if corta: m=re.search(corta,t,re.S); assert m,(o,corta); t=t[m.start():]
    if fim: m=re.search(fim,t,re.S); assert m,(o,fim); t=t[:m.start()]
    for a,b in fix: assert a in t,(o,a); t=t.replace(a,b)
    t=re.sub(r'\n+LINGUAGENS( ESPANHOL| INGLÊS)?\s*\n+','\n\n',t)
    return t.strip()
def dist(o,alvos,texto,motivo=None,extra=None):
    descarta_apos(L,o,motivo or 'texto-base que veio depois da alternativa D levado para as questões que o usam')
    for a in alvos: prefixo(a,texto,f'texto-base (veio depois da alternativa D de {o}) posto no começo da questão',extra)
def sem_fonte(o,n,motivo): pass
def monta(pid,ini,fim,pars=(),sup=(),ini_off=1,pula=()):
    """monta texto-base a partir do texto do PDF: linhas entre `ini` (exclusivo) e `fim` (exclusivo); número de linha vira **N**; pars = inícios de parágrafo"""
    lin=open(f'/tmp/claude-0/s/304092147065/scratchpad/tx/{pid}.txt').read().split('\n')
    i0=[k for k,l in enumerate(lin) if re.search(ini,l)][0]
    i1=[k for k,l in enumerate(lin) if k>i0 and re.search(fim,l)][0]
    corpo=[]
    for l in lin[i0+ini_off:i1]:
        s=l.strip()
        if not s or any(re.search(p,s) for p in pula): continue
        m=re.match(r'^(\d{1,3})\s{2,}(.*)$',s)
        corpo.append(('**%s** '%m.group(1)+m.group(2)) if m else s)
    t=re.sub(r'\s+',' ',' '.join(corpo))
    for a,b in sup: assert a in t,a; t=t.replace(a,b)
    for ini_ in pars:
        m=re.search(r'(\*\*\d+\*\* )?'+re.escape(ini_),t); assert m,ini_
        t=t[:m.start()]+'\n\n'+t[m.start():]
    return t.strip()
def sup_(n): return '<sup>%s</sup>'%n
def monta_dial(pid,ini,fim,pars=(),sup=(),pula=()):
    """como monta, com quebra de parágrafo em falas (– ...) e na volta à narração"""
    lin=open(f'/tmp/claude-0/s/304092147065/scratchpad/tx/{pid}.txt').read().split('\n')
    i0=[k for k,l in enumerate(lin) if re.search(ini,l)][0]
    i1=[k for k,l in enumerate(lin) if k>i0 and re.search(fim,l)][0]
    out=[]; prev_dial=False; prev_end=False
    for l in lin[i0+1:i1]:
        s=l.strip()
        if not s or any(re.search(p,s) for p in pula): continue
        m=re.match(r'^(\d{1,3})\s{2,}(.*)$',s)
        num,body=(m.group(1),m.group(2)) if m else (None,s)
        dial=body.startswith('–')
        brk=dial or (prev_dial and prev_end and not dial)
        piece=('**%s** '%num if num else '')+body
        out.append(('\x00' if brk else ' ')+piece)
        prev_dial=dial if dial else (prev_dial and not prev_end)
        prev_end=bool(re.search(r'[.?!…”]$',body))
    t=''.join(out)
    t=re.sub(r' +',' ',t.replace('\x00','\n\n'))
    for a,b in sup: assert a in t,a; t=t.replace(a,b)
    for ini_ in pars:
        m=re.search(r'(\*\*\d+\*\* )?'+re.escape(ini_),t); assert m,ini_
        if t[max(0,m.start()-2):m.start()]!='\n\n': t=t[:m.start()]+'\n\n'+t[m.start():]
    return t.strip()
def limpa_quest(o):
    """'QUESTÃO__' solto no começo do enunciado (prova P1339): sai (troca tolerante)"""
    c=json.load(open(CF)); e=c.get(o,{}); e.setdefault('texto_sub',[]).append([r'QUESTÃO_+\n*','']); c[o]=e; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)

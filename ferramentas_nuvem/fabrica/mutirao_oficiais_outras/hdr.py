import os,sys,json
os.environ['CORR_FILE']='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_a.json'
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
L='oficiais_outras'
import re
def sub_st(o,rx,rep,motivo=''):
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(o,{}); e.setdefault('statement_sub',[]).append([rx,rep])
    if motivo: e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    c[o]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def prefixo(o,texto,motivo):
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(o,{}); e.setdefault('statement_sub',[]).insert(0,[r'\A',texto.replace('\\','\\\\')+'\n\n'])
    e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    c[o]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def setf(o,**kw):
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(o,{}); e.update(kw); c[o]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def pend(o): return json.load(open(f'/home/user/extracaoquestoes/_banco/pendentes/oficiais_outras/{o}.json'))
def base_apos(o,alvos,cab=None,pid=None,extra_fim='',fix=()):
    d=pend(o); t=limpa_base(d['apos_alternativas']).strip()
    for a,b in fix: t=t.replace(a,b)
    t=re.sub(r'(às|a)\*\*\s*\n\n\*\*(questões)',r'\1 \2',t)
    if cab: t=cab+'\n\n'+t
    t=t+extra_fim
    descarta_apos(L,o,'texto-base que veio depois da alternativa E levado para as questões que o usam')
    for a in alvos: prefixo(a,t,f'texto-base (veio depois da alternativa E de {o}) posto no começo da questão')

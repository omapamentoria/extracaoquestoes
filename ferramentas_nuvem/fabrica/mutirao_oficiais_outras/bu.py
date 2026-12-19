import os,sys,json,re
os.environ['CORR_FILE']='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_b.json'
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
from PIL import Image
L='oficiais_outras'
R='/home/user/extracaoquestoes'
IMG=R+'/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_b_img'
def crop(o,box,nome):
    p=f'{IMG}/{o}_{nome}.png'
    Image.open(f'{R}/_banco/pendentes/{L}/{o}.png').convert('RGB').crop(box).save(p); return p
def upd(o,**kw):
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(o,{})
    mot=kw.pop('motivo',None)
    if mot: e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+mot
    for k,v in kw.items(): e[k]=v
    c[o]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def pre(alvo,texto,motivo,extra=None):
    """poe texto-base no começo do enunciado de outra questão"""
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(alvo,{})
    e.setdefault('statement_sub',[]).insert(0,[r'\A',texto+'\n\n'])
    e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    if extra: e.setdefault('imagens_extra',[]).extend(extra)
    c[alvo]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def sup(t): return t

import os,sys,json,re,subprocess
os.environ['CORR_FILE']='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_c.json'
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
sys.path.insert(0,'/tmp/claude-0/s/304092147065/scratchpad')
from mutirao_util import *
from pdfs import pdf
L='oficiais_outras'
R='/home/user/extracaoquestoes'
IMG=R+'/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_c_img'
os.makedirs(IMG,exist_ok=True)
def crop(o,page,box,nome,dpi=200):
    """box (x0,y0,x1,y1) em pixels da pagina renderizada a 130 dpi; recorta nitido do PDF a `dpi`"""
    pid=o.split('-')[0]; k=dpi/130; x0,y0,x1,y1=[int(v*k) for v in box]
    p=f'{IMG}/{o}_{nome}'
    subprocess.run(['pdftoppm','-r',str(dpi),'-png','-f',str(page),'-l',str(page),'-x',str(x0),'-y',str(y0),'-W',str(x1-x0),'-H',str(y1-y0),'-singlefile',pdf(pid),p],check=True)
    return p+'.png'
def upd(o,**kw):
    c=json.load(open(os.environ['CORR_FILE'])); e=c.get(o,{})
    mot=kw.pop('motivo',None)
    if mot: e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+mot
    for k,v in kw.items(): e[k]=v
    c[o]=e; json.dump(c,open(os.environ['CORR_FILE'],'w'),ensure_ascii=False,indent=1)
def fora_c(o,motivo): fora(L,o,motivo)
def quest(o,stmt,alts,remove=None,extra=None,motivo='',fontes=None):
    """entrada completa: enunciado, 5 alternativas (lista A–E), imagens a remover, recortes extras ({{imgx:N}})"""
    full(L,o,stmt,None,remove,motivo,extra)
    kw=dict(alternativas_lista=[[l,t] for l,t in zip('ABCDE',alts)],apos_alternativas='')
    if fontes is not None: kw['fontes']=fontes
    upd(o,**kw)

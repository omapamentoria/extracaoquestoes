# Ajudantes do mutirão da UFU: grava correções em correcoes/ufu.json
import json,glob,re,ast
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/ufu.json'; PD=R+'/_banco/pendentes/ufu'
def load(): return json.load(open(CF))
def save(c): json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def add(origem,**kw):
    c=load(); c.setdefault(origem,{}).update(kw); save(c)
def pend():
    for f in sorted(glob.glob(PD+'/*.json')):
        d=json.load(open(f)); m=d['motivos']
        if isinstance(m,str): m=ast.literal_eval(m)
        d['motivos']=m; yield d

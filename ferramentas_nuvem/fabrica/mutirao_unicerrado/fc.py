# Ajudantes do mutirão da UNICERRADO: grava correções em correcoes/unicerrado.json (sempre com "motivo")
import json,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/unicerrado.json'
def _l(): return json.load(open(CF)) if os.path.exists(CF) else {}
def add(origem,**kw):
    c=_l(); c.setdefault(origem,{}).update(kw); json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def addsub(origem,motivo,*pares):
    c=_l(); e=c.setdefault(origem,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
    e.setdefault('texto_sub',[]); [e['texto_sub'].append([a,b]) for a,b in pares if [a,b] not in e['texto_sub']]
    json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def fora(origem,motivo):
    c=_l(); c.setdefault('_fora',{})[origem]=motivo; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)

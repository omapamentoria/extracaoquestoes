# UNIFACEF: textos-base que o extrator deixou depois das alternativas e proposta de redação que não é questão (rodar depois do 02)
import json,re,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
from mutirao_util import _estado,_grava
L='unifacef'
def redacao(o,fontes=True):
    d,c,e=_estado(L,o); E=d['alternativas'][-1]['texto']
    e['alternativas']={**e.get('alternativas',{}),'E':re.sub(r'\s*\*\*[^*]*\*\*\s*$','',E)}
    e['apos_alternativas']=''
    if fontes and '{{fonte:' in d['statement']:
        e.setdefault('statement_sub',[]).append([r'(\n\n\{\{fonte:\d+\}\})+','']); e['fontes']=[]
    e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'a proposta de redação (e seus textos de apoio e fontes), que veio depois da alternativa E, não é parte da questão; fica de fora (redação não entra)'
    c[o]=e; _grava(L,c)
for o in ['P7389-Q080','P7391-Q080','P7393-Q080','P7395-Q080']: redacao(o)
move_base(L,'P7389-Q060')
move_base(L,'P7395-Q066')
move_base(L,'P7397-Q068')

# Limpezas achadas na varredura final (texto de capa no 1º enunciado, títulos de seção colados na última alternativa, restos das discursivas).
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
from fc import add
import json
CF='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/pucrj.json'
def junta(o,motivo,**kw):
    c=json.load(open(CF)); e=c.get(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
    for k,v in kw.items():
        if k=='texto_sub': e.setdefault('texto_sub',[]); e['texto_sub']+=[x for x in v if x not in e['texto_sub']]
        elif k=='statement_sub': e.setdefault('statement_sub',[]); e['statement_sub']+=[x for x in v if x not in e['statement_sub']]
        else: e[k]=v
    c[o]=e; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
CAPA="(?s)\\A(?:\\{\\{img:1\\}\\}\\n\\n)?\\*\\*GRUPOS? [^*]+\\*\\*\\n\\n\\*\\*GABARITO\\*\\*\\n\\n\\*\\*[^*]+\\*\\*\\n\\n"
for o,img in (('P6766-Q001',True),('P6769-Q001',True),('P6772-Q001',True),('P6773-Q001',True),('P6767-Q001',False)):
    kw=dict(statement_sub=[[CAPA,""]])
    if img: kw['remove_imagens']=[1]
    junta(o,'capa da prova (título "E CIÊNCIAS HUMANAS", grupo, GABARITO e data) tinha entrado no enunciado; removida',**kw)
for o in ('P6766-Q020','P6769-Q020','P6773-Q020'):
    junta(o,'título da seção seguinte (CIÊNCIAS HUMANAS) tirado da última alternativa',texto_sub=[["\\s*\\*\\*CIÊNCIAS HUMANAS\\*\\*",""]])
for o in ('P6777-Q045','P6781-Q045','P6783-Q045','P6785-Q050'):
    junta(o,'título da prova discursiva tirado da alternativa E',texto_sub=[["\\s*\\*\\*PROVA DISCURSIVA DE (?:MATEMÁTICA|BIOLOGIA)\\*\\*",""]])
junta('P6778-Q035','marca d\'água RASCUNHO, título e questões discursivas depois das alternativas (fora do banco) removidos',apos_alternativas='')

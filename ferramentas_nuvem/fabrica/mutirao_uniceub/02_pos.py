# UNICEUB: depois do roda_lote. (1) trocas de classificação (correcoes/uniceub_classif.txt); (2) valida todos os códigos na taxonomia;
# (3) nome da prova no padrão "UNICEUB 2025 1º semestre - dia 1" (as duas edições do ano têm nomes diferentes), edicao e prova.
import json,re,collections
R='/home/user/extracaoquestoes'; fp='/home/user/banco-de-questoes/final/partes/banco_parte_73.json'
area=mat=ass=None; H={}
for l in open(R+'/unificacao/classif/taxonomia.txt'):
    m=re.match(r'# ÁREA (\w+)',l)
    if m: area=m.group(1)
    m=re.match(r'## MATÉRIA (\w+)',l)
    if m: mat=m.group(1)
    m=re.match(r'### ASSUNTO (A\d+)',l)
    if m: ass=m.group(1)
    m=re.match(r'(A\d+-\d+)\s',l)
    if m: H[m.group(1)]=(area,mat,ass)
qs=json.load(open(fp)); por={q['origem_texto']:q for q in qs}; n=0
for l in open(R+'/ferramentas_nuvem/fabrica/correcoes/uniceub_classif.txt'):
    if l.strip() and not l.startswith('#'):
        o,s=l.split(); q=por[o]
        if q['subassunto_codigo']!=s: q['area_codigo'],q['materia_codigo'],q['assunto_codigo']=H[s]; q['subassunto_codigo']=s; n+=1
ED={'P7380':'1º semestre','P7382':'2º semestre','P7384':'1º semestre','P7386':'2º semestre','P7388':'1º semestre'}
bad=0
for q in qs:
    p=q['origem_texto'].split('-')[0]
    q['edicao']=ED[p]; q['prova']='prova objetiva'; q['exam']='UNICEUB'; q['vestibular']='UNICEUB'
    q['prova_completa']=f"UNICEUB {q['ano']} {ED[p]} - dia 1"
    if H.get(q['subassunto_codigo'])!=(q['area_codigo'],q['materia_codigo'],q['assunto_codigo']): bad+=1
json.dump(qs,open(fp,'w'),ensure_ascii=False,indent=1)
print('classif trocadas',n,'| códigos inválidos',bad,collections.Counter(q['prova_completa'] for q in qs))

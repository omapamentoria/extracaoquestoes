# A marca d'água RASCUNHO (letras soltas em negrito: **R** **A** **S** **C** **U** **N** **H** **O**) entrou no texto de várias questões
# de 2023/2024: no meio do enunciado, em linhas soltas, ou no fim das alternativas. Tira só as letras dessa marca.
import sys,json,re
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_pucrj')
CF='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/pucrj.json'
Q=json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_111.json'))
pat=re.compile(r"\*\*[RASCUNHO]\*\*")
C=json.load(open(CF)); n=0
SUBS=[["(?m)^\\*\\*[RASCUNHO]\\*\\*[ ]*\\n*",""],["[ \\t]+\\*\\*[RASCUNHO]\\*\\*(?=[ ]*(?:\\n|\\Z))",""]]
for x in Q:
    o=x['origem_texto']; pid=o.split('-')[0]
    if pid<'P6777': continue
    al=eval(x['alternativas']) if isinstance(x['alternativas'],str) else x['alternativas']
    if any(pat.search(t or '') for t in [x['statement'],x.get('apos_alternativas','')]+[a['texto'] for a in al]):
        e=C.setdefault(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+"letras soltas da marca d'água RASCUNHO que entraram no texto removidas"
        e.setdefault('texto_sub',[]); e['texto_sub']+=[s for s in SUBS if s not in e['texto_sub']]; n+=1
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print('questões com marca d\'água limpas:',n)

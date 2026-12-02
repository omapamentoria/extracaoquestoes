# Linhas de coluna que o extrator separou com parágrafo no meio da frase ("...a\n\nnova força"): junta (só linha longa que não fecha frase;
# versos curtos ficam como estão). Não mexe nas questões cujo enunciado foi reescrito à mão.
import sys,json,re
CF='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/pucrj.json'
Q=json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_111.json')); C=json.load(open(CF)); n=0
ALL="(?s)\\A.*\\Z"
for x in Q:
    o=x['origem_texto']
    if o.split('-')[0]<'P6777': continue
    if any(s and s[0]==ALL for s in [(C.get(o,{}).get('statement_sub') or [None])[0]]): continue
    al=eval(x['alternativas']) if isinstance(x['alternativas'],str) else x['alternativas']
    if any(re.search(r"[a-zà-ú,]\n\n[a-zà-ú]",t) for t in [x['statement']]+[a['texto'] for a in al]):
        e=C.setdefault(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'linhas da coluna que o extrator separou no meio da frase foram juntadas'; e['junta_paragrafos']=True; n+=1
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print(n)
# segunda passada (linha de cima curta demais para a regra de comprimento): só nestas questões, que não têm versos
C=json.load(open(CF))
for o in ('P6778-Q022','P6778-Q024','P6778-Q034','P6781-Q013','P6781-Q017','P6781-Q019','P6783-Q013','P6783-Q017','P6783-Q019','P6785-Q015','P6785-Q020','P6785-Q022','P6785-Q023'):
    e=C.setdefault(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'linha partida no meio da frase juntada'
    e.setdefault('texto_sub',[]); s=["(?<=[a-zà-úA-Z0-9,>])[ ]*\\n\\n(?=[a-zà-ú])"," "]
    if s not in e['texto_sub']: e['texto_sub'].append(s)
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)

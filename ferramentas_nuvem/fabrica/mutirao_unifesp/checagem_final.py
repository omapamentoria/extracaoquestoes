# Checagem própria da Unifesp no Banco publicado: provas inteiras, ordem sem repetir, nome, imagens, gabarito oficial, classificação
import json,glob,re,os,subprocess,sys,collections
R='/home/user/extracaoquestoes'; B=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem',R+'/ferramentas_nuvem/fabrica']
from catalogo import CAT
import gab_enem,gab_generico
tax=set(re.findall(r'^([A-Z]\d{3}-\d{2})\s',open(R+'/unificacao/classif/taxonomia.txt').read(),re.M))
P={'P9832':('P9831',45),'P9837':('P9836',45),'P9842':('P9841',45),'P9847':('P9846',25),'P9852':('P9851',25),'P9857':('P9856',25),'P9862':('P9861',25),'P9866':('P9867',25),'P9876':('P9874',25),'P9880':('P9878',25)}
Q=collections.defaultdict(list)
for f in glob.glob(B+'/final/partes/*.json'):
    for q in json.load(open(f)):
        o=q.get('origem_texto') or ''
        if re.match(r'P9(8[3-8]\d)-Q',o): Q[o.split('-Q')[0]].append(q)
erros=0
for p,(g,n) in P.items():
    L=Q[p]; ordem=sorted(int(q['prova_completa_ordem']) for q in L); nomes={q.get('prova_completa') for q in L}
    gg=None; melhor=10**9
    for le in (gab_enem.le,gab_generico.le):
        try: x=le(R+'/'+CAT[g]['caminho'],None)
        except BaseException: continue
        d=sum(x.get((int(q['prova_completa_ordem']),None))!=q['gabarito'] for q in L)
        if d<melhor: gg,melhor=x,d
    prob=[]
    if ordem!=list(range(1,n+1)): prob.append(f'ordem {ordem[:3]}..')
    if len(nomes)!=1 or not re.fullmatch(r'UNIFESP \d{4} regular - dia 1',next(iter(nomes))): prob.append(f'nome {nomes}')
    ids=[q['id'] for q in L]
    if len(set(ids))!=n: prob.append('ids repetidos')
    for q in L:
        k=int(q['prova_completa_ordem']); o=gg.get((k,None)) if gg else None
        if o!=q['gabarito']: prob.append(f'gab Q{k} {q["gabarito"]}!={o}')
        if q.get('subassunto_codigo') not in tax: prob.append(f'classif Q{k}')
        txt=json.dumps([q['statement'],q['alternativas'],q.get('apos_alternativas')],ensure_ascii=False)
        refs={int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',txt)}
        if refs!=set(range(1,len(q.get('imagens') or [])+1)): prob.append(f'imagens Q{k} {refs} vs {len(q.get("imagens") or [])}')
        for im in q.get('imagens') or []:
            if not os.path.exists(B+'/imagens/'+os.path.basename(im)) and not os.path.exists(B+'/'+im): prob.append(f'arquivo {im}')
        if not re.sub(r'\{\{[^}]+\}\}','',q['statement']).strip(): prob.append(f'vazio Q{k}')
        if len([a for a in q['alternativas']])!=5: prob.append(f'alts Q{k}')
        f_=set(int(x) for x in re.findall(r'\{\{fonte:(\d+)\}\}',txt))
        if f_!=set(range(1,len(q.get('fontes') or [])+1)): prob.append(f'fontes Q{k} {f_} vs {len(q.get("fontes") or [])}')
    print(p,f'{len(L)}/{n}','OK' if not prob else prob[:8]); erros+=bool(prob)
print('PROVAS COM PROBLEMA:',erros)

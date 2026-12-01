# Checagem própria da FAMINAS no Banco publicado: provas inteiras, ordem sem repetir, nome, imagens, gabarito oficial (2 leituras), classificação, ids únicos no banco inteiro
import json,glob,re,os,sys,collections
R='/home/user/extracaoquestoes'; B=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes'; sys.path[:0]=[R+'/ferramentas_nuvem/fabrica',R+'/ferramentas_nuvem/enem']
import gab_faminas as G
tax=set(re.findall(r'^([A-Z]\d{3}-\d{2})\s',open(R+'/unificacao/classif/taxonomia.txt').read(),re.M))
from catalogo import CAT
GAB={p:R+'/'+CAT[CAT[p]['gabarito_ids'].split()[0]]['caminho'] for p in ('P6147','P6149')}
ids=collections.Counter(); mine=[]
for f in glob.glob(B+'/final/partes/*.json'):
    for q in json.load(open(f)):
        ids[str(q['id'])]+=1
        if re.match(r'P61(47|49)-Q',q.get('origem_texto') or ''): mine.append(q)
ok=True
def bad(m): global ok; ok=False; print('FALHA',m)
dup=[i for i,n in ids.items() if n>1]
if dup: bad(f'ids repetidos no banco: {dup[:10]}')
print('questões FAMINAS:',len(mine),'| ids no banco:',len(ids))
for pid,nome in (('P6147','FAMINAS 2018 regular - dia 1'),('P6149','FAMINAS 2019 regular - dia 1')):
    qs=[q for q in mine if q['origem_texto'].startswith(pid)]
    if len(qs)!=55: bad(f'{pid}: {len(qs)} questões (esperado 55)')
    if {q['prova_completa'] for q in qs}!={nome}: bad(f'{pid}: nome {set(q["prova_completa"] for q in qs)}')
    ordem=collections.Counter(int(q['prova_completa_ordem']) for q in qs)
    esp=collections.Counter({n:(2 if 16<=n<=20 else 1) for n in range(1,51)})
    if ordem!=esp: bad(f'{pid}: ordem {ordem-esp} {esp-ordem}')
    if not all(re.fullmatch(r'\d+',str(q['prova_completa_ordem'])) for q in qs): bad(f'{pid}: ordem não é só dígitos')
    for n in range(16,21):
        idi=sorted((q.get('idioma') or '') for q in qs if int(q['prova_completa_ordem'])==n)
        if idi!=['espanhol','inglês']: bad(f'{pid} Q{n}: idiomas {idi}')
    if any(q.get('idioma') for q in qs if not 16<=int(q['prova_completa_ordem'])<=20): bad(f'{pid}: idioma fora de 16–20')
    a=G.le(GAB[pid]); b=G.le_b(GAB[pid])
    if a!=b: bad(f'{pid}: leituras do gabarito diferem')
    for q in qs:
        k=(int(q['prova_completa_ordem']),q.get('idioma') or None); o=a[k] if k in a else a[(k[0],None)]
        if q['gabarito']!=o: bad(f'{q["id"]} gabarito {q["gabarito"]} ≠ oficial {o}')
        if q['gabarito'] not in list('ABCDE')+['anulada']: bad(f'{q["id"]} gabarito inválido')
    print(pid,nome,'| 55 questões | anuladas:',[q['id'] for q in qs if q['gabarito']=='anulada'])
for q in mine:
    i=q['id']
    if q['subassunto_codigo'] not in tax: bad(f'{i} subassunto inválido {q["subassunto_codigo"]}')
    if not (q['area_codigo'] and q['materia_codigo'] and q['assunto_codigo']): bad(f'{i} classificação incompleta')
    if q['subassunto_codigo'][:4]!=q['assunto_codigo']: bad(f'{i} assunto ≠ subassunto')
    if q.get('nota_revisao') not in (None,'') and not isinstance(q['nota_revisao'],(int,float)): bad(f'{i} nota_revisao texto')
    txt=json.dumps([q['statement'],q['alternativas'],q.get('apos_alternativas','')],ensure_ascii=False)
    if re.search(r'\(cid:|PENDENTE|[\ue000-\uf8ff]|\{\{imgx',txt): bad(f'{i} resto de extração')
    for n in set(re.findall(r'\{\{img:(\d+)\}\}',txt)):
        if not os.path.exists(f'{B}/imagens/{i}_{n}.webp'): bad(f'{i} falta imagens/{i}_{n}.webp')
    n_im=len(set(re.findall(r'\{\{img:(\d+)\}\}',txt)))
    if (q['tem_imagem']=='sim')!=(n_im>0): bad(f'{i} tem_imagem {q["tem_imagem"]} ≠ {n_im}')
    fs=set(re.findall(r'\{\{fonte:(\d+)\}\}',q['statement'])); 
    if fs and not fs<={str(k) for k in range(1,len(q['fontes'])+1)}: bad(f'{i} fonte sem texto')
    if len(q['fontes'])!=len(fs): bad(f'{i} fontes {len(q["fontes"])} ≠ marcadores {len(fs)}')
    if len(q['alternativas'])!=4: bad(f'{i} {len(q["alternativas"])} alternativas')
orf=[f for f in glob.glob(B+'/imagens/75*_*.webp') if not any(f.endswith(f'{q["id"]}_{n}.webp') for q in mine for n in range(1,12))]
print('imagens soltas:',orf[:3])
print('TUDO OK' if ok else 'COM FALHAS')

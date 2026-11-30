# Checagem própria da UNICAMP (além do verifica_lote.py): por prova, todas as questões publicadas, ordem 1..N sem repetir, nome
# "UNICAMP <ano> regular - dia 1", gabarito = oficial do caderno da prova (gab_unicamp), classificação válida e igual à conferida à mão,
# 4 alternativas, imagens existentes e referenciadas na ordem, {{fonte:N}} em ordem, sem símbolo sem tradução.
# Uso: verifica_unicamp.py <Banco-de-questoes>
import json,glob,re,os,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_unicamp as G
from catalogo import CAT
B=sys.argv[1]; os.chdir(B)
tax=set(re.findall(r'^(A\d{3}-\d{2})\s',open(R+'/unificacao/classif/taxonomia.txt',encoding='utf8').read(),re.M))
cor={l.split()[0]:l.split()[1] for l in open(R+'/ferramentas_nuvem/fabrica/correcoes/unicamp_classif.txt') if l.startswith('P9')}
Q=[q for f in glob.glob('final/partes/*.json') for q in json.load(open(f))]; tot=0; ok=True
for pid in sorted(G.VERSAO):
    c=CAT[pid]; qs=[q for q in Q if (q.get('origem_texto') or '').startswith(pid+'-')]
    g=G.le_pid(pid,R+'/'+CAT[(c['gabarito_ids'] or 'P9572').split()[0]]['caminho']); exp=len(g)
    ords=sorted(int(q['prova_completa_ordem']) for q in qs); nomes={q['prova_completa'] for q in qs}; err=[]
    if len(qs)!=exp: err.append(f'qtd {len(qs)}/{exp}')
    if ords!=list(range(1,exp+1)): err.append('ordem')
    if nomes!={f"UNICAMP {c['ano']} regular - dia 1"}: err.append(f'nome {nomes}')
    for q in qs:
        k=int(q['prova_completa_ordem'])
        if q['gabarito']!=g[(k,None)]: err.append(f"gabarito {q['id']}")
        if str(q['number'])!=str(k): err.append(f"number {q['id']}")
        if q.get('subassunto_codigo') not in tax: err.append(f"classif {q['id']}")
        if cor.get(q['origem_texto'],q.get('subassunto_codigo'))!=q.get('subassunto_codigo'): err.append(f"classif≠conferida {q['id']}")
        for im in q.get('imagens') or []:
            if not os.path.exists('imagens/'+im): err.append(f"img {q['id']}")
        if [a['letra'] for a in q['alternativas']]!=list('ABCD') or any(not a['texto'].strip() for a in q['alternativas']): err.append(f"alts {q['id']}")
        t=json.dumps([q['statement'],q['alternativas'],q.get('apos_alternativas','')],ensure_ascii=False)
        if re.search(r'\(cid:|PENDENTE|[-]',t): err.append(f"simbolo {q['id']}")
        if sorted({int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',t)})!=list(range(1,len(q.get('imagens') or [])+1)): err.append(f"refimg {q['id']}")
        nf=sorted({int(x) for x in re.findall(r'\{\{fonte:(\d+)\}\}',t)})
        if nf and nf!=list(range(1,len(q['fontes'])+1)): err.append(f"fonte {q['id']}")
    if len({q['id'] for q in qs})!=len(qs): err.append('ids repetidos')
    tot+=len(qs); ok&=not err; print(pid,c['ano'],len(qs),exp,'OK' if not err else err[:8])
print('total',tot,'TUDO OK' if ok else 'FALHA'); sys.exit(0 if ok else 1)

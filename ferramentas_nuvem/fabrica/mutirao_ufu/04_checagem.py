# Checagem própria da UFU (além do verifica_lote.py): ordem, nome, imagens, gabarito x oficial, classificação, ids únicos, nota_revisao.
import sys,json,glob,re,collections,os
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
from catalogo import CAT; import gab_ufu
BQ=sys.argv[1] if len(sys.argv)>1 else '/home/user/bq'; R='/home/user/extracaoquestoes'
tax={}; 
for l in open(R+'/unificacao/classif/taxonomia.txt'):
    m=re.match(r'^([A-Z]\d{3}-\d{2})\s',l)
    if m: tax[m.group(1)]=1
Q=[]; 
for f in glob.glob(BQ+'/final/partes/*.json'): Q+=json.load(open(f))
ids=collections.Counter(q['id'] for q in Q); dup=[i for i,n in ids.items() if n>1]
print('ids repetidos no banco inteiro:',dup[:10],len(dup))
P=collections.defaultdict(list)
for q in Q:
    if str(q.get('prova_completa','')).startswith('UFU'): P[q['prova_completa']].append(q)
bypid={}
for pid in open('/tmp/claude-0/pids_ufu.txt').read().split():
    c=CAT[pid]; bypid[(c['ano'],(c.get('edicao') or 'regular'),str(c.get('dia') or 1))]=pid
ruim=[]
for nome,qs in sorted(P.items()):
    m=re.match(r'UFU (\d{4}) (.+) - dia (\d+)$',nome)
    if not m: print('NOME FORA DO PADRÃO',nome); ruim.append(nome); continue
    pid=bypid.get((m.group(1),m.group(2),m.group(3)))
    c=CAT[pid]; gp=c['gabarito_ids'].split()[0]; g=gab_ufu.le_g(gp,R+'/'+CAT[gp]['caminho'],1,c.get('dia')); ls=gab_ufu.langs_unicas(R+'/'+CAT[gp]['caminho'])
    dupn={n for n,i in collections.Counter(q['prova_completa_ordem'] for q in qs).items() if i>1}
    esperado=len(g)+sum(1 for n in dupn if (int(re.sub(r'\D','',str(n))),2) not in g); erros=[]
    if len(qs)!=esperado: erros.append(f'{len(qs)} questões, gabarito tem {esperado}')
    ords=collections.Counter((q['prova_completa_ordem'],q.get('idioma')) for q in qs)
    if any(n>1 for n in ords.values()): erros.append('ordem repetida')
    nums=sorted({int(re.sub(r'\D','',str(q['prova_completa_ordem']))) for q in qs}); 
    mx=max(g)[0] if g else 0
    if nums!=list(range(1,mx+1)): erros.append(f'ordens faltando {sorted(set(range(1,mx+1))-set(nums))[:6]}')
    for q in qs:
        n=int(re.sub(r'\D','',str(q['prova_completa_ordem']))); L=q.get('idioma'); b=(ls.index(L)+1) if L in ls else 1
        o=g.get((n,b)) if (n,b) in g else g.get((n,1)); 
        if o is None: erros.append(f'sem oficial Q{n}'); continue
        if q['gabarito']!=o: erros.append(f'gabarito Q{n}{"-"+L if L else ""}: {q["gabarito"]} x oficial {o}')
        if L and L not in ('inglês','espanhol'): erros.append(f'idioma inválido Q{n}')
        if not L and (n,2) in g and False: pass
        if q.get('subassunto_codigo') not in tax: erros.append(f'classificação inválida Q{n}: {q.get("subassunto_codigo")}')
        elif not (q.get('assunto_codigo') and q.get('materia_codigo') and q.get('area_codigo')): erros.append(f'classif incompleta Q{n}')
        if q.get('nota_revisao') not in (None,'') and not isinstance(q['nota_revisao'],(int,float)): erros.append(f'nota_revisao texto Q{n}')
        for im in q.get('imagens') or []:
            arq=BQ+'/imagens/'+(im if isinstance(im,str) else im.get('arquivo',''))
            if not os.path.exists(arq) and not os.path.exists(arq+'.webp') and not arq.endswith('.webp'): erros.append(f'imagem {im}')
            elif arq.endswith('.webp') and not os.path.exists(arq): erros.append(f'imagem faltando {im}')
        if not q['statement'].strip() and not q.get('imagens'): erros.append(f'enunciado vazio Q{n}')
        if len(q['alternativas'])<4: erros.append(f'poucas alternativas Q{n}')
    print(('OK  ' if not erros else 'ERRO'),nome,len(qs),'/',esperado,erros[:6]); 
    if erros: ruim.append(nome)
print('provas com erro:',ruim)

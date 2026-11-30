# Mutirão São Camilo, passo 2: hífens de quebra de linha (pendentes "hífen incerto"). Confere no texto cru do PDF:
# "a-⏎b" com quebra e sem "a-b" no meio da linha = quebra (vira "ab"); ênclise (-se, -lo, -a...) e composto ficam.
import json,glob,re,sys,os,copy;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sc
R=sc.R; CF=R+'/ferramentas_nuvem/fabrica/correcoes/sao_camilo.json'
C=json.load(open(CF)); LOG=[]
alvos=[json.load(open(f))['origem'] for f in sorted(glob.glob(R+'/_banco/pendentes/sao_camilo_base/*.json')) if any('hífen' in m['texto'] for m in json.load(open(f))['motivos'])]
for o in alvos:
    pid=o.split('-Q')[0]; p=json.load(open(f'{R}/_banco/pendentes/sao_camilo_base/{o}.json')); raw=sc.cru(pid)
    textos=[p['statement'],p.get('apos_alternativas','')]+[a['texto'] for a in p['alternativas']]
    subs=[]; vistos=set()
    for t in textos:
        for w in re.findall(r'(?<![\wÀ-ÿ-])([A-Za-zÀ-ÿ]{2,})-([a-zà-ÿ]{2,})(?![\wÀ-ÿ-])',t):
            a,b=w
            if (a,b) in vistos: continue
            vistos.add((a,b))
            brk=re.search(re.escape(a)+r'-\s*\n\s*'+re.escape(b)+r'(?![\wÀ-ÿ])',raw) is not None
            mid=re.search(r'(?<![\wÀ-ÿ])'+re.escape(a+'-'+b)+r'(?![\wÀ-ÿ])',raw) is not None
            if brk and not mid and b.lower() not in sc.CL: subs.append([r'(?<![\wÀ-ÿ-])'+re.escape(a+'-'+b)+r'(?![\wÀ-ÿ-])',a+b]); LOG.append((o,a+'-'+b,'→',a+b))
            else: LOG.append((o,a+'-'+b,'mantido','quebra' if brk else '', 'meio' if mid else ''))
    e=C.get(o,{}); e['_script2']=True
    ts=e.get('texto_sub',[]); ts=[x for x in ts if x not in subs]+subs
    if subs: e['texto_sub']=ts
    e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'hífens de quebra de linha conferidos no texto cru do PDF'+(' (palavras sem hífen: '+', '.join(s[1] for s in subs)+')' if subs else ' (todos são da palavra: ênclise/composto)')
    C[o]=e
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
for l in LOG: print(*l)

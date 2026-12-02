# Checagem própria UNIUBE no Banco publicado: provas inteiras, ordem 1–40 sem repetir, nome, imagens, gabarito = oficial (leitura independente), classificação, ids únicos no banco inteiro
import json,glob,re,os,sys,collections,subprocess
R='/home/user/extracaoquestoes'; B=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes'
tax=set(re.findall(r'^([A-Z]\d{3}-\d{2})\s',open(R+'/unificacao/classif/taxonomia.txt').read(),re.M))
G=R+'/_banco/gabaritos_oficiais/uniube/'
def txt(p): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
def le_pares(p):
    g={}
    for n,l in re.findall(r'(?<!\d)(\d{1,2})\s*[-–]\s*([A-E])\b',txt(p)): g.setdefault(int(n),l)
    return g
def le_psel(p):
    g={}
    for l in txt(p).split('\n'):
        m=re.match(r'\s+(\d+)\s+CONHECIMENTOS.*?\s([A-E])\s+(não|sim)\s*$',l)
        if m and int(m.group(1)) not in g: g[int(m.group(1))]=m.group(2)
    return g
OF={'PUNI21':le_pares(G+'2021.1_Medicina_2021.1_gabarito.pdf'),'PUNI22':le_pares(G+'2021.2_Medicina_2021.2_gabarito.pdf'),'PUNI23':le_pares(G+'2022.1_UNUB2102_002_Gabarito_VERSAO-1.pdf'),
    'PUNI24':le_psel(G+'2022.2_gabarito-tipo1_PSEL.pdf'),'PUNI25':le_pares(R+'/DRIVE NOVO/Privadas/Uniube/2025/2025.1/UNIUBE 2025-1 aplicada em 05-10-24 GABARITO.pdf')}
NOME={'PUNI21':'UNIUBE 2021 1º semestre - dia 1','PUNI22':'UNIUBE 2021 2º semestre - dia 1','PUNI23':'UNIUBE 2022 1º semestre - dia 1','PUNI24':'UNIUBE 2022 2º semestre - dia 1','PUNI25':'UNIUBE 2025 1º semestre - dia 1'}
ids=collections.Counter(); mine=[]
for f in glob.glob(B+'/final/partes/*.json'):
    for q in json.load(open(f)):
        ids[str(q['id'])]+=1
        if (q.get('origem_texto') or '').startswith('PUNI2'): mine.append(q)
ok=True
def bad(m):
    global ok; ok=False; print('FALHA',m)
dup=[i for i,n in ids.items() if n>1]
if dup: bad(f'ids repetidos no banco: {dup[:10]}')
print('questões UNIUBE:',len(mine),'| ids no banco:',len(ids))
nomes=collections.defaultdict(set)
for p,nome in NOME.items():
    qs=[q for q in mine if q['origem_texto'].startswith(p)]
    if len(OF[p])!=40: bad(f'{p}: gabarito oficial lido com {len(OF[p])} respostas')
    if len(qs)!=40: bad(f'{p}: {len(qs)} questões publicadas (esperado 40)'); 
    if {q.get('prova_completa') for q in qs}!={nome}: bad(f'{p}: nome {set(q.get("prova_completa") for q in qs)}')
    nomes[nome].add(p)
    if sorted(int(q['prova_completa_ordem']) for q in qs)!=list(range(1,41)): bad(f'{p}: ordem')
    if not all(isinstance(q['prova_completa_ordem'],int) for q in qs): bad(f'{p}: ordem não é inteiro')
    for q in qs:
        n=int(q['prova_completa_ordem']); o=OF[p].get(n)
        if q['gabarito']!=o: bad(f'{q["id"]} gabarito {q["gabarito"]} ≠ oficial {o}')
    print(p,nome,'| anuladas:',[q['id'] for q in qs if q['gabarito']=='anulada'])
for q in mine:
    i=q['id']
    if q['subassunto_codigo'] not in tax: bad(f'{i} subassunto inválido {q["subassunto_codigo"]}')
    if not (q['area_codigo'] and q['materia_codigo'] and q['assunto_codigo']): bad(f'{i} classificação incompleta')
    if q['subassunto_codigo'][:4]!=q['assunto_codigo']: bad(f'{i} assunto ≠ subassunto')
    if q.get('nota_revisao') not in (None,'') and not isinstance(q['nota_revisao'],(int,float)): bad(f'{i} nota_revisao texto')
    t=json.dumps([q['statement'],q['alternativas'],q.get('apos_alternativas','')],ensure_ascii=False)
    if re.search(r'\(cid:|PENDENTE|[-]|\{\{imgx|\*\*<sup>|[a-zà-ú]-\\n\\n[a-zà-ú]',t): bad(f'{i} resto de extração')
    for n in set(re.findall(r'\{\{img:(\d+)\}\}',t)):
        if not os.path.exists(f'{B}/imagens/{i}_{n}.webp'): bad(f'{i} falta imagens/{i}_{n}.webp')
    n_im=len(set(re.findall(r'\{\{img:(\d+)\}\}',t)))
    if (q['tem_imagem']=='sim')!=(n_im>0): bad(f'{i} tem_imagem {q["tem_imagem"]} ≠ {n_im}')
    fs=set(re.findall(r'\{\{fonte:(\d+)\}\}',q['statement']))
    if len(q['fontes'])!=len(fs): bad(f'{i} fontes {len(q["fontes"])} ≠ marcadores {len(fs)}')
    if len(q['alternativas'])!=5: bad(f'{i} {len(q["alternativas"])} alternativas')
    if not q['statement'].strip(): bad(f'{i} enunciado vazio')
print('TUDO OK' if ok else 'COM FALHAS')

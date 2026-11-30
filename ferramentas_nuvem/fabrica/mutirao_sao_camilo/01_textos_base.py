# Mutirão São Camilo, passo 1: textos-base.
#  - 2014/2015 (e poemas/textos soltos de 2016, 2019 e 2021): o extrator deixou o texto-base depois da alternativa E da questão anterior
#    (ou perdido), com fonte trocada. Aqui o texto é relido na coluna do PDF (tb_gera.py -> novos.json) e posto no começo de TODAS as
#    questões do cabeçalho "Leia ... questões X a Y", com a fonte dele; a fonte/apos/cabeçalho que ficaram em outra questão saem.
#  - cabeçalho cortado ("para responder às questões ...") nos textos que o extrator já tinha achado: completado.
#  - proposta de redação grudada na última questão (apos_alternativas): sai (só objetivas).
# Lê _fabrica_tmp/sao_camilo_snap/int_P*.json (cópia da 1ª rodada) e grava correcoes/sao_camilo.json (idempotente: refaz as chaves dele).
import json,glob,re,sys,os,copy
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import sc
R=sc.R; SNAP=R+'/_fabrica_tmp/sao_camilo_snap'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/sao_camilo.json'; IMG=R+'/ferramentas_nuvem/fabrica/correcoes/sao_camilo_img'
import tb_gera   # regera novos.json
NOV=json.load(open(R+'/_fabrica_tmp/sao_camilo_tb/novos.json'))
def norm(s): return re.sub(r'[^a-zà-ú0-9]','',re.sub(r'\{\{[^}]*\}\}|\*|\xad|<[^>]*>','',s.lower()))
W={};ORIG={}
for f in sorted(glob.glob(SNAP+'/int_P*.json')):
    for r in json.load(open(f))['novas']: W[r['origem_texto']]=r; ORIG[r['origem_texto']]=copy.deepcopy(r)
MOT={}; EXTRA={}
def mot(o,t):
    if t not in MOT.setdefault(o,[]): MOT[o].append(t)
def tira_fonte(r,k):
    """retira {{fonte:k}} do enunciado e da lista, renumerando as seguintes"""
    r['statement']=re.sub(r'(\n\n)?\{\{fonte:%d\}\}(\n\n)?'%k,lambda m:'\n\n' if (m.group(1) and m.group(2)) else '',r['statement'],count=1).lstrip('\n')
    r['fontes']=r['fontes'][:k-1]+r['fontes'][k:]
    for j in range(k+1,len(r['fontes'])+2): r['statement']=r['statement'].replace('{{fonte:%d}}'%j,'{{fonte:%d}}'%(j-1))
def poe_fonte_no_inicio(r,fonte):
    for k in range(len(r['fontes']),0,-1): r['statement']=r['statement'].replace('{{fonte:%d}}'%k,'{{fonte:%d}}'%(k+1))
    r['fontes']=[fonte]+r['fontes']
for pid,specs in NOV.items():
    fontes_tb={norm(s['fonte']) for s in specs.values() if s['fonte']}
    cabs=[norm(re.sub(r'\*\*','',s['header']))[:30] for s in specs.values()]
    # 1) fontes de texto-base que ficaram em outras questões
    for o,r in W.items():
        if not o.startswith(pid+'-'): continue
        for k in range(len(r['fontes']),0,-1):
            if norm(r['fontes'][k-1]) in fontes_tb:
                tira_fonte(r,k); mot(o,'fonte de um texto-base (que o extrator pôs nesta questão por estar perto) retirada: ela vai com o texto-base certo')
        # 2) cabeçalho grudado na alternativa E e texto-base solto depois dela
        E=r['alternativas'][-1]; m=re.search(r'(?:Leia|Read|Para responder|Considere|Observe)[^\n]*?(?:quest|número)',E['texto'])
        if m and any(norm(E['texto'][m.start():])[:30]==c for c in cabs):
            E['texto']=E['texto'][:m.start()].rstrip(); mot(o,'cabeçalho de texto-base grudado na alternativa E retirado (o texto-base foi para as questões dele)')
        ap=r['apos_alternativas'].strip()
        if ap:
            if any(norm(ap)[:25]==norm(s['corpo'])[:25] or norm(ap)[:25] in cabs or any(norm(ap).startswith(c) for c in cabs) or norm(s['corpo'])[:25] in norm(ap)[:200] for s in specs.values()):
                r.setdefault('_rm',set()).update(int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',ap)); r['apos_alternativas']=''; mot(o,'texto que o extrator deixou depois da alternativa E era texto-base de outras questões (refeito na coluna do PDF e posto no começo delas)')
    # 3) texto-base novo no começo das questões
    for a,s in reversed(list(specs.items())):
        bloco=s['header']+'\n\n'+s['corpo']+('\n\n{{fonte:1}}' if s['fonte'] else '')
        for n in s['faixa']:
            o=f'{pid}-Q{n:03d}'
            if o not in W: continue
            r=W[o]
            if s['fonte']: poe_fonte_no_inicio(r,s['fonte'])
            r['statement']=bloco+'\n\n'+r['statement'].lstrip('\n')
            if s['figura']: EXTRA.setdefault(o,[]).append(IMG+'/'+s['figura'])
            mot(o,'texto-base (cabeçalho, texto e fonte) lido na coluna do PDF e posto no começo do enunciado')
# 4) cabeçalho cortado nos textos que o extrator já achou
for pid in ('P7115','P7130','P7146','P7154'):
    T=json.load(open(f'{R}/_fabrica_tmp/sao_camilo_tb/{pid}.json'))
    for t in T:
        for n in t['faixa']:
            r=W.get(f'{pid}-Q{n:03d}')
            if r and r['statement'].startswith('para responder'):
                h=re.sub(r'\b(\d\d)\b',r'**\1**',t['header']); m=re.match(r'para responder às questões(?: de)? \*\*\d+\*\*(?: a| e) \*\*\d+\*\*\.',r['statement'])
                r['statement']=h+r['statement'][m.end():]; mot(r['origem_texto'],'cabeçalho do texto-base completado (o extrator tinha cortado o começo: "%s")'%h[:40])
# 5) proposta de redação grudada na última questão
for o,r in W.items():
    if r['apos_alternativas'].strip() and re.match(r'\*\*(T 1|TexTo 1|T\s*1)',r['apos_alternativas'].strip()) or (r['apos_alternativas'].strip().startswith('**TexTo 1**')):
        r.setdefault('_rm',set()).update(int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',r['apos_alternativas'])); r['apos_alternativas']=''; mot(o,'o que veio depois da alternativa E é a proposta de redação (fora do banco: só objetivas) e foi retirado')
# ---------------------------------------------------------------- grava
C={}   # todas as correções do São Camilo vêm destes scripts (01 a 04, rodar nessa ordem): recomeça do zero
for o in list(C):
    if isinstance(C[o],dict) and C[o].get('_script')=='01_textos_base': del C[o]
for o,motivos in MOT.items():
    r,r0=W[o],ORIG[o]; e={'_script':'01_textos_base','motivo':'; '.join(motivos)}
    if r['statement']!=r0['statement']: e['statement_sub']=[['(?s)\\A.*\\Z',r['statement']]]
    alts={x['letra']:x['texto'] for x,y in zip(r['alternativas'],r0['alternativas']) if x['texto']!=y['texto']}
    if alts: e['alternativas']=alts
    if r['apos_alternativas']!=r0['apos_alternativas']: e['apos_alternativas']=r['apos_alternativas']
    if r['fontes']!=r0['fontes']: e['fontes']=r['fontes']
    if r.get('_rm'): e['remove_imagens']=sorted(r['_rm'])
    if o in EXTRA: e['imagens_extra']=EXTRA[o]
    C.setdefault(o,{}).update(e) if o not in C else C[o].update(e)
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
print('origens corrigidas:',len(MOT))
# o que ainda tem apos/stray
for o,r in W.items():
    if r['apos_alternativas'].strip(): print('APOS restante',o,repr(r['apos_alternativas'][:80]))

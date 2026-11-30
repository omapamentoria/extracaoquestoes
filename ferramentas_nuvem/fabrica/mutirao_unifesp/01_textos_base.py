# Mutirão Unifesp, passo 1: texto-base que o extrator deixou DEPOIS da alternativa E (e o cabeçalho "Leia o texto ... questões N a M"
# grudado nela), proposta de redação grudada na última questão e hífens de quebra de linha.
# Lê o retrato das questões antes de qualquer correção (_fabrica_tmp/unifesp_snap/int_P*.json = cópia dos int_*.json da 1ª rodada)
# e grava em correcoes/unifesp.json (idempotente: apaga e refaz só as chaves que ele mesmo grava).
#   - texto-base: sai da questão onde caiu (apos_alternativas = "" e a fonte dele, que ficou no enunciado, sai junto) e vai para o
#     começo de TODAS as questões do cabeçalho (como o extrator faz nos textos-base certos: cabeçalho, texto, {{fonte}}, enunciado)
#   - redação: o texto e as fontes da proposta de redação (fora do banco, só objetivas) saem; fica só o que é da questão
#   - hífen: palavra dividida no fim da linha só perde o hífen se o PDF cru tem "a-\nb" e não tem "a-b" no meio da linha
import json,glob,re,subprocess,sys,os,copy
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem',R+'/ferramentas_nuvem/fabrica']
from catalogo import CAT
import mutirao_util as U
SNAP=R+'/_fabrica_tmp/unifesp_snap'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp.json'
IMG=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp_img'
W={}; CAS={}; ORIG={}
for f in sorted(glob.glob(SNAP+'/int_P*.json')):
    d=json.load(open(f))
    for r in d['novas']+[x['registro'] for x in d['casadas']]: W[r['origem_texto']]=r; ORIG[r['origem_texto']]=copy.deepcopy(r)
    for x in d['casadas']: CAS[x['registro']['origem_texto']]=x['id_banco']
MOT={}
def mot(o,t): MOT.setdefault(o,[]).append(t)
EXTRA={}; REM={}
def tira_marcador(s,k):
    s2=re.sub(r"(\n\n)?\{\{fonte:%d\}\}(\n\n)?"%k,lambda m:"\n\n" if (m.group(1) and m.group(2)) else "",s,count=1)
    return s2.lstrip("\n")
def limpa_E(t):
    return re.sub(r"\s*\*\*(?:redação|REDAÇÃO)\*\*\s*$","",t.rstrip(),flags=re.I).rstrip()
# ---------------------------------------------------------------- A) proposta de redação (última questão de cada prova): quantas fontes são da questão
REDACAO={'P9832-Q045':2,'P9837-Q045':0,'P9842-Q045':1,'P9847-Q025':1,'P9852-Q025':1,'P9857-Q025':1,'P9862-Q025':1,'P9866-Q025':0,'P9876-Q025':0,'P9880-Q025':1}
for o,keep in REDACAO.items():
    r=W[o]; n=len(r['fontes'])
    for k in range(n,keep,-1): r['statement']=tira_marcador(r['statement'],k)
    r['fontes']=r['fontes'][:keep]; r['apos_alternativas']=''
    E=r['alternativas'][-1]; E['texto']=limpa_E(E['texto'])
    mot(o,'o que veio depois da alternativa E é a proposta de redação (fora do banco: só objetivas) e foi retirado, com as %d fonte(s) dela que ficaram no começo do enunciado; título "redação" grudado na alternativa E retirado'%(n-keep))
# ---------------------------------------------------------------- B) texto-base depois da alternativa E
FONTES_TXT={}
def cab_e_texto(o):
    r=W[o]; apos=U.limpa_base(r['apos_alternativas']).strip('\n ')
    E0=r['alternativas'][-1]['texto']; E=U.limpa_base(E0); novoE=E; cab=None
    m=U.RE_FAIXA.search(E)
    if m:
        ini=[x.start() for x in U.RE_INI.finditer(E[:m.start()+1])]
        if not ini: raise SystemExit(o+': sem início de cabeçalho na alt E')
        novoE=E[:ini[-1]].rstrip(); cab=E[ini[-1]:].strip()
    else:
        m=U.RE_FAIXA.search(apos[:400]); assert m,(o,apos[:200]); cab=None   # o cabeçalho é o começo do próprio texto
    return apos,cab,novoE
CASOS=['P9832-Q001','P9832-Q007','P9832-Q012','P9832-Q021','P9837-Q009','P9837-Q025','P9852-Q011','P9857-Q012','P9862-Q002','P9862-Q007','P9866-Q001','P9866-Q007','P9866-Q022','P9876-Q021']
BLOCOS={}
for o in CASOS:
    r=W[o]; apos,cab,novoE=cab_e_texto(o); bloco=(cab+'\n\n'+apos) if cab else apos
    fx=U.faixa(bloco[:400]); assert fx,(o,bloco[:200])
    pid=o.split('-Q')[0]; alvos=[f'{pid}-Q{k:03d}' for k in fx]
    fonte=r['fontes'][-1]; k=len(r['fontes'])
    assert ('{{fonte:%d}}'%k) in r['statement'],o
    r['statement']=tira_marcador(r['statement'],k); r['fontes']=r['fontes'][:-1]
    r['alternativas'][-1]['texto']=novoE; r['apos_alternativas']=''
    extra=[]
    if '{{img:2}}' in bloco and o=='P9866-Q022':
        extra=[r['imagens_src'][1]]; bloco=bloco.replace('{{img:2}}','{{imgx:1}}'); REM[o]=[2]
    if o=='P9876-Q021':
        extra=[IMG+'/P9876_infografico-000.png']; bloco=bloco+'\n\n{{imgx:1}}'
    BLOCOS[o]=(bloco,fonte,alvos,extra)
    mot(o,"texto-base que veio depois da alternativa E (e o cabeçalho 'Leia o texto… questões %d–%d' %s) levado, com a fonte dele, para as questões %s"%(fx[0],fx[-1],'grudado nela' if cab and cab not in apos else 'no começo do texto',' / '.join(a.split('-Q')[1] for a in alvos)))
for o,(bloco,fonte,alvos,extra) in BLOCOS.items():
    for a in alvos:
        t=W[a]; s=t['statement']
        for k in range(len(t['fontes']),0,-1): s=s.replace('{{fonte:%d}}'%k,'{{fonte:%d}}'%(k+1))
        pre=bloco+'\n\n{{fonte:1}}\n\n'
        t['statement']=pre+s; t['fontes']=[fonte]+t['fontes']
        if extra: EXTRA.setdefault(a,[]).extend(extra)
        mot(a,'texto-base (vindo do fim da questão %s) posto no começo da questão, com a fonte dele'%o.split('-Q')[1])
# ---------------------------------------------------------------- C) hífens (confere no texto cru do PDF)
RAW={}
def cru(pid):
    if pid not in RAW:
        RAW[pid]=subprocess.run(['pdftotext','-raw',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','')
    return RAW[pid]
def desfaz(s,pid):
    t=cru(pid); mud=[]
    def f(m):
        w=m.group(0); a,b=w.split('-',1)
        if not (a.islower() or a[1:].islower()) : return w
        brk=re.search(re.escape(a)+r'-\s*\n\s*'+re.escape(b)+r'(?![\wÀ-ÿ])',t) is not None
        mid=re.search(r'(?<![\wÀ-ÿ])'+re.escape(w)+r'(?![\wÀ-ÿ])',t) is not None
        if brk and not mid and b.lower() not in U.CL: mud.append((w,a+b)); return a+b
        return w
    return re.sub(r'(?<![\wÀ-ÿ-])[A-Za-zÀ-ÿ]{2,}-[a-zà-ÿ]{2,}(?![\wÀ-ÿ-])',f,s),mud
HIF={}
for o,r in W.items():
    if o.split('-Q')[0] not in ['P9832','P9837','P9842','P9847','P9852','P9857','P9862','P9866','P9876','P9880']: continue
    if not (o in MOT or any('hífen' in a for a in r.get('alertas',[]))): continue
    pid=o.split('-Q')[0]; todos=[]
    for campo in ('statement','apos_alternativas'):
        r[campo],m=desfaz(r.get(campo) or '',pid); todos+=m
    for x in r['alternativas']: x['texto'],m=desfaz(x['texto'],pid); todos+=m
    r['fontes']=[desfaz(f,pid)[0] for f in r['fontes']]
    if todos: mot(o,'hífen de quebra de linha conferido no texto do PDF (palavra sem hífen: %s); hífens de ênclise/composto mantidos'%', '.join(sorted({b for a,b in todos})))
    elif any('hífen' in a for a in r.get('alertas',[])): mot(o,'hífens conferidos no texto do PDF: todos são da palavra (ênclise/composto)')
# ---------------------------------------------------------------- grava
C=json.load(open(CF)) if os.path.exists(CF) else {}
for o in list(C):
    if o!='_casa' and isinstance(C[o],dict) and C[o].get('_script')=='01_textos_base': del C[o]
C.setdefault('_casa',{})
for o,motivos in MOT.items():
    r,r0=W[o],ORIG[o]; e={'_script':'01_textos_base','motivo':'; '.join(motivos)}
    if r['statement']!=r0['statement']: e['statement_sub']=[['(?s)\\A.*\\Z',r['statement']]]
    alts={x['letra']:x['texto'] for x,y in zip(r['alternativas'],r0['alternativas']) if x['texto']!=y['texto']}
    if alts: e['alternativas']=alts
    if r['apos_alternativas']!=r0['apos_alternativas']: e['apos_alternativas']=r['apos_alternativas']
    if r['fontes']!=r0['fontes']: e['fontes']=r['fontes']
    if o in REM: e['remove_imagens']=REM[o]
    if o in EXTRA: e['imagens_extra']=EXTRA[o]
    C[o]=e
    if o in CAS: e['atualiza_texto']=True   # questão já publicada (id >= 10000): o texto corrigido substitui o publicado
    if o in CAS and r['statement']!=r0['statement']: C['_casa'][o]=[CAS[o],'mesma questão; o texto-base (que o extrator tinha deixado em outra questão) foi posto no começo do enunciado']
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
print('origens corrigidas:',len(MOT),'| com _casa:',sum(1 for o in C['_casa']))

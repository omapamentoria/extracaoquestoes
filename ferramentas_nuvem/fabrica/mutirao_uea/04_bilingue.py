# UEA: nas provas de 2017, 2018, 2019, 2023 e no SIS, as questões 09–12 vêm em INGLÊS e em ESPANHOL (o aluno escolhe uma língua).
# O extrator ligou o texto em espanhol (e as 4 questões em espanhol) a todas as questões e deixou o texto em inglês "não ligado".
# Este passo (antes do roda_lote, sobre o questoes.json de cada prova) refaz: inglês (id ...-ING, idioma "inglês") com o texto em
# inglês como texto-base, e espanhol (id ...-ESP, idioma "espanhol") com o texto e as 4 questões copiados do PDF. O gabarito
# oficial tem uma letra só por número (vale para as duas línguas; conferido pelo conteúdo).
# Uso: 04_bilingue.py <PID> [--seco]   (--seco só mostra o que faria)
import json,re,copy,sys,glob,subprocess,os
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica','/home/user/extracaoquestoes/ferramentas_nuvem/enem']
import mutirao_util as U
from catalogo import CAT
R='/home/user/extracaoquestoes'
pid=sys.argv[1]; SECO='--seco' in sys.argv
base=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}')[0]
F=base+'/questoes.json'; qs=json.load(open(F))
if any(q.get('idioma') for q in qs): print('já feito',pid); sys.exit()
tb=json.load(open(base+'/textos_base.json')); nl=json.load(open(base+'/textos_nao_ligados.json'))
by={q['numero']:q for q in qs}
def lang(t):
    t=' '+re.sub(r"[^a-záéíóúñà-ü ]"," ",t.lower())+' '
    en=sum(t.count(w) for w in (' the ',' of ',' and ',' is ',' to ',' in ',' that '));es=sum(t.count(w) for w in (' el ',' la ',' los ',' una ',' que ',' en ',' del ',' las '))
    return 'en' if en>es else 'es'
sp=[t for t in tb if t.get('faixa_questoes') and t['faixa_questoes'][0]==9 and lang(t['texto'])=='es']
assert len(sp)==1,[ (t['id'],lang(t['texto'])) for t in tb if t.get('faixa_questoes')]
sp=sp[0]; nums_tb=[int(o.split('-Q')[1]) for o in sp['questoes']]
ing=[t for t in nl if t['texto'].startswith('Leia o texto') and lang(t['texto'])=='en']
print(pid,'espanhol',sp['id'],'questões',nums_tb,'| inglês',[ (t['id'],faixa) for t in ing for faixa in [U.faixa(t['texto'][:200])]])
ctexto=U.limpa_base(sp['texto']).strip()
partes=re.split(r"\*\*Quest[ãa]o (\d\d)\*\*\s*",ctexto)
cabes=re.match(r"Leia o texto para responder às questões de \*\*09\*\* a \*\*12\*\*\.\s*",partes[0])
assert cabes,partes[0][:100]
base_es=partes[0].strip()          # cabeçalho + texto em espanhol (+ {{fonte:1}})
esq=[]
for i in range(1,len(partes),2):
    n=int(partes[i]); c=partes[i+1].strip(); m=re.split(r"\n\n\(([A-E])\)\s*",c); stem=m[0].strip()
    alts=[{"letra":m[k],"texto":re.sub(r"\s*\n+\s*"," ",m[k+1]).strip()} for k in range(1,len(m),2)]
    assert [a['letra'] for a in alts]==list("ABCDE"),(pid,n,[a['letra'] for a in alts]); esq.append((n,stem,alts))
assert [n for n,_,_ in esq]==[9,10,11,12],[n for n,_,_ in esq]
raw=subprocess.run(['pdftotext','-raw',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout
def credito(t):
    """crédito + notas de rodapé que vêm logo depois do texto no PDF, no formato do extrator: '(crédito) <sup>1</sup> nota'"""
    corpo=re.sub(r"\{\{fonte:\d\}\}|\{\{img:\d\}\}","",t).strip()
    ws=re.findall(r"[A-Za-zÀ-ÿ0-9’']+",corpo)[-6:]
    m=re.search(r"\W+".join(re.escape(w) for w in ws)+r"\W*\n",raw)
    assert m,(pid,ws)
    L=raw[m.end():].split("\n"); assert L[0].startswith("("),(pid,L[0])
    cred=L[0].strip(); i=1
    while not cred.endswith(")") and i<len(L): cred+=" "+L[i].strip(); i+=1
    notas=[]; cur=None
    while i<len(L):
        x=re.sub(r"[\x00-\x1f]","",L[i]).strip(); i+=1
        if re.fullmatch(r"\d",x) and int(x)==len(notas)+1 and i<len(L) and L[i].strip(): cur=[x,""]; notas.append(cur)
        elif re.match(r"(?i)(quest[ãa]o|confidencial|uea|leia|\d+ +uea)",x) or not x: 
            if cur is None and not x: continue
            break
        elif cur is not None: cur[1]=(cur[1][:-1]+x if cur[1].endswith("-") else (cur[1]+" "+x).strip())
        else: break
    return cred+"".join(f" <sup>{n}</sup> {tx}" for n,tx in notas)
import pdfplumber
novos_tb=[]; tbing={}
for k,t in enumerate(ing,1):
    fx=U.faixa(t['texto'][:200]); cr=credito(t['texto']) if '{{fonte:1}}' in t['texto'] else None
    e={'id':f"{pid}-TI{k}",'texto':t['texto'],'fontes':[cr] if cr else [],'imagens':[],'alertas':[],'paginas':t['paginas'],'faixa_questoes':[fx[0],fx[-1]],'questoes':[f"{pid}-Q{n:03d}-ING" for n in fx]}
    if '{{img:1}}' in t['texto']:
        pg=pdfplumber.open(R+'/'+CAT[pid]['caminho']).pages[t['paginas'][0]-1]; ims=pg.images; assert len(ims)==1,(pid,len(ims))
        im=ims[0]; kk=310/72; arq=f"{base}/img/TI{k}_img1.png"
        if not SECO:
            subprocess.run(['pdftoppm','-r','310','-f',str(t['paginas'][0]),'-l',str(t['paginas'][0]),'-x',str(int((im['x0']-3)*kk)),'-y',str(int((im['top']-3)*kk)),'-W',str(int((im['x1']-im['x0']+6)*kk)),'-H',str(int((im['bottom']-im['top']+6)*kk)),'-png','-singlefile',R+'/'+CAT[pid]['caminho'],arq[:-4]])
        e['imagens']=[{'id':1,'arquivo':f"img/TI{k}_img1.png",'pagina':t['paginas'][0],'bbox':[im['x0'],im['top'],im['x1'],im['bottom']]}]
    novos_tb.append(e)
    for n in fx: tbing[n]=e['id']
print(' inglês:',[(e['id'],e['faixa_questoes'],e['fontes'],bool(e['imagens'])) for e in novos_tb])
assert sorted(tbing)==[9,10,11,12],sorted(tbing)
novas=[]
for n in (9,10,11,12):
    q=by[n]; q['idioma']='inglês'; q['id']=f"{pid}-Q{n:03d}-ING"; q['cod']=f"Q{n:03d}-ING"
    q['textos_base_ids']=[tbing[n]]; q['texto_base_id']=tbing[n]; q['alertas']=[]; q['apos_alternativas']=''
    es=[e for e in esq if e[0]==n][0]
    r=copy.deepcopy(q); r.update(id=f"{pid}-Q{n:03d}-ESP",cod=f"Q{n:03d}-ESP",idioma="espanhol",enunciado=es[1],alternativas=es[2],textos_base_ids=[sp['id']],texto_base_id=sp['id'],fontes=[],imagens=[],alertas=[],anulada=False)
    novas.append(r)
for n in nums_tb:
    if n in (9,10,11,12): continue
    q=by[n]; q['textos_base_ids']=[b for b in q['textos_base_ids'] if b!=sp['id']]; q['texto_base_id']=(q['textos_base_ids'] or [None])[0]; q['alertas']=[]
sp['texto']=base_es; sp['questoes']=[f"{pid}-Q{n:03d}-ESP" for n in (9,10,11,12)]; sp['faixa_questoes']=[9,12]
if SECO: print(' (seco) stems es:',[e[1][:50] for e in esq]); sys.exit()
tb=[t for t in tb]+novos_tb
qs=qs+novas; qs.sort(key=lambda q:(q['numero'],q.get('idioma') or ''))
json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1); json.dump(tb,open(base+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('ok',len(qs))

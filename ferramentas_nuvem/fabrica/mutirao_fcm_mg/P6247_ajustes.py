# P6247 (FCM-MG Medicina 2017, PDF escaneado lido por OCR): transcrição conferida lendo cada página (dados em P6247_dados/parte*.py).
# Reescreve enunciado/alternativas/textos-base/figuras de todas as 55 questões, liga os textos-base às faixas certas,
# recorta as figuras da página (150 dpi) e insere a versão em ESPANHOL das questões 51-55 (ids P6247-Q05x-ESP; o inglês mantém o id da extração).
# Idempotente. Rodar: python3 P6247_ajustes.py   (não usar --reextrai depois)
import json,os,copy,subprocess,glob
R='/home/user/extracaoquestoes'
D=f'{R}/_banco/questoes/FCM-MG/2017/P6247'
PDF=f'{R}/_ocr/P6247.pdf'
AQUI=os.path.dirname(os.path.abspath(__file__))+'/P6247_dados'
TB={}; Q={}
for f in sorted(glob.glob(AQUI+'/parte*.py')): exec(open(f).read())
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json'))
orig={q['id']:q for q in qs if '-ESP' not in q['id']}
def crop(pg,x0,y0,x1,y1,nome):
    k=150/90
    subprocess.run(['pdftoppm','-r','150','-f',str(pg),'-l',str(pg),'-x',str(int(x0*k)),'-y',str(int(y0*k)),'-W',str(int((x1-x0)*k)),'-H',str(int((y1-y0)*k)),'-png','-singlefile',PDF,f'{D}/img/{nome}'],check=True)
def aplica(q,n,d):
    q['enunciado']=d['enunciado']; q['alternativas']=[{'letra':L,'texto':t} for L,t in sorted(d['alt'].items())]
    q['apos_alternativas']=''; q['fontes']=[]
    ids=[x if isinstance(x,str) else f'P6247-Q{x:03d}' for x in d['tb']]
    q['textos_base_ids']=list(d['tb']); q['texto_base_id']=d['tb'][0] if d['tb'] else None
    imgs=[]
    for k,(nome,pg,x0,y0,x1,y1) in enumerate(d.get('cortes',[]),1):
        crop(pg,x0,y0,x1,y1,nome); imgs.append({'id':k,'arquivo':f'img/{nome}.png','pagina':pg,'bbox':[round(v*0.8,1) for v in (x0,y0,x1,y1)]})
    q['imagens']=imgs
    if 'idioma' in d: q['idioma']=d['idioma']
    if 'gabarito' in d: q['gabarito']=d['gabarito']; q['anulada']=False
    q['alertas']=[]; q['status_revisao']='transcrita à mão (lida na imagem da página)'
for n,d in Q.items():
    aplica(orig[f'P6247-Q{n:03d}'],n,d)
# versão em espanhol das questões 51-55
qs=[q for q in qs if '-ESP' not in q['id']]
mol=orig['P6247-Q051']
for n,(enun,alt,gab) in ESP.items():
    q=copy.deepcopy(orig[f'P6247-Q{n:03d}']); q['id']=f'P6247-Q{n:03d}-ESP'; q['idioma']='espanhol'; q['gabarito']=gab; q['anulada']=False
    q['paginas']=[33] if n==51 else [34]; q.pop('caixas',None); q['recortes']=[]; q['status_revisao']='transcrita à mão (lida na imagem da página)'
    aplica(q,n,{'enunciado':enun,'alt':alt,'tb':['P6247-T12'],'idioma':'espanhol'}); q['paginas']=[33] if n==51 else [34]
    qs.append(q)
qs.sort(key=lambda q:(q['numero'],q.get('idioma') or ''))
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
# textos-base: só os que são texto compartilhado de verdade (T3,T5-T10 eram lixo: rótulos de matéria e pedaços de página)
modelo={'fontes':[],'imagens':[],'alertas':[],'recortes':[]}
novos=[]
for tid,d in TB.items():
    qids=[x if isinstance(x,str) else f'P6247-Q{x:03d}' for x in d['questoes']]
    novos.append({'id':tid,'texto':d['texto'],'fontes':[],'imagens':[],'alertas':[],'paginas':d['paginas'],'faixa_questoes':[d['questoes'][0] if not isinstance(d['questoes'][0],str) else 51,d['questoes'][-1] if not isinstance(d['questoes'][-1],str) else 55],'questoes':qids,'recortes':[]})
json.dump(novos,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
nl=f'{D}/textos_nao_ligados.json'
if os.path.exists(nl): json.dump([],open(nl,'w'))
print('ok',len(qs),'questões,',len(novos),'textos-base')

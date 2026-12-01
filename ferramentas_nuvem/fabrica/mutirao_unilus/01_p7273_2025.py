# UNILUS 2025 (P7273): textos-base de Q1-2 (cartum, imagem recortada da pág. 3) e Q3-9 (Djamila Ribeiro, que o extrator deixou em apos_alternativas da Q2);
# Q32/Q33 misturadas com a tirinha da Q35, que o extrator não achou (inserida; gabarito oficial B); Q40 com sobras da redação. Idempotente.
import json,copy,re
D='/home/user/extracaoquestoes/_banco/questoes/UNILUS/2025/P7273'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['numero']:q for q in qs}
if not any(t['id']=='P7273-T0' for t in tbs):
    apos=por[2]['apos_alternativas'].strip()
    apos=re.sub(r'^Leia o capítulo.*?questões de \*\*03\*\* a \*\*09\*\*\.\s*','',apos,flags=re.S)
    tbs.append({'id':'P7273-T0','texto':'Leia o cartum de Caetano Cury, publicado no perfil do Instagram @teoeominimundo em 21.06.2024, para responder às questões **01** e **02**.\n\n{{img:1}}','fontes':[],
      'imagens':[{'id':1,'arquivo':'img/T0_img1.png','pagina':3,'bbox':[26,69,281,324]}],'alertas':[],'paginas':[3],'faixa_questoes':[1,2],'questoes':['P7273-Q001','P7273-Q002'],'recortes':[]})
    tbs.append({'id':'P7273-T3','texto':'Leia o capítulo “Reconheça os privilégios da branquitude”, escrito pela filósofa Djamila Ribeiro em seu livro *Pequeno Manual Antirracista,* para responder às questões de **03** a **09**.\n\n'+apos.replace('*Pequeno* *Manual Antirracista,*','').strip()+'\n\n{{fonte:1}}',
      'fontes':['(*Pequeno Manual Antirracista*, 2019.) <sup>1</sup>Grada Kilomba é uma escritora portuguesa, psicóloga e artista multidisciplinar cujas obras se debruçam sobre questões de gênero, racismo, memória e pós-colonialismo.'],
      'imagens':[],'alertas':[],'paginas':[3,4,5],'faixa_questoes':[3,9],'questoes':['P7273-Q%03d'%k for k in range(3,10)],'recortes':[]})
    for k in (1,2): por[k]['textos_base_ids']=['P7273-T0']; por[k]['texto_base_id']='P7273-T0'
    for k in range(3,10): por[k]['textos_base_ids']=['P7273-T3']; por[k]['texto_base_id']='P7273-T3'
    por[2]['enunciado']=por[2]['enunciado'].replace('\n\n{{fonte:1}}',''); por[2]['fontes']=[]; por[2]['apos_alternativas']=''
    # Q32 / Q33 / Q35
    q=por[32]; q['enunciado']='In the excerpt from the first paragraph “Paris has left them <u>underwhelmed”,</u> the underlined word can be replaced, without meaning change, by'
    img=q['imagens']; q['imagens']=[]
    q=por[33]; q['enunciado']=q['enunciado'].replace('{{fonte:1}}\n\n',''); q['fontes']=[]; q['apos_alternativas']=''
    q['alternativas'][-1]['texto']='“expectations”.'
    n=copy.deepcopy(por[32]); n.pop('caixas',None)
    n.update(id='P7273-Q035',numero=35,textos_base_ids=[],texto_base_id=None,enunciado='Read the comic strip by Charles M. Schulz.\n\n{{img:1}}\n\n{{fonte:1}}\n\nIn the comic strip, the boy’s behavior suggests that he',
      fontes=['(*The Complete Peanuts 1953-1954 (Volume Two)*, 2004.)'],alternativas=[{'letra':L,'texto':t} for L,t in zip('ABCDE',['is creative.','has low self-esteem.','has an adventurous nature.','is compassionate.','is persistent.'])],
      apos_alternativas='',imagens=[dict(img[0],arquivo='img/Q035_img1.png')],gabarito='B',anulada=False,alertas=[],recortes=[])
    import shutil; shutil.copy(D+'/img/Q032_img1.png',D+'/img/Q035_img1.png')
    tbs[[t['id'] for t in tbs].index('P7273-T1')]['questoes']=['P7273-Q031','P7273-Q032','P7273-Q033','P7273-Q034']
    qs.append(n)
    # Q40
    q=por[40]; q['fontes']=q['fontes'][:1]; q['apos_alternativas']=''; q['enunciado']=re.sub(r'\n\n\{\{fonte:[234]\}\}','',q['enunciado']); q['paginas']=[13]
    for x in qs: 
        if x['numero'] in (2,14,33,40): x['alertas']=[]
    qs.sort(key=lambda q:q['numero'])
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('ok')

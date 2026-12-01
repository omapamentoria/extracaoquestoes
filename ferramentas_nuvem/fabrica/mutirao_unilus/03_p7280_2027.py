# UNILUS 2027 (P7280): textos-base de Q3-8 (Senhora, que o extrator deixou em apos_alternativas da Q2 e no fim da alt. E da Q2) e Q9-10 (cartum,
# preso à alt. E da Q8, imagem em Q008_img1); fórmulas da Q18 lidas do recorte; hífens de quebra de linha; Q40 sem as sobras da redação. Idempotente.
import json,re
D='/home/user/extracaoquestoes/_banco/questoes/UNILUS/2027/P7280'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['numero']:q for q in qs}
if not any(t['id']=='P7280-T3' for t in tbs):
    q2=por[2]; fontes=q2['fontes'][0]
    corpo=re.sub(r'(?m)^(?:1|5|10|15) (?=[A-Z—])','',q2['apos_alternativas'].strip()).replace('esca-pava','escapava')
    tbs.append({'id':'P7280-T3','texto':'Leia um trecho de *Senhora*, romance de José de Alencar, publicado originalmente em folhetim, em 1874, para responder às questões de **03** a **08**.\n\n'+corpo+'\n\n{{fonte:1}}',
      'fontes':[fontes],'imagens':[],'alertas':[],'paginas':[3,4],'faixa_questoes':[3,8],'questoes':['P7280-Q%03d'%k for k in range(3,9)],'recortes':[]})
    im=por[8]['imagens'][0]
    tbs.append({'id':'P7280-T4','texto':'Leia o cartum de Adão Iturrusgarai, publicado no perfil @adaoiturrusgarai do Instagram em 22.05.2026, para responder às questões **09** e **10**.\n\n{{img:1}}',
      'fontes':[],'imagens':[dict(im,id=1)],'alertas':[],'paginas':[5],'faixa_questoes':[9,10],'questoes':['P7280-Q009','P7280-Q010'],'recortes':[]})
    q2['enunciado']=q2['enunciado'].replace('{{fonte:1}}\n\n',''); q2['fontes']=[]; q2['apos_alternativas']=''
    q2['alternativas'][-1]['texto']='personificação.'
    q8=por[8]; q8['alternativas'][-1]['texto']='árcade.'; q8['imagens']=[]
    q8['enunciado']=q8['enunciado'].replace('prosa-dor','prosador')
    for k in range(3,9): por[k]['textos_base_ids']=['P7280-T3']; por[k]['texto_base_id']='P7280-T3'
    for k in (9,10): por[k]['textos_base_ids']=['P7280-T4']; por[k]['texto_base_id']='P7280-T4'
    q=por[18]; fig=q['imagens'][3]; q['imagens']=[dict(fig,id=1)]
    q['enunciado']=('Considere o triângulo retângulo ABC, reto em C, com AC = 5 cm, BC = x cm e o ângulo \\(\\widehat{BAC}\\) = α. Considere também o triângulo retângulo BCD, reto em B, com CD = (x + 8) cm e o ângulo \\(\\widehat{BDC}\\) = β, de modo que o lado \\(\\overline{BC}\\) é comum aos dois triângulos, conforme mostra a figura.\n\n{{img:1}}\n\n*fora de escala*\n\nSabendo que tg α = 2,4, o valor de cos β é igual a:')
    for n in (22,28):
        q=por[n]
        for a,b in (('nave-gadas','navegadas'),('perso-nificando','personificando')):
            q['enunciado']=q['enunciado'].replace(a,b); q['fontes']=[f.replace(a,b) for f in q['fontes']]
            for x in q['alternativas']: x['texto']=x['texto'].replace(a,b)
    q=por[40]; q['fontes']=[]; q['apos_alternativas']=''; q['paginas']=[13]; q['enunciado']=re.sub(r'(\{\{fonte:\d\}\}\s*)+','',q['enunciado'])
    q['alternativas'][-1]['texto']='0,4 A.'
    for x in qs:
        if x['numero'] in (2,8,18,22,28,30,35,40): x['alertas']=[]
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('ok')

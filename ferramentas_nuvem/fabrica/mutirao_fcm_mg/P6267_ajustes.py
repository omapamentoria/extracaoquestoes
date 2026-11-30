# FCM-MG 2023 1º sem (P6267): ajustes da extração. Idempotente.
import json,re
R='/home/user/extracaoquestoes'; D=R+'/_banco/questoes/FCM-MG/2023/P6267'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json'))
por={q['numero']:q for q in qs}; tb={t['id']:t for t in tbs}
def rep(n,old,new,campo=None):
    q=por[n]; alvos=[('enunciado',q)]+[(a['letra'],a) for a in q['alternativas']]
    for nome,o in alvos:
        k='enunciado' if nome=='enunciado' else 'texto'
        if campo and nome!=campo: continue
        if old in o[k]: o[k]=o[k].replace(old,new,1); return
    if not any(new in (o['enunciado'] if nm=='enunciado' else o['texto']) for nm,o in alvos): raise SystemExit(f'Q{n}: nao achei {old[:40]!r}')
def liga(tid,nums):
    for n in nums:
        q=por[n]
        if tid not in q['textos_base_ids']: q['textos_base_ids']=q['textos_base_ids']+[tid]
        q['texto_base_id']=q['textos_base_ids'][0]
    tb[tid]['questoes']=[f'P6267-Q{n:03d}' for n in nums]; tb[tid]['faixa_questoes']=[nums[0],nums[-1]]
# cabeçalhos de seção ("BIOLOGIA – QUESTÕES DE 16 A 30") não são texto-base
for tid in ['P6267-T4','P6267-T5','P6267-T6','P6267-T7']:
    for q in qs:
        if tid in q['textos_base_ids']:
            q['textos_base_ids']=[x for x in q['textos_base_ids'] if x!=tid]; q['texto_base_id']=q['textos_base_ids'][0] if q['textos_base_ids'] else None
    tb.pop(tid,None)
liga('P6267-T3',[11,12,13,14,15])
# poema de Leminski: verso partido
t1=tb['P6267-T1']
t1['texto']=t1['texto'].replace('Tinha coisas que matavam na certa. Pepino com leite','Tinha coisas que matavam na certa.  \nPepino com leite')
# Q11 versos
H='  \n'
rep(11,'Um dia um tufão furibundo abateu-o pela raiz. O cacto tombou atravessado na rua, Quebrou os beirais do casario fronteiro, Impediu o trânsito de bondes, automóveis, carroças.','Um dia um tufão furibundo abateu-o pela raiz.'+H+'O cacto tombou atravessado na rua,'+H+'Quebrou os beirais do casario fronteiro,'+H+'Impediu o trânsito de bondes, automóveis, carroças.')
rep(11,'Jardim da pensãozinha burguesa. Gatos espapados ao sol. A tiririca sitia os canteiros chatos. O sol acaba','Jardim da pensãozinha burguesa.'+H+'Gatos espapados ao sol.'+H+'A tiririca sitia os canteiros chatos.'+H+'O sol acaba')
rep(11,'Quando eu tinha seis anos Ganhei um porquinho da índia. Que dor de coração me dava Por que','Quando eu tinha seis anos'+H+'Ganhei um porquinho da índia.'+H+'Que dor de coração me dava'+H+'Por que')
rep(12,'minha\n\n[vida, inclusive o porquinho-da-índia que\n\n[me deram','minha'+H+'[vida, inclusive o porquinho-da-índia que'+H+'[me deram')
rep(13,'Pasárgada tem tudo É outra civilização  \nTem um processo seguro De impedir','Pasárgada tem tudo'+H+'É outra civilização'+H+'Tem um processo seguro'+H+'De impedir')
# Q32: ℓ
for L in 'ABCD': 
    a=[x for x in por[32]['alternativas'] if x['letra']==L][0]; a['texto']=a['texto'].replace('KC**l**O','KCℓO')
# Q36 (anulada): reescrita com recortes da página 19
q=por[36]; I=lambda i,arq,bb:{'id':i,'arquivo':arq,'pagina':19,'bbox':bb}
old={i['id']:i for i in q['imagens']}
if not any('eq1' in i['arquivo'] for i in q['imagens']):
    q['imagens']=[I(1,'img/Q036_eq1.png',[88,296,451,372]),dict(old[1],id=2),dict(old[2],id=3),I(4,'img/Q036_altB.png',[112,564,222,634]),I(5,'img/Q036_altC.png',[112,633,222,701]),dict(old[4],id=6)]
    q['enunciado']='Observe a equação de uma reação química de adição, onde o íon positivo entra, de preferência, no carbono mais hidrogenado, de acordo com a regra de Markownikoff.\n\n{{img:1}}\n\nAnalisando a equação acima e a preferência na adição, qual deveria ser o produto de maior rendimento na reação representada pela seguinte equação química:\n\n{{img:2}}'
    for a,k in zip(q['alternativas'],[3,4,5,6]): a['texto']='{{img:%d}}'%k
q['alertas']=[]
# Q46 / Q49
rep(46,'osso humano em\n\num tratado','osso humano em um tratado')
q=por[49]
q['enunciado']=q['enunciado'].split('Considere-se que')[0]+'Considere-se que no trecho sombreado – isto é, para \\(t_1 \\leq t \\leq t_3\\) – a concentração e o tempo sejam grandezas inversamente proporcionais entre si. Conhecidos os pares de valores \\((t_1, C_1)\\) e \\((t_3, C_3)\\), deseja-se obter o par \\((t_2, C_2)\\), sendo o intante \\(t_2\\) a média aritmética simples dos instantes \\(t_1\\) e \\(t_3\\), ou seja: \\(t_2 = \\frac{t_1+t_3}{2}\\). Assinale a alternativa que melhor representa a expressão correspondente à concentração desejada:'
for a,f in zip(q['alternativas'],[r'\(C_2 = \frac{C_1+C_3}{2}\)',r'\(C_2 = \frac{2t_1C_1}{t_1+t_3}\)',r'\(C_2 = \frac{C_1C_3}{t_1+t_3}\)',r'\(C_2 = \frac{C_1+2C_3}{t_1+t_3}\)']): a['texto']=f
# Q51-55: história em quadrinhos (T8) e reportagem (T9, com a foto que o extrator deixou em Q52)
q52=por[52]
if q52['imagens']:
    im=q52['imagens'][0]; tb['P6267-T9']['imagens']=[dict(im,id=1)]; q52['imagens']=[]
    tb['P6267-T9']['texto']='{{img:1}}\n\n'+tb['P6267-T9']['texto']
    for a in q52['alternativas']: a['texto']=re.sub(r'\s*\{\{img:1\}\}','',a['texto'])
    q52['enunciado']=re.sub(r'\s*\{\{img:1\}\}','',q52['enunciado']); q52['apos_alternativas']=re.sub(r'\s*\{\{img:1\}\}','',q52['apos_alternativas'])
tb['P6267-T8']['texto']=tb['P6267-T8']['texto'].replace('**INGLÊS** – QUESTÕES DE 51 A 55\n\n','')
liga('P6267-T8',[51,52]); liga('P6267-T9',[53,54,55])
for n in (15,53): por[n]['alertas']=[]
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(list(tb.values()),open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
print('P6267 ok')

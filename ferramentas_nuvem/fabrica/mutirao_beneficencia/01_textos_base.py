# Beneficência Portuguesa 2027 (P6037): o extrator ligou o poema "Desleitos" a Q1-Q6 e deixou a tirinha (Q1-2), a crônica (Q3-5) e o texto do
# Eagleman (Q9-10) fora. Aqui: monta os 3 textos-base que faltam, deixa o poema só em Q6-8 e acerta hífens (U+00AD sem espaço = hífen da palavra;
# U+00AD + espaço = quebra de linha, junta). Rodar ANTES do roda_lote.py (sem --reextrai). Idempotente (marca "m01").
import json,re,subprocess,os
R='/home/user/extracaoquestoes'; D=R+'/_banco/questoes/Beneficência Portuguesa/2027/P6037'
PDF=R+'/DRIVE NOVO/Privadas/Beneficência Portuguesa/2027/prova II - objetiva'
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['numero']:q for q in qs}
if not any(t.get('m01') for t in tbs):
    # --- tirinha (imagem da página 3, lida do próprio PDF)
    bbox=[77.0,83.0,247.0,315.0]
    os.makedirs(D+'/img',exist_ok=True)
    subprocess.run(['pdftoppm','-f','3','-l','3','-r','200','-png','-x',str(round(bbox[0]*200/72)),'-y',str(round(bbox[1]*200/72)),'-W',str(round((bbox[2]-bbox[0])*200/72)),'-H',str(round((bbox[3]-bbox[1])*200/72)),'-singlefile',PDF,D+'/img/T3_img1'],check=True)
    def tb(i,txt,fontes,imgs,lo,hi,pg):
        t={'id':f'P6037-T{i}','texto':txt,'fontes':fontes,'imagens':imgs,'alertas':[],'paginas':[pg],'faixa_questoes':[lo,hi],
           'questoes':[por[k]['id'] for k in range(lo,hi+1)],'recortes':[],'m01':True}
        for k in range(lo,hi+1):
            por[k]['texto_base_id']=t['id']; por[k]['textos_base_ids']=[t['id']]
        return t
    # poema: só Q6-8
    T1=[t for t in tbs if t['id']=='P6037-T1'][0]; T1.update(faixa_questoes=[6,8],questoes=[por[k]['id'] for k in (6,7,8)],m01=True)
    for k in (1,2,3,4,5): por[k]['textos_base_ids']=[]; por[k]['texto_base_id']=None
    for k in (6,7,8): por[k]['textos_base_ids']=['P6037-T1']; por[k]['texto_base_id']='P6037-T1'
    # crônica (Q3-5): cabeçalho colado na alternativa E da Q2, corpo em apos_alternativas da Q2, fonte+nota na fonte da Q2
    q2=por[2]; E=q2['alternativas'][-1]; m=re.search(r'\s*(Leia a crônica.*)$',E['texto'],re.S); hdr=m.group(1).strip(); E['texto']=E['texto'][:m.start()].rstrip()
    corpo=q2['apos_alternativas'].strip(); fo=q2['fontes'][0]
    q2['enunciado']=re.sub(r'\{\{fonte:1\}\}\s*','',q2['enunciado']).strip(); q2['fontes']=[]; q2['apos_alternativas']=''
    q2['alertas']=[a for a in q2.get('alertas',[]) if 'depois das alternativas' not in a]
    tbs.append(tb(3,hdr+'\n\n'+corpo+'\n\n{{fonte:1}}',[fo],[],3,5,3))
    # Eagleman (Q9-10): cabeçalho na 1ª linha do apos_alternativas da Q8, fonte na fonte da Q8
    q8=por[8]; a=q8['apos_alternativas'].strip(); fo=q8['fontes'][0]
    q8['enunciado']=re.sub(r'\{\{fonte:1\}\}\s*','',q8['enunciado']).strip(); q8['fontes']=[]; q8['apos_alternativas']=''
    q8['alertas']=[x for x in q8.get('alertas',[]) if 'depois das alternativas' not in x]
    tbs.append(tb(4,a+'\n\n{{fonte:1}}',[fo],[],9,10,4))
    # tirinha (Q1-2)
    tbs.append(tb(5,'Considere a tirinha do cartunista Pablo Carballo, publicada no perfil @opablocarballo do Instagram em 08.02.2026, para responder às questões **01** e **02**.\n\n{{img:1}}',[],
                  [{'id':1,'arquivo':'img/T3_img1.png','pagina':3,'bbox':bbox}],1,2,3))
# --- hífens
def h(s):
    if not isinstance(s,str): return s
    s=re.sub(r'\b(low|Low)­ (and|or)\b',r'\1- \2',s)     # "low- and middle-income"
    s=re.sub(r'(\w)­ (\w)',r'\1\2',s)                  # quebra de linha
    return s.replace('­','-')                          # hífen da palavra
def rec(o):
    if isinstance(o,dict): return {k:(v if k in('caixas','bbox') else rec(v)) for k,v in o.items()}
    if isinstance(o,list): return [rec(x) for x in o]
    return h(o)
qs=rec(qs); tbs=rec(tbs)
json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
print('ok',len(qs),len(tbs))

# Textos-base que o extrator perdeu (ficam no alto da página, antes da 1ª questão, ou são tira/charge/gráfico em vetor).
# Lidos direto do PDF (texto selecionável, por coluna; figuras recortadas por bbox da página). Idempotente (marca "m04" no texto-base).
# Rodar depois do 00 e do 01. Cada caso: prova, página, ligar às questões lo..hi.
import json,glob,os,re,subprocess,sys,copy
R='/home/user/extracaoquestoes'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _extrai_coluna import extrai
CAT={x['id']:x for x in json.load(open(R+'/_banco/catalogo_drive2/drive2_fasm_santa_marcelina.json'))}
def pdf(pid): return f"{R}/{CAT[pid]['caminho']}"
def carrega(pid):
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0])
    return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def recorta(pid,D,pg,bb,nome):
    x0,y0,x1,y1=[v*150/72 for v in bb]; os.makedirs(D+'/img',exist_ok=True)
    subprocess.run(['pdftoppm','-f',str(pg),'-l',str(pg),'-r','150','-x',str(int(x0)),'-y',str(int(y0)),'-W',str(int(x1-x0)),'-H',str(int(y1-y0)),'-png','-singlefile',pdf(pid),f'{D}/img/{nome}'],check=True)
    return {'id':0,'arquivo':f'img/{nome}.png','pagina':pg,'bbox':list(bb)}
def liga(qs,tbs,pid,tb,lo,hi):
    por={q['numero']:q for q in qs}; n=max([int(x['id'].split('-T')[1]) for x in tbs]+[0])+1; tb['id']=f'{pid}-T{n}'
    tb.update(alertas=[],faixa_questoes=[lo,hi],questoes=[por[k]['id'] for k in range(lo,hi+1) if k in por],recortes=[],m04=True)
    tbs.append(tb)
    for k in range(lo,hi+1):
        if k in por: por[k]['textos_base_ids']=(por[k].get('textos_base_ids') or [])+[tb['id']]; por[k]['texto_base_id']=por[k].get('texto_base_id') or tb['id']
def reset():   # refaz tudo do zero: tira os textos-base m04 e as ligações
    for D in glob.glob(f'{R}/_banco/questoes/*/*/P6[12]??'):
        tbs=json.load(open(D+'/textos_base.json')); ids={t['id'] for t in tbs if t.get('m04')}
        if not ids: continue
        qs=json.load(open(D+'/questoes.json'))
        for q in qs: q['textos_base_ids']=[b for b in q.get('textos_base_ids') or [] if b not in ids]; q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
        json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump([t for t in tbs if not t.get('m04')],open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
reset()
def novo(pid,tag,header,lo,hi,pg=None,texto_bbox=None,modo='prosa',extra_par='',fonte=None,imgs=(),antes_fonte='',col_x0=None,subs=()):
    D,qs,tbs=carrega(pid)
    if any(t.get('m04') and t.get('tag')==tag for t in tbs): return
    partes=[header]
    if texto_bbox:
        corpo=extrai(pdf(pid),pg,texto_bbox,modo,col_x0).split('\n\n')
        if fonte and re.match(r'^\*?\(.*\)\*?$',corpo[-1].strip()): corpo=corpo[:-1]   # a fonte vem separada
        c='\n\n'.join(corpo)
        for a,b in subs: assert a in c,(pid,a); c=c.replace(a,b)
        partes.append(c)
    if extra_par: partes.append(extra_par)
    im=[]
    for k,(ipg,bb,nome) in enumerate(imgs,1):
        i=recorta(pid,D,ipg,bb,nome); i['id']=k; im.append(i); partes.append('{{img:%d}}'%k)
    if antes_fonte: partes.append(antes_fonte)
    if fonte: partes.append('{{fonte:1}}')
    tb={'texto':'\n\n'.join(partes),'fontes':[fonte] if fonte else [],'imagens':im,'paginas':[pg or (imgs[0][0] if imgs else 0)],'tag':tag}
    liga(qs,tbs,pid,tb,lo,hi); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
    print(pid,tag,'-> questões',lo,'a',hi)
# ---- textos (colunas lidas do PDF)
novo('P6165','ini','Leia o trecho para responder às questões de números **01** a **04**.',1,4,3,(34,50,295,312),fonte='(Jorge Coli. *O que é arte*, 2010. Adaptado.)')
novo('P6168','ini','Leia o texto para responder às questões de números **01** a **04**.',1,4,3,(34,45,293,598),fonte='(Pasquale Cipro Neto. *Folha de S.Paulo*, 06.12.2012. Adaptado.)')
novo('P6183','ini','Leia o poema de Raimundo Correia (1859-1911) para responder às questões de números **01** a **03**.',1,3,2,(34,55,293,300),modo='verso',fonte='(*Melhores poemas*, 2001.)')
# ---- tiras / charges / gráfico (imagem recortada da página)
novo('P6164','ini','Examine a tira *Calvin e Haroldo* para responder às questões de números **01** e **02**.',1,2,imgs=[(3,(34,72,290,399),'TB04_P6164_tira')],fonte='(www.kdimagens.com. Adaptado.)')
novo('P6213','ini','Examine a tirinha de André Dahmer para responder às questões de números **01** e **02**.',1,2,imgs=[(3,(34,59,291,290),'TB04_P6213_tirinha')],fonte='(www.instagram.com)')
novo('P6231','ini','Considere a charge de Adão Iturrusgarai, publicada no perfil @adaoiturrusgarai do Instagram em 09.02.2026, para responder às questões de números **01** a **03**.',1,3,imgs=[(2,(49,82,276,326),'TB04_P6231_charge')])
novo('P6170','ini','Leia o trecho do conto “Teoria do medalhão”, de Machado de Assis, para responder às questões de números **01** a **03**.',1,3,3,(34,58,293,285),fonte='(*Contos: uma antologia*, 1998.)',subs=[('Pitt*','Pitt\\*'),('\n\n* William','\n\n\\* William')])

# ---- cópias (a mesma figura vale para duas questões que o extrator separou) e correções no lugar
def copia_img(pid,tag,header,lo,hi,de_q,fonte=None):
    D,qs,tbs=carrega(pid)
    if any(t.get('m04') and t.get('tag')==tag for t in tbs): return
    q=[x for x in qs if x['numero']==de_q][0]; i=copy.deepcopy(q['imagens'][0]); nome=f'img/TB04_{pid}_{tag}.png'
    subprocess.run(['cp',f"{D}/{i['arquivo']}",f"{D}/{nome}"],check=True); i.update(id=1,arquivo=nome)
    tb={'texto':header+'\n\n{{img:1}}'+('\n\n{{fonte:1}}' if fonte else ''),'fontes':[fonte] if fonte else [],'imagens':[i],'paginas':i['pagina'] and [i['pagina']],'tag':tag}
    liga(qs,tbs,pid,tb,lo,hi); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print(pid,tag,'-> questões',lo,'a',hi)
copia_img('P6162','q2','**Instrução:** Leia a tirinha para responder às questões de números **01** e **02**.',2,2,1,'(www.tirinhasdoze.com. Adaptado.)')
copia_img('P6168','q16','Leia o infográfico para responder às questões de números **15** e **16**.',16,16,15)
# P6162 Q1: lixo da capa ("Prova de" + data) colado no começo do enunciado
D,qs,tbs=carrega('P6162'); q=qs[0]
if q['enunciado'].startswith('Prova de**'):
    q['enunciado']=re.sub(r'^Prova de\*\*\n\n\{\{fonte:1\}\}\n\n','',q['enunciado']).replace('{{fonte:2}}','{{fonte:1}}'); q['fontes']=q['fontes'][1:]
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); print('P6162 Q1 limpa')
# P6187 T5: a tirinha (Snoopy) não foi extraída
D,qs,tbs=carrega('P6187'); t=[x for x in tbs if x['id']=='P6187-T5'][0]
if not t['imagens']:
    i=recorta('P6187',D,4,(56,59,269,313),'TB04_P6187_tirinha'); i['id']=1; t['imagens']=[i]
    t['texto']='Leia a tirinha de Charles M. Schulz para responder às questões **05** e **06**.\n\n{{img:1}}\n\n{{fonte:1}}'
    json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('P6187 T5 com imagem')
# P6218 T2: texto e gráfico das questões 41 a 45 estavam truncados
D,qs,tbs=carrega('P6218'); t=[x for x in tbs if x['id']=='P6218-T2'][0]
if not t['imagens']:
    corpo=extrai(pdf('P6218'),13,(305,55,561,198),'prosa')
    i=recorta('P6218',D,13,(305,200,561,432),'TB04_P6218_grafico'); i['id']=1; t['imagens']=[i]
    t['texto']='Leia o texto e examine o gráfico para responder às questões de **41** a **45**.\n\n'+corpo+'\n\n{{img:1}}\n\n{{fonte:1}}'
    json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('P6218 T2 refeito')

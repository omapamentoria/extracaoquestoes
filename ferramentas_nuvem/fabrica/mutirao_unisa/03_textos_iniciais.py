# Textos-base que o extrator perdeu (ficam no alto da página, antes da 1ª questão, ou são tira/charge/gráfico em vetor).
# Lidos direto do PDF (texto selecionável, por coluna; figuras recortadas por bbox da página). Idempotente (marca "m04" no texto-base).
# Rodar depois do 00 e do 01. Cada caso: prova, página, ligar às questões lo..hi.
import json,glob,os,re,subprocess,sys,copy
R='/home/user/extracaoquestoes'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _extrai_coluna import extrai
CAT={x['id']:x for x in json.load(open(R+'/_banco/catalogo_drive2/2030_unisa_ajustes.json'))}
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
    for D in glob.glob(f'{R}/_banco/questoes/*/*/P74??'):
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
# ---- cada caso: prova, página, ligar às questões lo..hi
novo('P7461','ini','Examine a tirinha de Bill Waterson, que contém o diálogo entre Calvin e seu pai, para responder às questões de **01** a **03**.',1,3,imgs=[(3,(35,77,290,387),'TB_P7461_tira')],fonte='(*O melhor de Calvin*. www.estadao.com.br, 18.02.2022.)')
novo('P7475','ini','Considere a tirinha de Caetano Cury para responder às questões **01** e **02**.',1,2,imgs=[(3,(37,71,288,324),'TB_P7475_tira')],fonte='(https://teoeominimundo.com.br, 18.08.2022.)')
novo('P7470','ini','Leia a tirinha de Will Leite, publicada no perfil @dona.anesia do Instagram em 20.12.2025, para responder às questões de **01** a **03**.',1,3,imgs=[(2,(73,82,252,323),'TB_P7470_tira')],fonte='(www.instagram.com. Adaptado.)')
novo('P7452','ini','Considere a letra da canção “Asa branca” (1947), de Humberto Teixeira e Luiz Gonzaga, para responder às questões **01** e **02**.',1,2,3,(34,78,295,402),modo='verso',fonte='(www.letras.mus.br)')

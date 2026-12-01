# FEMA: texto-base de verdade (o extrator o deixa depois da alternativa E da questão anterior), cabeçalhos perdidos,
# proposta de redação grudada na Q60, alternativas desenhadas da Q53 (2025.2). Idempotente. Rodar ANTES do roda_lote.py (sem --reextrai depois).
import json,re,os,subprocess
from PIL import Image
import numpy as np
R='/home/user/extracaoquestoes'
def D(ano,pid): return f'{R}/_banco/questoes/FEMA/{ano}/{pid}'
def load(ano,pid):
    d=D(ano,pid); return d,json.load(open(d+'/questoes.json')),json.load(open(d+'/textos_base.json'))
def save(d,qs,tbs):
    json.dump(qs,open(d+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(d+'/textos_base.json','w'),ensure_ascii=False,indent=1)
def novo_tb(pid,tbs,por,texto,fontes,lo,hi,pag):
    tid=f'{pid}-T{max([int(x["id"].split("-T")[1]) for x in tbs]+[0])+1}'
    cov=[x for x in range(lo,hi+1) if x in por]
    tbs.append({'id':tid,'texto':texto,'fontes':fontes,'imagens':[],'alertas':[],'paginas':pag,'faixa_questoes':[lo,hi],'questoes':[por[x]['id'] for x in cov],'recortes':[]})
    for x in cov: por[x]['texto_base_id']=por[x].get('texto_base_id') or tid; por[x]['textos_base_ids']=(por[x].get('textos_base_ids') or [])+[tid]
    return tid
def tira_fonte(q):
    q['enunciado']=re.sub(r'^\{\{fonte:1\}\}\s*','',q['enunciado']); q['fontes']=[]
def redacao(q):
    # a proposta de redação (e suas fontes) não é questão
    q['apos_alternativas']=''; E=q['alternativas'][-1]; E['texto']=re.sub(r'\s*\*\*(?:redação|REDAÇÃO)\*\*(?:\s*\{\{img:\d+\}\})?\s*$','',E['texto'],flags=re.I).strip()
    q['enunciado']=re.sub(r'\s*\{\{fonte:\d+\}\}','',q['enunciado']); q['fontes']=[]

# ---------------- 2026.1 (P6273)
d,qs,tbs=load('2026','P6273'); por={q['numero']:q for q in qs}; pid='P6273'
if not por[3].get('_fema01'):
    q=por[3]; seg=q['apos_alternativas'].strip(); E=q['alternativas'][-1]
    E['texto']=re.sub(r'\s*Leio o excerto para responder às questões \*\*04\*\* e \*\*05\*\*\.\s*$','',E['texto'])
    f=q['fontes'][:]; tira_fonte(q); q['apos_alternativas']=''
    novo_tb(pid,tbs,por,'Leio o excerto para responder às questões **04** e **05**.\n\n'+seg+'\n\n{{fonte:1}}',f,4,5,q['paginas']); q['_fema01']=1
if not por[8].get('_fema01'):
    q=por[8]; E=q['alternativas'][-1]
    E['texto']=re.sub(r'\s*O poema “Fractal”.*$','',E['texto'],flags=re.S)
    f=q['fontes'][:]; tira_fonte(q); q['apos_alternativas']=''
    poema=('Fractal\n\nNo meio da faixa de terreno destinada a trânsito tinha um  \n[mineral da natureza das rochas duro e sólido  \ntinha um mineral da natureza das rochas duro e sólido no  \n[meio da faixa de terreno destinada a trânsito  \ntinha um mineral da natureza das rochas duro e sólido  \nno meio da faixa de terreno destinada a trânsito tinha um  \n[mineral da natureza das rochas duro e sólido.\n\n'
           'Nunca me esquecerei deste acontecimento  \nna vida de minhas oculares internas em que  \n[estão as células nervosas que recebem  \n[estímulos luminosos e onde se projetam  \n[as imagens produzidas pelo sistema  \n[ótico ocular, tão fatigadas.\n\n'
           'Nunca me esquecerei que no meio da faixa de terreno  \n[destinada a trânsito  \ntinha um mineral da natureza das rochas duro e sólido  \ntinha um mineral da natureza das rochas duro e sólido  \n[no meio da faixa de terreno destinada a  \ntrânsito  \nno meio da faixa de terreno destinada a trânsito tinha um  \n[mineral da natureza das rochas duro e  \nsólido.')
    novo_tb(pid,tbs,por,'O poema “Fractal” foi escrito décadas após a publicação de “No meio do caminho”, mas construído a partir da estrutura do poema de Drummond. Leia-o para responder às questões **09** e **10**.\n\n'+poema+'\n\n{{fonte:1}}',f,9,10,q['paginas']); q['_fema01']=1
if not por[10].get('_fema01'):
    q=por[10]; seg=q['apos_alternativas'].strip(); E=q['alternativas'][-1]
    E['texto']=re.sub(r'\s*Leia o editorial do jornal britânico \*The Guardian\* para responder às questões de \*\*11\*\* a \*\*15\*\*\.\s*$','',E['texto'])
    f=q['fontes'][:]; tira_fonte(q); q['apos_alternativas']=''
    novo_tb(pid,tbs,por,'Leia o editorial do jornal britânico *The Guardian* para responder às questões de **11** a **15**.\n\n'+seg+'\n\n{{fonte:1}}',f,11,15,q['paginas']); q['_fema01']=1
redacao(por[60]); por[60]['alertas']=[a for a in por[60].get('alertas',[]) if 'depois das alternativas' not in a]
save(d,qs,tbs)
# ---------------- 2026.1: texto-base 08-10 e demais ficam; ---------------- 2026.2 (P6275)
d,qs,tbs=load('2026','P6275'); por={q['numero']:q for q in qs}; pid='P6275'
if not por[5].get('_fema01'):
    q=por[5]; seg=q['apos_alternativas'].strip(); E=q['alternativas'][-1]
    E['texto']=re.sub(r'\s*Leia o trecho da letra do samba.enredo.*$','',E['texto'],flags=re.S)
    f=q['fontes'][:]; tira_fonte(q); q['apos_alternativas']=''
    seg=re.sub(r'Crucificados Nas','crucificados Nas',seg)
    seg=seg.replace('Por tantas Marias que viram seus filhos crucificados Nas linhas da vida, verbo na ferida, deixei meu legado Meu país nasceu com nome de mulher  \nSou a liberdade, mãe do Canindé','Por tantas Marias que viram seus filhos crucificados  \nNas linhas da vida, verbo na ferida, deixei meu legado  \nMeu país nasceu com nome de mulher  \nSou a liberdade, mãe do Canindé')
    for a,b in (('meus\n\nJustiça','meus  \nJustiça'),('Deus\n\nMeu quarto','Deus  \nMeu quarto'),('nós\n\nDos salões','nós  \nDos salões'),('Borel\n\nOnde','Borel  \nOnde')): seg=seg.replace(a,b)
    novo_tb(pid,tbs,por,'Leia o trecho da letra do samba-enredo que a escola Unidos da Tijuca apresentou no Carnaval do Rio de Janeiro em 2026, em homenagem à escritora Carolina Maria de Jesus, para responder às questões de **06** a **08**.\n\n'+seg+'\n\n{{fonte:1}}',f,6,8,q['paginas']); q['_fema01']=1
for t in tbs:
    if t['id']=='P6275-T3' and t['texto'].startswith('para responder'):
        t['texto']='Leia o trecho do livro *Orixás*, do sociólogo Reginaldo Prandi, '+t['texto']
redacao(por[60]); por[60]['alertas']=[a for a in por[60].get('alertas',[]) if 'depois das alternativas' not in a]
save(d,qs,tbs)
# ---------------- 2027.1 (P6277)
d,qs,tbs=load('2027','P6277'); por={q['numero']:q for q in qs}
for t in tbs:
    if t['id']=='P6277-T4' and t['texto'].startswith('para responder'):
        t['texto']='Leia o poema “Porquinho-da-índia”, de Manuel Bandeira, '+t['texto']
redacao(por[60]); por[60]['alertas']=[a for a in por[60].get('alertas',[]) if 'depois das alternativas' not in a]
save(d,qs,tbs)
# ---------------- 2025.2 (P6271)
d,qs,tbs=load('2025','P6271'); por={q['numero']:q for q in qs}
redacao(por[60]); por[60]['alertas']=[a for a in por[60].get('alertas',[]) if 'depois das alternativas' not in a]
q=por[53]
if not q.get('_fema01'):
    out=f'{R}/_fabrica_tmp/fema'; os.makedirs(out,exist_ok=True); png=out+'/c53b'
    subprocess.run(['pdftoppm','-f','15','-l','15','-r','200','-x','835','-y','1640','-W','380','-H','700','-png','-singlefile',f'{R}/DRIVE NOVO/Privadas/FEMA/2025/2025.2/prova objetiva',png],check=True)
    im=Image.open(png+'.png').convert('RGB'); a=np.array(im.convert('L'))<200
    rows=a.any(axis=1); segs=[];s=None
    for y,v in enumerate(rows):
        if v and s is None: s=y
        if not v and s is not None: segs.append((s,y)); s=None
    m=[]
    for s,e in segs:
        if m and s-m[-1][1]<30: m[-1]=(m[-1][0],e)
        else: m.append((s,e))
    m=m[:5]; assert len(m)==5,m
    imgs=[q['imagens'][0]]
    for k,(s,e) in enumerate(m,2):
        nome=f'img/Q053_alt{k-1}.png'; im.crop((0,max(0,s-8),380,e+8)).save(d+'/'+nome)
        imgs.append({'id':k,'arquivo':nome,'pagina':15,'bbox':[]})
    q['imagens']=imgs
    q['enunciado']=re.sub(r'(representados por:).*$',r'\1',q['enunciado'],flags=re.S)
    q['enunciado']=q['enunciado'].replace('– 4×10**<sup>–</sup>**<sup>5</sup> C','–4×10<sup>–5</sup> C')
    q['alternativas']=[{'letra':L,'texto':'{{img:%d}}'%k} for k,L in enumerate('ABCDE',2)]
    q['alertas']=[]; q['_fema01']=1
save(d,qs,tbs)
print('ok')

# ---------------- lacunas (linhas em branco do PDF viram quebra de parágrafo) e limpeza geral
BR='__________'
LAC={('2026','P6273',53):[('de modo\n\nno cálculo','de modo '+BR+' no cálculo'),('aumentada,\n\na intensidade','aumentada, '+BR+' a intensidade'),('quanto\n\na distância','quanto '+BR+' a distância')],
     ('2026','P6275',32):[(r'hormônio\n\ne resultou em geotropismo  \n\.','hormônio '+BR+' e resultou em geotropismo '+BR+'.')],
     ('2026','P6275',51):[('tem um valor\n\nque o índice','tem um valor '+BR+' que o índice'),('prisma é\n\nrefringente','prisma é '+BR+' refringente'),(r'pela letra  \n\.','pela letra '+BR+'.')],
     ('2027','P6277',32):[(r'deformação de\n\n, resultando','deformação de '+BR+', resultando'),('funcionamento de\n\npresentes','funcionamento de '+BR+' presentes')]}
def limpa(t,solto):
    t=t or ''
    t=re.sub(r'\xad\s+','',t); t=t.replace('\xad','-')                     # hífen de quebra com espaço = junta; sem espaço = hífen real
    t=re.sub(r'(?<=[A-Za-zÀ-ú])-\n\n(?=[a-zà-ú])','',t)                      # so-\n\nturna
    if solto:   # frase partida no meio (só em questões; texto-base tem poemas)
        t=re.sub(r'(?<=[^.:;!?”"\)»…\]>}\s])\n\n(?=[a-zà-ú])',' ',t)
    return t
for ano,pid in (('2025','P6271'),('2026','P6273'),('2026','P6275'),('2027','P6277')):
    d,qs,tbs=load(ano,pid)
    for q in qs:
        for a,b in LAC.get((ano,pid,q['numero']),[]): q['enunciado']=re.sub(a,lambda m:b,q['enunciado'])
        q['enunciado']=limpa(q['enunciado'],True); q['apos_alternativas']=limpa(q.get('apos_alternativas'),True)
        for a in q['alternativas']: a['texto']=limpa(a['texto'],True)
        q['fontes']=[limpa(f,False) for f in q['fontes']]
    for t in tbs:
        t['texto']=limpa(t['texto'],False); t['fontes']=[limpa(f,False) for f in t['fontes']]
        t['texto']=re.sub(r'(?<=[a-zà-ú,])\n\n(?=[a-zà-ú])',' ',t['texto'])
    save(d,qs,tbs)
print('limpeza ok')
# poema de Pessoa (P6271-T3): versos de cada estrofe separados por parágrafo no extrator -> 3 estrofes de 4 versos
d,qs,tbs=load('2025','P6271')
for t in tbs:
    if t['id']=='P6271-T3':
        i=t['texto'].index('Gato que brincas na rua  \n'); j=t['texto'].index('(www.arquivopessoa.net)')
        t['texto']=t['texto'][:i]+('Gato que brincas na rua  \nComo se fosse na cama,  \nInvejo a sorte que é tua  \nPorque nem sorte se chama.\n\nBom servo das leis fatais  \nQue regem pedras e gentes,  \nQue tens instintos gerais  \nE sentes só o que sentes.\n\nÉs feliz porque és assim,  \nTodo o nada que és é teu.  \nEu vejo-me e estou sem mim,  \nConheço-me e não sou eu.\n\n')+t['texto'][j:]
save(d,qs,tbs)
